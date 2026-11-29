from __future__ import annotations

import datetime as dt
import re
import subprocess
from pathlib import Path

from date_utils import parse_date
from markdown_engine import MarkdownEngine
from models import ContentItem, SiteConfig

_CJK = r"一-鿿㐀-䶿豈-﫿"


def pangu_format(text: str) -> str:
    blocks: list[str] = []

    def _save(m: re.Match[str]) -> str:
        blocks.append(m.group(0))
        return f"\x00{len(blocks) - 1}\x00"

    text = re.sub(r"```[\s\S]*?```", _save, text)
    text = re.sub(r"`[^`]+`", _save, text)
    text = re.sub(f"([{_CJK}])([a-zA-Z0-9])", r"\1 \2", text)
    text = re.sub(f"([a-zA-Z0-9])([{_CJK}])", r"\1 \2", text)
    for i in range(len(blocks) - 1, -1, -1):
        text = text.replace(f"\x00{i}\x00", blocks[i])
    return text


def _split_front_matter(text: str) -> tuple[str, str]:
    """Split text into (front matter, body); both sides may be empty."""
    lines = text.replace("\r\n", "\n").split("\n")
    if not lines or lines[0].strip() != "---":
        return "", "\n".join(lines)
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            return "\n".join(lines[1:i]), "\n".join(lines[i + 1:])
    return "", "\n".join(lines)


def format_content(text: str) -> str:
    fm, body = _split_front_matter(text)
    body = "\n".join(line.rstrip() for line in body.splitlines())
    body = re.sub(r"\n{4,}", "\n\n\n", body)
    body = pangu_format(body)
    body = body.rstrip() + "\n"
    if fm:
        return f"---\n{fm}---\n{body}"
    return body


MATH_RE = re.compile(r"\$\$.*?\$\$|\$[^$\n]+\$", re.DOTALL)
_FENCE_RE = re.compile(r"```.*?```", re.DOTALL)

BASE36 = "0123456789abcdefghijklmnopqrstuvwxyz"

RESERVED_SLUGS = frozenset({"assets", "index", "page", "atom"})


def _crc24(data: bytes) -> int:
    crc = 0xB704CE
    for b in data:
        crc ^= b << 16
        for _ in range(8):
            crc <<= 1
            if crc & 0x1000000:
                crc ^= 0x1864CFB
    return crc & 0xFFFFFF


def _slug_hash(name: str) -> str:
    val = _crc24(name.encode())
    result = []
    while val > 0:
        result.append(BASE36[val % len(BASE36)])
        val //= len(BASE36)
    return "".join(reversed(result)).rjust(5, "0")


def _parse_front_matter(text: str) -> tuple[dict, str]:
    lines = text.replace("\r\n", "\n").split("\n")
    if not lines or lines[0].strip() != "---":
        return {}, text
    end_idx = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end_idx = i
            break
    if end_idx is None:
        return {}, text
    fm = "\n".join(lines[1:end_idx])
    body = "\n".join(lines[end_idx + 1:])
    meta: dict = {}
    for raw_line in fm.splitlines():
        line = raw_line.rstrip()
        if not line.strip() or line.lstrip().startswith("#") or ":" not in line:
            continue
        key, val = line.split(":", 1)
        meta[key.strip()] = _parse_scalar(val.strip())
    return meta, body


def _parse_scalar(val: str):
    if val.startswith(("'", '"')) and val.endswith(("'", '"')) and len(val) >= 2:
        return val[1:-1]
    low = val.lower()
    if low in {"true", "false"}:
        return low == "true"
    return val


def git_modified_dates(root: Path) -> dict[Path, str]:
    """Latest commit date per tracked file, from one `git log` pass."""
    try:
        result = subprocess.run(
            ["git", "log", "--format=%x01%cI", "--name-only", "--no-renames"],
            cwd=root, capture_output=True, text=True, check=False,
        )
    except FileNotFoundError:
        return {}
    dates: dict[Path, str] = {}
    current = ""
    for line in result.stdout.splitlines():
        if line.startswith("\x01"):
            current = line[1:]
        elif current and line:
            dates.setdefault(root / line, current)  # log walks newest first
    return dates


def dir_last_modified(git_dates: dict[Path, str], directory: Path) -> str:
    """Latest commit date among the files under `directory`."""
    directory = directory.resolve()
    stamps = [d for p, d in git_dates.items() if directory in p.parents or p == directory]
    return max(stamps, key=dt.datetime.fromisoformat) if stamps else ""


def _load_markdown_file(path: Path, rel_url: str, out_dir: str, engine: MarkdownEngine, git_dates: dict[Path, str]) -> ContentItem:
    raw = path.read_text(encoding="utf-8")

    meta, body = _parse_front_matter(raw)
    body = pangu_format(body)
    title = str(meta.get("title", ""))
    date = str(meta.get("date", ""))
    description = str(meta.get("description", "")).strip()
    draft = bool(meta.get("draft"))
    pinned = bool(meta.get("pinned"))
    has_math = bool(MATH_RE.search(_FENCE_RE.sub("", body))) or bool(meta.get("math"))
    return ContentItem(
        title=title,
        date=date,
        body_html=engine.render(body),
        rel_url=rel_url,
        out_dir=out_dir,
        draft=draft,
        pinned=pinned,
        has_math=has_math,
        description=description,
        noindex=bool(meta.get("noindex")),
        modified=git_dates.get(path, ""),
    )


def load_posts(cfg: SiteConfig, engine: MarkdownEngine, git_dates: dict[Path, str]) -> list[ContentItem]:
    items: list[ContentItem] = []
    posts_dir = cfg.content_dir / "posts"
    if not posts_dir.exists():
        return items
    used: set[str] = set()
    for md in sorted(posts_dir.glob("*.md")):
        slug = _slug_hash(md.stem)
        if slug in used or slug in RESERVED_SLUGS:
            i = 1
            while f"{slug}-{i}" in used:
                i += 1
            slug = f"{slug}-{i}"
        used.add(slug)

        item = _load_markdown_file(md, f"/{slug}/", slug, engine, git_dates)
        if item.draft:
            continue
        items.append(item)
    items.sort(key=lambda x: (0 if x.pinned else 1, -parse_date(x.date).toordinal()))
    return items


def load_pages(cfg: SiteConfig, engine: MarkdownEngine, git_dates: dict[Path, str]) -> dict[str, ContentItem]:
    out: dict[str, ContentItem] = {}
    if not cfg.content_dir.exists():
        return out
    for md in sorted(cfg.content_dir.glob("*.md")):
        slug = md.stem
        item = _load_markdown_file(md, f"/{slug}/", slug, engine, git_dates)
        if not item.draft:
            out[slug] = item
    return out
