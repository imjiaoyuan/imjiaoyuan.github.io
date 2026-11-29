from __future__ import annotations

import html
import json
import re
from pathlib import Path
from urllib.parse import urljoin

from models import ContentItem, SiteConfig
from date_utils import format_display

_TEMPLATE_DIR = Path(__file__).parent / "templates"
_TEMPLATE_CACHE: dict[str, str] = {}
_PLACEHOLDER_RE = re.compile(r"{{\s*([a-zA-Z0-9_]+)\s*}}")


def _extract_description(body_html: str) -> str:
    text_only = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", body_html)))
    return text_only[:160].strip() + ("..." if len(text_only) > 160 else "")


def clear_cache() -> None:
    _TEMPLATE_CACHE.clear()


def _load_template(name: str) -> str:
    if name not in _TEMPLATE_CACHE:
        path = _TEMPLATE_DIR / name
        _TEMPLATE_CACHE[name] = path.read_text(encoding="utf-8")
    return _TEMPLATE_CACHE[name]


def _render_template(name: str, context: dict[str, str]) -> str:
    template = _load_template(name)

    def replace(match: re.Match[str]) -> str:
        key = match.group(1)
        if key not in context:
            available = ", ".join(sorted(context.keys()))
            raise KeyError(
                f"Missing template value: '{key}' in '{name}'. "
                f"Available: {available if available else '(none)'}"
            )
        return context[key]

    return _PLACEHOLDER_RE.sub(replace, template)


def _abs_url(cfg: SiteConfig, path: str) -> str:
    base = cfg.domain.rstrip("/")
    return urljoin(base + "/", path) if path else base


def _ld_json(obj: dict) -> str:
    body = json.dumps({"@context": "https://schema.org", **obj}, ensure_ascii=False).replace("<", "\\u003c")
    return f'<script type="application/ld+json">{body}</script>'


def page_description(item: ContentItem) -> str:
    if item.description.strip():
        return item.description.strip()
    return _extract_description(item.body_html)


def _jsonld_blog_post(cfg: SiteConfig, item: ContentItem) -> str:
    post_url = f"{cfg.domain.rstrip('/')}{item.rel_url}"
    obj = {
        "@type": "BlogPosting",
        "headline": item.title,
        "description": page_description(item),
        "datePublished": item.date,
        "author": {"@type": "Person", "name": cfg.author or cfg.title},
        "publisher": {
            "@type": "Organization",
            "name": cfg.title,
            "logo": {"@type": "ImageObject", "url": _abs_url(cfg, cfg.icon)},
        },
        "url": post_url,
        "mainEntityOfPage": {"@type": "WebPage", "@id": post_url},
    }
    if cfg.og_image:
        obj["image"] = _abs_url(cfg, cfg.og_image)
    if item.modified:
        obj["dateModified"] = item.modified
    return _ld_json(obj)


def _jsonld_home(cfg: SiteConfig) -> str:
    person: dict = {
        "@type": "Person",
        "name": cfg.author or cfg.title,
        "url": _abs_url(cfg, ""),
    }
    if cfg.og_image:
        person["image"] = _abs_url(cfg, cfg.og_image)
    website = {"@type": "WebSite", "name": cfg.title, "url": _abs_url(cfg, "")}
    return _ld_json(person) + _ld_json(website)


def _jsonld_webpage(cfg: SiteConfig, item: ContentItem) -> str:
    return _ld_json({
        "@type": "WebPage",
        "name": item.title,
        "description": page_description(item),
        "url": f"{cfg.domain.rstrip('/')}{item.rel_url}",
    })


def _head(cfg: SiteConfig, page_title: str, has_math: bool, description: str = "", url: str = "", og_type: str = "website", jsonld: str = "", noindex: bool = False) -> str:
    if page_title and page_title != cfg.title:
        full_title = f"{html.escape(page_title)} | {html.escape(cfg.title)}"
    else:
        full_title = html.escape(page_title)
    atom_url = html.escape(f"{cfg.domain.rstrip('/')}/atom.xml")
    page_desc = html.escape(description) if description else html.escape(cfg.description)
    page_url = html.escape(f"{cfg.domain.rstrip('/')}{url}" if url else cfg.domain.rstrip("/"))
    og_image_tag = (
        f'<meta property="og:image" content="{html.escape(_abs_url(cfg, cfg.og_image))}">'
        if cfg.og_image
        else ""
    )
    math_block = _load_template("math_block.html") if has_math else ""
    return _render_template(
        "head.html",
        {
            "full_title": full_title,
            "page_desc": page_desc,
            "page_url": page_url,
            "og_image": og_image_tag,
            "og_type": html.escape(og_type),
            "site_title": html.escape(cfg.title),
            "icon": html.escape(cfg.icon),
            "atom_url": atom_url,
            "math_block": math_block,
            "jsonld": jsonld,
            "robots": '<meta name="robots" content="noindex">' if noindex else "",
        },
    )


