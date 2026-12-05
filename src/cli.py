from __future__ import annotations

import sys

sys.dont_write_bytecode = True

import argparse
import re
import traceback
from datetime import date
from pathlib import Path

from builder import build
from config_loader import load_site_config
from content_loader import format_content
from server import serve

_DATED_NAME_RE = re.compile(r"^(\d{4}-\d{2}-\d{2})-(.*)$")


def _create_post(root: Path, name: str) -> None:
    try:
        cfg = load_site_config(root)
    except (FileNotFoundError, ValueError, RuntimeError) as e:
        print(f"Error: Failed to load site configuration: {e}", file=sys.stderr)
        print("Suggestion: Check that src/config.py exists and is valid Python.", file=sys.stderr)
        sys.exit(1)

    title = name.strip()
    if not title:
        print("Error: Post name cannot be empty.", file=sys.stderr)
        print("Usage: make new NAME='My Post Title'", file=sys.stderr)
        sys.exit(1)

    # Accept both 'My Post' and the full '2026-04-18-my-post' blog filename form.
    post_date = date.today()
    match = _DATED_NAME_RE.match(title)
    if match:
        try:
            post_date = date.fromisoformat(match.group(1))
        except ValueError:
            print(f"Error: Invalid date prefix '{match.group(1)}'.", file=sys.stderr)
            sys.exit(1)
        title = match.group(2).replace("-", " ").strip()

    slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    if not slug:
        print("Error: Post name must contain ASCII letters or digits.", file=sys.stderr)
        print("Usage: make new NAME='My Post Title'", file=sys.stderr)
        sys.exit(1)

    post_file = cfg.content_dir / "posts" / f"{post_date.isoformat()}-{slug}.md"

    if post_file.exists():
        print(f"Error: Post already exists: {post_file}", file=sys.stderr)
        sys.exit(1)

    try:
        post_file.parent.mkdir(parents=True, exist_ok=True)
        post_file.write_text(
            f"---\n"
            f"title: {title}\n"
            f"date: {post_date.isoformat()}\n"
            f"draft: true\n"
            f"---\n\n",
            encoding="utf-8",
        )
        print(f"Created {post_file}")
        print(f"  Edit the file and add your content, then run: make serve")
    except OSError as e:
        print(f"Error: Failed to create post: {e}", file=sys.stderr)
        print("Suggestion: Check file permissions and disk space.", file=sys.stderr)
        sys.exit(1)


def _format_content(root: Path) -> None:
    content_dir = root / "content"
    if not content_dir.exists():
        print("No content directory found.")
        return
    count = 0
    for md in sorted(content_dir.rglob("*.md")):
        raw = md.read_text(encoding="utf-8")
        new_raw = format_content(raw)
        if new_raw == raw:
            continue
        md.write_text(new_raw, encoding="utf-8")
        count += 1
        print(f"  formatted: {md.name}")
    print(f"Done. {count} files updated.")


_BUILD_ERRORS = {
    # specific subclasses first: the lookup walks the dict with isinstance
    FileNotFoundError: ("File not found", "Check that all content files exist and paths are correct."),
    PermissionError: ("Permission denied", "Check file permissions or try running with appropriate privileges."),
    OSError: ("File system error", "Check file permissions and disk space."),
    UnicodeDecodeError: ("Encoding error", "Ensure all content files are saved as UTF-8."),
    ValueError: ("Invalid value", "Check front matter syntax and config values."),
    KeyError: ("Missing template value", "A template placeholder wasn't supplied."),
}


def main() -> None:
    parser = argparse.ArgumentParser(description="static site generator")
    parser.add_argument("-d", "--build", action="store_true", help="build static site to public/")
    parser.add_argument("-s", "--serve", action="store_true", help="build then serve public/ locally")
    parser.add_argument("-n", "--new", metavar="NAME", help="create a new draft post (dated filename, e.g. 2026-04-18-my-post)")
    parser.add_argument("-f", "--format", action="store_true", help="format all content (pangu spacing, trailing whitespace, blank lines)")
    parser.add_argument("-D", "--drafts", action="store_true", help="include draft posts (local preview only)")
    parser.add_argument("-p", "--port", type=int, default=None, help="serve port")
    parser.add_argument("-H", "--host", default=None, help="serve host")
    args = parser.parse_args()

    if (args.port is not None or args.host) and not args.serve:
        parser.error("--port and --host require --serve")

    if not args.build and not args.serve and not args.new and not args.format:
        parser.print_help()
        return

    root = Path(".").resolve()
    if args.new:
        _create_post(root, args.new)
        return
    if args.format:
        _format_content(root)
        return

    try:
        build(root, args.drafts)
        print("Build completed successfully")
    except tuple(_BUILD_ERRORS) as e:
        label, suggestion = next(
            (entry for cls, entry in _BUILD_ERRORS.items() if isinstance(e, cls))
        )
        print(f"\nBuild failed: {label}", file=sys.stderr)
        print(f"  {e}", file=sys.stderr)
        print(f"\nSuggestion: {suggestion}", file=sys.stderr)
        if isinstance(e, KeyError):
            traceback.print_exc(file=sys.stderr)
        sys.exit(1)

    if args.serve:
        try:
            cfg = load_site_config(root)
            host = args.host or cfg.server.get("host", "127.0.0.1")
            port = args.port or int(cfg.server.get("port", 1313))
            serve(cfg.public_dir, host, port, root, args.drafts)
        except KeyboardInterrupt:
            print("\nServer stopped")
        except OSError as e:
            print(f"\nServer failed: {e}", file=sys.stderr)
            print(f"Suggestion: Check that the port is not already in use.", file=sys.stderr)
            sys.exit(1)


if __name__ == "__main__":
    main()
