SITE = {
    "title": "JiaoYuan",
    "description": "Jiao Yuan — notes on bioinformatics, tooling and life as an Arch Linux user.",
    "author": "Jiao Yuan",
    "og_image": "/static/images/og-card.png",
    "domain": "https://jiaoyuan.org",
    "icon": "/favicon.ico",
    "posts_per_page": 20,

    "content_dir": "content",
    "static_dir": "src/assets",
    "public_dir": "public",
    "home_page": "index.md",
    "feed_months": 12,

    # Comments via giscus (GitHub Discussions). Install the giscus App first:
    # https://github.com/apps/giscus
    "giscus": {
        "repo": "imjiaoyuan/imjiaoyuan.github.io",
        "repo_id": "R_kgDOQgeApw",
        "category": "Announcements",
        "category_id": "DIC_kwDOQgeAp84CzQbH",
        "mapping": "og:title",
        "reactions": "0",
        "theme": "preferred_color_scheme",
        "lang": "en",
    },
    "menu": [
        {"name": "Projects", "url": "/projects/"},
        {"name": "RSS", "url": "/atom.xml"},
    ],
    "server": {"host": "127.0.0.1", "port": 1313},
}