def _header(cfg: SiteConfig) -> str:
    items: list[str] = []
    for item in cfg.menu:
        url = html.escape(item.get("url", "#"))
        name = html.escape(item.get("name", ""))
        target = item.get("target")
        target_attr = f' target="{html.escape(target)}"' if target else ""
        items.append(f'<a href="{url}"{target_attr}>{name}</a>')
    return _render_template("header.html", {"site_title": html.escape(cfg.title), "nav": "".join(items)})


def render_shell(
    cfg: SiteConfig,
    page_title: str,
    main_html: str,
    has_math: bool,
    description: str = "",
    url: str = "",
    og_type: str = "website",
    jsonld: str = "",
    noindex: bool = False,
) -> str:
    return _render_template(
        "shell.html",
        {
            "head": _head(cfg, page_title, has_math, description, url, og_type, jsonld, noindex),
            "header": _header(cfg),
            "main": main_html,
        },
    )


def _comment_html(cfg: SiteConfig) -> str:
    g = cfg.giscus
    if not g.get("repo") or not g.get("repo_id"):
        return ""
    return _render_template(
        "comment.html",
        {
            "repo": html.escape(g["repo"]),
            "repo_id": html.escape(g["repo_id"]),
            "category": html.escape(g.get("category", "")),
            "category_id": html.escape(g.get("category_id", "")),
            "mapping": html.escape(g.get("mapping", "pathname")),
            "reactions": html.escape(g.get("reactions", "1")),
            "theme": html.escape(g.get("theme", "preferred_color_scheme")),
            "lang": html.escape(g.get("lang", "en")),
        },
    )


def render_post(cfg: SiteConfig, item: ContentItem) -> str:
    body = _render_template(
        "post.html",
        {
            "title": html.escape(item.title),
            "date": format_display(item.date),
            "body": item.body_html,
            "comment_html": _comment_html(cfg),
        },
    )
    description = page_description(item)
    jsonld = _jsonld_blog_post(cfg, item)
    return render_shell(cfg, item.title, body, has_math=item.has_math, description=description, url=item.rel_url, og_type="article", jsonld=jsonld)


def render_page(cfg: SiteConfig, item: ContentItem) -> str:
    body = _render_template(
        "page.html",
        {
            "title": html.escape(item.title),
            "body": item.body_html,
        },
    )
    description = page_description(item)
    jsonld = _jsonld_webpage(cfg, item)
    return render_shell(cfg, item.title, body, has_math=item.has_math, description=description, url=item.rel_url, og_type="website", jsonld=jsonld, noindex=item.noindex)


def render_404(cfg: SiteConfig) -> str:
    body = _load_template("404.html")
    return render_shell(cfg, "404", body, has_math=False, description="Page not found", url="/404.html", noindex=True)


def _post_items_html(posts: list[ContentItem]) -> str:
    return "\n".join(
        f'<li><a href="{p.rel_url}">{html.escape(p.title)}</a>'
        f' <time datetime="{p.date}">{format_display(p.date)}</time></li>'
        for p in posts
    )


def pager_html(current: int, total: int) -> str:
    if total <= 1:
        return ""
    links: list[str] = []
    if current > 1:
        prev_url = "/" if current - 1 == 1 else f"/page/{current - 1}/"
        links.append(f'<a rel="prev" href="{prev_url}">← Newer</a>')
    if current < total:
        links.append(f'<a rel="next" href="/page/{current + 1}/">Older →</a>')
    return f'<p class="pager">{" ".join(links)}</p>'


def _list_html(posts: list[ContentItem], current: int, total: int) -> str:
    return _render_template(
        "recent_posts.html",
        {"items": _post_items_html(posts), "pager": pager_html(current, total)},
    )


def render_home(
    cfg: SiteConfig,
    page: ContentItem | None = None,
    posts: list[ContentItem] | None = None,
    current: int = 1,
    total: int = 1,
) -> str:
    body = page.body_html if page else ""
    has_math = page.has_math if page else False
    body = _render_template(
        "home.html",
        {
            "body": body,
            "list": _list_html(posts or [], current, total),
        },
    )
    description = (page.description.strip() if page else "") or cfg.description
    jsonld = _jsonld_home(cfg)
    return render_shell(cfg, cfg.title, body, has_math=has_math, description=description, jsonld=jsonld)


def render_list_page(cfg: SiteConfig, posts: list[ContentItem], current: int, total: int) -> str:
    body = _render_template("posts_page.html", {"list": _list_html(posts, current, total)})
    return render_shell(cfg, f"Posts · Page {current}", body, has_math=False, url=f"/page/{current}/")
