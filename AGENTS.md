# Repository Guidelines

A hand-written, zero-dependency Python static site generator for a personal blog. Markdown in `content/` is built into a static site in `public/`, deployed to GitHub Pages by GitHub Actions on every push to `main`. There are no tests, no linter and no formatter for the source.

## Project Structure & Module Organization

- **`src/`** — the generator. Modules use flat imports (e.g. `from builder import build`) and must be run from the repo root, not as a package:
  - `cli.py` — argparse entry point; user-facing build errors live in its `_BUILD_ERRORS` map.
  - `builder.py` — orchestrates a build; emits pages, `atom.xml`, `sitemap.xml`, `robots.txt` and `404.html`.
  - `config.py` — site options; `config_loader.py` validates them into the typed `SiteConfig` (`models.py`).
  - `content_loader.py` — front-matter parsing, pangu formatting, CRC24/base36 post slugs, git modified dates.
  - `date_utils.py` — ISO date parsing (`parse_date`) and `Mon DD, YYYY` display formatting (`format_display`); feeds, sitemap and JSON-LD keep ISO.
  - `markdown_engine.py` — Markdown → HTML.
  - `template_runtime.py` — page shells, head/JSON-LD, giscus comments.
  - `server.py` — dev server with SSE live reload and signal-safe shutdown.
  - `asset_pipeline.py` — copies `src/assets/` into `public/assets/site/`.
- **`content/`** — content. Posts live at `content/posts/<YYYY-MM-DD>-<name>.md`; pages live as top-level `content/<stem>.md` served at `/<stem>/`. Page stems must avoid the reserved slugs `assets`, `index`, `page`, `atom`.
- **`src/templates/`** — HTML templates; `shell.html` wraps every page, `{{ key }}` substitution raises `KeyError` on a missing key.
- **`src/assets/`** — managed assets (`style.css`, favicon, KaTeX) copied on build; KaTeX is copied only when some post or page needs math.
- **`static/`** — user files copied verbatim; images at `static/images/*.webp`, referenced from posts with an absolute `/static/images/<hash>.webp` path.
- **`public/`** — build output, gitignored and never committed. Every build wipes it and rebuilds from scratch, so it is a pure mirror of `content/`, `src/` and `static/`: never hand-edit it, and deleted or renamed sources leave no stale files behind.

Post URLs are the CRC24 hash of the filename stem, base36-encoded, so renaming a `.md` file changes its URL.

## Build, Test, and Development Commands

From the repo root:

```bash
make                        # build + serve on port 1313 with live reload
make preview                # same, but includes drafts
make build                  # build the static site into public/
make new NAME=2026-04-18-my-post  # create a new draft post
make pangu                  # format all content in-place (pangu spacing, whitespace)
```

The equivalent CLI is `python src/cli.py` with `-s` (serve), `-d` (build), `-n NAME` (new), `-f` (format), `-D` (include drafts), `-p PORT`, `-H HOST`.

## Coding Style & Naming Conventions

- **Python:** stdlib only — do not add dependencies. Keep code compatible with Python 3.12 (CI) and 3.14 (local). Use 4-space indentation and type hints. The CLI disables bytecode writing (`sys.dont_write_bytecode` at the top of `src/cli.py`, before imports), so runs leave no `__pycache__` — keep it that way.
- **Posts:** lowercase hyphenated filenames with a date prefix (`2026-04-18-my-post.md`); `make new` adds today's prefix and keeps the title you typed. Drafts are default (`draft: true`) and are skipped entirely — no page, home-page entry, feed or sitemap entry; delete that line to publish. `make preview` (`-D`) renders them locally, still outside the feed and sitemap.
- **Front matter** uses a custom YAML-like parser (no PyYAML). Recognized keys: `title`, `date`, `draft`, `pinned`, `math`, `description`, `noindex`; anything else, an invalid `date`, or a non-boolean value on a boolean key fails the build instead of being ignored. Booleans accept `true`/`yes`/`on`/`1` and `false`/`no`/`off`/`0`. A page with `noindex: true` gets `<meta name="robots" content="noindex">`, renders no h1/`<title>` when `title` is absent, and is left out of `sitemap.xml` and disallowed in `robots.txt`. `description` overrides the auto-extracted `<meta name="description">` and JSON-LD description — otherwise the opening of the body is used, so the first paragraph has to stand on its own as a summary.
- **Site config:** `src/config.py` is the only file to edit for site-level options (`title`, `description`, `author`, `domain`, `og_image`, `menu`, `home_page`, `posts_per_page`, `feed_months`, giscus settings, server host/port).
- **Escaping boundary:** descriptions and other text values flow through the pipeline as plain text (extractors strip tags and resolve entities); HTML escaping happens exactly once, at the template layer (`_head` in `src/template_runtime.py`). Never escape inside an extractor — that double-escapes the meta description.
- **Raw HTML in markdown:** the engine passes any line starting with `<` through verbatim (how page-scoped `<div>`/`<style>` blocks work, e.g. on the CV page); each such line must be self-contained — the inner lines of a multi-line HTML or script body would be treated as paragraph text, so keep every tag on one line.
- **Source:** no linter or formatter is configured; run `make pangu` to keep content consistent.

## Testing Guidelines

There is no test framework or suite. Verify changes by running `make build` and inspecting the generated HTML under `public/<slug>/index.html`. Since the build is offline-safe and dependency-free, manual review of `public/` output is the expected check. The dev server polls `content/`, `src/` and `static/` mtimes, so a running `make serve` picks edits up on its own; it also installs SIGINT/SIGTERM handlers for a clean exit (daemon threads only, port released), so shutdown paths must stay signal-safe.

## SEO & Deployment

- Every page emits `<meta description>`, Open Graph, Twitter Card and `canonical`; posts emit `BlogPosting` JSON-LD, regular pages `WebPage`, the homepage `Person` + `WebSite`.
- `og_image` in `src/config.py` should point at a real 1200×630 social card.
- `sitemap.xml` lists the home page, its `/page/N/` continuations, every post and every non-home page (noindex pages excluded), each with `lastmod` from git history. That history also feeds JSON-LD `dateModified`, so builds need full history — CI checks out with `fetch-depth: 0`; a shallow clone just drops the dates.
- The build also emits `atom.xml` (posts from the last `feed_months` months), `robots.txt` pointing at the sitemap, and a `noindex` 404 page.
- Posts get giscus comments (GitHub Discussions) via the `giscus` block in `src/config.py`; they render only when `repo` and `repo_id` are set, and require the giscus App installed on the repo.
- GitHub Actions (`.github/workflows/deploy.yml`) runs `make build` on push to `main` and deploys `public/` to GitHub Pages with Python 3.12.

## Commit & Pull Request Guidelines

One concise line per commit: a lowercase imperative subject, no prefix and no body. Older history also carries Conventional Commit prefixes such as `feat(seo): ...`; either way keep the subject imperative and short.

Before committing, run `make pangu` and `make build` so formatting is consistent and the site still builds. For pull requests, describe what changed and why, link any related issue, and note config or front-matter changes. Pushing commits, branches or tags outward needs the user's explicit go-ahead.
