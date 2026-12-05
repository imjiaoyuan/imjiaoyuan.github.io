from __future__ import annotations

import datetime as dt
import shutil
from pathlib import Path
from urllib.parse import urljoin
from xml.sax.saxutils import escape as xml_escape

from asset_pipeline import copy_assets
from config_loader import load_site_config
from content_loader import dir_last_modified, git_modified_dates, load_pages, load_posts
from date_utils import parse_date
from markdown_engine import MarkdownEngine
from template_runtime import clear_cache, page_description, render_404, render_home, render_list_page, render_page, render_post


def _write(public_dir: Path, rel_out_dir: str, html_text: str) -> None:
    out = public_dir / rel_out_dir
    out.mkdir(parents=True, exist_ok=True)
    (out / "index.html").write_text(html_text, encoding="utf-8")


def _render_atom(cfg, posts) -> str:
    base = cfg.domain.rstrip("/") + "/"
    posts = [p for p in posts if not p.draft]
    if cfg.feed_months > 0:
        cutoff = dt.date.today() - dt.timedelta(days=30 * cfg.feed_months)
        posts = [p for p in posts if parse_date(p.date) >= cutoff]
    post_dates = [parse_date(p.date) for p in posts]
    if post_dates:
        updated = f"{max(post_dates).isoformat()}T00:00:00Z"
    else:
        updated = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    site_title = xml_escape(cfg.title)
    site_desc = xml_escape(cfg.description)
    site_link = xml_escape(base)
    feed_link = xml_escape(urljoin(base, "atom.xml"))
    feed_id = xml_escape(base)
    entries = []
    for post in posts:
        post_url = urljoin(base, post.rel_url.lstrip("/"))
        entries.append(
            f"""<entry>
<title>{xml_escape(post.title)}</title>
<link href="{xml_escape(post_url)}"/>
<id>{xml_escape(post_url)}</id>
<updated>{parse_date(post.date).isoformat()}T00:00:00Z</updated>
<summary>{xml_escape(page_description(post))}</summary>
<content type="html">{xml_escape(post.body_html)}</content>
</entry>"""
        )
    entries_xml = "\n".join(entries)
    return f"""<?xml version="1.0" encoding="utf-8"?>
<feed xmlns="http://www.w3.org/2005/Atom">
<title>{site_title}</title>
<subtitle>{site_desc}</subtitle>
<link href="{site_link}"/>
<link href="{feed_link}" rel="self" type="application/atom+xml"/>
<id>{feed_id}</id>
<author><name>{xml_escape(cfg.author or cfg.title)}</name></author>
<updated>{updated}</updated>
{entries_xml}
</feed>
"""


