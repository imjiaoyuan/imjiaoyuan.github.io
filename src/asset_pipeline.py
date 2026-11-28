from __future__ import annotations

import shutil

from models import SiteConfig


def copy_assets(cfg: SiteConfig, needs_math: bool = False) -> None:
    src = cfg.static_dir
    if not src.exists():
        return

    site_dst = cfg.public_dir / "assets" / "site"
    site_dst.mkdir(parents=True, exist_ok=True)

    style_src = src / "style.css"
    if style_src.exists():
        shutil.copy2(style_src, site_dst / "style.css")

    vendor_src = src / "vendor"
    if needs_math and vendor_src.exists():
        shutil.copytree(vendor_src, site_dst / "vendor", dirs_exist_ok=True)

    for item in src.iterdir():
        if item.name in {"style.css", "vendor"}:
            continue
        target = cfg.public_dir / item.name
        if item.is_dir():
            shutil.copytree(item, target, dirs_exist_ok=True)
        else:
            shutil.copy2(item, target)
