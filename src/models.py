from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


@dataclass
class SiteConfig:
    title: str
    domain: str
    description: str
    icon: str

    content_dir: Path
    static_dir: Path
    public_dir: Path
    menu: list[dict[str, Any]]
    server: dict[str, Any]
    home_page: str = ""
    feed_months: int = 12
    author: str = ""
    og_image: str = ""
    posts_per_page: int = 20
    giscus: dict[str, str] = field(default_factory=dict)


@dataclass
class ContentItem:
    title: str
    date: str
    body_html: str
    rel_url: str
    out_dir: str
    draft: bool = False
    pinned: bool = False
    has_math: bool = False
    description: str = ""
    modified: str = ""
    noindex: bool = False