def _render_sitemap(cfg, posts, pages, git_dates) -> str:
    base = cfg.domain.rstrip("/")
    urls = []
    posts = [p for p in posts if not p.draft]
    pages = {slug: p for slug, p in pages.items() if not p.draft}

    home_slug = cfg.home_page.removesuffix(".md") if cfg.home_page else ""
    home_page = pages.get(home_slug)
    modified_dates = [p.modified for p in posts if p.modified]
    posts_modified = dir_last_modified(git_dates, cfg.content_dir / "posts")
    if posts_modified:
        modified_dates.append(posts_modified)
    if home_page and home_page.modified:
        modified_dates.append(home_page.modified)
    home_modified = max(modified_dates, key=dt.datetime.fromisoformat) if modified_dates else ""
    home_lastmod = f"\n    <lastmod>{xml_escape(home_modified)}</lastmod>" if home_modified else ""
    urls.append(f"""  <url>
    <loc>{xml_escape(base)}/</loc>{home_lastmod}
    <changefreq>daily</changefreq>
    <priority>1.0</priority>
  </url>""")

    per_page = max(1, cfg.posts_per_page)
    total_pages = max(1, (len(posts) + per_page - 1) // per_page)
    for n in range(2, total_pages + 1):
        urls.append(f"""  <url>
    <loc>{xml_escape(base)}/page/{n}/</loc>
    <changefreq>weekly</changefreq>
    <priority>0.5</priority>
  </url>""")

    for post in posts:
        post_url = urljoin(base, post.rel_url.lstrip("/"))
        post_lastmod = f"\n    <lastmod>{xml_escape(post.modified)}</lastmod>" if post.modified else ""
        urls.append(f"""  <url>
    <loc>{xml_escape(post_url)}</loc>{post_lastmod}
    <changefreq>monthly</changefreq>
    <priority>0.8</priority>
  </url>""")

    for slug, page in pages.items():
        if slug == home_slug or page.noindex:
            continue
        page_url = urljoin(base, page.rel_url.lstrip("/"))
        page_lastmod = f"\n    <lastmod>{xml_escape(page.modified)}</lastmod>" if page.modified else ""
        urls.append(f"""  <url>
    <loc>{xml_escape(page_url)}</loc>{page_lastmod}
    <changefreq>monthly</changefreq>
    <priority>0.6</priority>
  </url>""")

    urls_xml = "\n".join(urls)
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{urls_xml}
</urlset>
"""


def _render_robots_txt(cfg, posts, pages) -> str:
    base = cfg.domain.rstrip("/")
    sitemap_url = urljoin(base, "/sitemap.xml")
    noindex_paths = [f"/{slug}/" for slug, p in pages.items() if p.noindex or p.draft]
    noindex_paths += [p.rel_url for p in posts if p.noindex or p.draft]
    disallow = "".join(f"\nDisallow: {path}" for path in sorted(set(noindex_paths)))
    return f"""User-agent: *
Allow: /{disallow}

Sitemap: {sitemap_url}
"""


def build(root: Path, include_drafts: bool = False) -> None:
    clear_cache()
    cfg = load_site_config(root)
    engine = MarkdownEngine()
    git_dates = git_modified_dates(root)

    posts = load_posts(cfg, engine, git_dates, include_drafts)
    pages = load_pages(cfg, engine, git_dates, include_drafts)

    # Build into a sibling directory and swap it in, so the served site never
    # has a window where public/ is missing or half-written.
    public_dir = cfg.public_dir
    staging_dir = public_dir.with_name(f".{public_dir.name}.staging")
    retired_dir = public_dir.with_name(f".{public_dir.name}.retired")
    for leftover in (staging_dir, retired_dir):
        if leftover.exists():
            shutil.rmtree(leftover)
    cfg.public_dir = staging_dir
    try:
        _render_site(cfg, root, engine, git_dates, posts, pages)
        if public_dir.exists():
            public_dir.rename(retired_dir)
        try:
            staging_dir.rename(public_dir)
        except OSError:
            retired_dir.rename(public_dir)  # put the previous build back
            raise
    finally:
        for leftover in (staging_dir, retired_dir):
            if leftover.exists():
                shutil.rmtree(leftover)
    cfg.public_dir = public_dir

    drafts = sum(1 for p in posts if p.draft)
    suffix = f" ({drafts} drafts)" if drafts else ""
    print(f"Built {len(posts) - drafts} posts{suffix} -> {public_dir}")


def _render_site(cfg, root: Path, engine, git_dates, posts, pages) -> None:
    cfg.public_dir.mkdir(parents=True, exist_ok=True)

    needs_math = any(p.has_math for p in posts) or any(p.has_math for p in pages.values())
    copy_assets(cfg, needs_math)

    static_dir = root / "static"
    if static_dir.exists():
        shutil.copytree(static_dir, cfg.public_dir / "static", dirs_exist_ok=True)

    for p in posts:
        _write(cfg.public_dir, p.out_dir, render_post(cfg, p))

    home_slug = cfg.home_page.removesuffix(".md") if cfg.home_page else ""
    for slug, p in pages.items():
        if slug == home_slug:
            continue
        _write(cfg.public_dir, slug, render_page(cfg, p))

    home_page = pages.get(home_slug) if home_slug else None
    per_page = max(1, cfg.posts_per_page)
    total_pages = max(1, (len(posts) + per_page - 1) // per_page)
    for n in range(1, total_pages + 1):
        chunk = posts[(n - 1) * per_page:n * per_page]
        if n == 1:
            _write(cfg.public_dir, "", render_home(cfg, home_page, chunk, 1, total_pages))
        else:
            _write(cfg.public_dir, f"page/{n}", render_list_page(cfg, chunk, n, total_pages))

    (cfg.public_dir / "atom.xml").write_text(_render_atom(cfg, posts), encoding="utf-8")

    (cfg.public_dir / "sitemap.xml").write_text(_render_sitemap(cfg, posts, pages, git_dates), encoding="utf-8")

    (cfg.public_dir / "robots.txt").write_text(_render_robots_txt(cfg, posts, pages), encoding="utf-8")

    (cfg.public_dir / "404.html").write_text(render_404(cfg), encoding="utf-8")
