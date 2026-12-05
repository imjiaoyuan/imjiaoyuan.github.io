from __future__ import annotations

import os
import queue
import signal
import traceback
from pathlib import Path
from threading import Event, Lock, Thread
from urllib.parse import urlsplit
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

from builder import build


_LIVE_RELOAD_SNIPPET = """
<script>
(() => {
  const es = new EventSource("/__live_reload");
  es.onmessage = () => window.location.reload();
  addEventListener("beforeunload", () => es.close());
})();
</script>
"""


class _LiveReloadHub:
    def __init__(self) -> None:
        self._lock = Lock()
        self._subs: list[queue.Queue[None]] = []

    def subscribe(self) -> queue.Queue[None]:
        q: queue.Queue[None] = queue.Queue()
        with self._lock:
            self._subs.append(q)
        return q

    def unsubscribe(self, q: queue.Queue[None]) -> None:
        with self._lock:
            if q in self._subs:
                self._subs.remove(q)

    def notify(self) -> None:
        with self._lock:
            subs = list(self._subs)
        for q in subs:
            q.put_nowait(None)


def _inject_live_reload(html_text: str) -> str:
    idx = html_text.rfind("</body>")
    if idx < 0:
        return html_text + _LIVE_RELOAD_SNIPPET
    return html_text[:idx] + _LIVE_RELOAD_SNIPPET + html_text[idx:]


def _scan_source_mtimes(root: Path) -> dict[str, int]:
    mtimes: dict[str, int] = {}
    for base in (root / "content", root / "src", root / "static"):
        if not base.exists():
            continue
        for dirpath, dirnames, filenames in os.walk(base):
            dirnames[:] = [d for d in dirnames if d != "__pycache__"]
            for name in filenames:
                p = Path(dirpath) / name
                try:
                    mtimes[str(p)] = p.stat().st_mtime_ns
                except FileNotFoundError:
                    continue
    return mtimes


def _watch_and_rebuild(root: Path, hub: _LiveReloadHub, stop: Event, include_drafts: bool) -> None:
    last = _scan_source_mtimes(root)
    while not stop.wait(0.8):
        current = _scan_source_mtimes(root)
        if current == last:
            continue
        last = current
        try:
            build(root, include_drafts)
        except (FileNotFoundError, PermissionError, UnicodeDecodeError, ValueError, KeyError, OSError) as exc:
            print(f"Rebuild failed: {exc}")
            print(f"Traceback:\n{traceback.format_exc()}")
            continue
        print("Rebuilt after changes.")
        hub.notify()


def _on_shutdown_signal(signum: int, frame: object) -> None:
    raise KeyboardInterrupt


def serve(public_dir: Path, host: str, port: int, root: Path, include_drafts: bool = False) -> None:
    signal.signal(signal.SIGINT, _on_shutdown_signal)
    signal.signal(signal.SIGTERM, _on_shutdown_signal)

    stop = Event()
    hub = _LiveReloadHub()
    watcher = Thread(target=_watch_and_rebuild, args=(root, hub, stop, include_drafts), daemon=True)
    watcher.start()

    class PreviewHandler(SimpleHTTPRequestHandler):
        _head_only = False

        def __init__(self, *args, **kwargs):
            super().__init__(*args, directory=str(public_dir), **kwargs)

        def _respond(self, status: int, payload: bytes, ctype: str, cache: str = "") -> None:
            self.send_response(status)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(payload)))
            if cache:
                self.send_header("Cache-Control", cache)
            self.end_headers()
            if not self._head_only:
                self.wfile.write(payload)

        def _cache_control(self, mime: str) -> str:
            if mime.startswith("text/") or mime in ("application/javascript", "application/json"):
                return "no-store"
            if mime.startswith(("image/", "font/")):
                return "public, max-age=86400"
            return ""

        def _serve_file(self, fs_path: Path) -> None:
            mime = self.guess_type(str(fs_path))
            payload = fs_path.read_bytes()
            ctype = mime + "; charset=utf-8" if mime.startswith("text/") else mime
            self._respond(200, payload, ctype, self._cache_control(mime))

        def do_GET(self) -> None:
            self._head_only = False
            self._handle()

        def do_HEAD(self) -> None:
            self._head_only = True
            self._handle()

        def _handle(self) -> None:
            if urlsplit(self.path).path == "/__live_reload":
                if self._head_only:
                    self._respond(200, b"", "text/event-stream", "no-cache")
                else:
                    self._serve_live_reload()
                return

            req_path = urlsplit(self.path).path
            fs_path = Path(self.translate_path(req_path))
            html_path = fs_path / "index.html" if fs_path.is_dir() else fs_path
            if html_path.exists() and html_path.suffix.lower() == ".html":
                payload = _inject_live_reload(html_path.read_text(encoding="utf-8")).encode("utf-8")
                self._respond(200, payload, "text/html; charset=utf-8", "no-store")
                return

            if fs_path.exists() and fs_path.is_file():
                self._serve_file(fs_path)
                return

            self._send_404()

        def _send_404(self) -> None:
            fs_path = Path(self.translate_path("/404.html"))
            if fs_path.exists():
                try:
                    payload = _inject_live_reload(fs_path.read_text(encoding="utf-8")).encode("utf-8")
                    self._respond(404, payload, "text/html; charset=utf-8", "no-store")
                    return
                except OSError:
                    pass
            self._respond(404, b"", "text/html; charset=utf-8")

        def _serve_live_reload(self) -> None:
            q = hub.subscribe()
            try:
                self.send_response(200)
                self.send_header("Content-Type", "text/event-stream")
                self.send_header("Cache-Control", "no-cache")
                self.send_header("Connection", "keep-alive")
                self.end_headers()
            except (BrokenPipeError, ConnectionResetError, ConnectionAbortedError, OSError):
                hub.unsubscribe(q)
                return
            try:
                while not stop.is_set():
                    try:
                        q.get(timeout=15)
                        self.wfile.write(b"data: reload\n\n")
                    except queue.Empty:
                        self.wfile.write(b": keepalive\n\n")
                    self.wfile.flush()
            except (BrokenPipeError, ConnectionResetError, ConnectionAbortedError):
                pass
            finally:
                hub.unsubscribe(q)

    with ThreadingHTTPServer((host, port), PreviewHandler) as httpd:
        print(f"Serving {public_dir} at http://{host}:{port}")
        try:
            httpd.serve_forever()
        finally:
            stop.set()
