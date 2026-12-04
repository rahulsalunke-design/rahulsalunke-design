#!/usr/bin/env python3
"""Build the README's SVGs.

Edit the templates in src/*.svg, then run:  python3 scripts/build.py
Each template's {{FONTS}} placeholder is replaced with the brand fonts
(embedded as base64, because GitHub shows SVGs as images that can't load
web fonts). The finished files are written to assets/.
"""
import base64
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def font_face(family: str, file: str) -> str:
    data = base64.b64encode((ROOT / "fonts" / file).read_bytes()).decode()
    return (
        f"@font-face{{font-family:'{family}';font-weight:300 700;"
        f"src:url(data:font/woff2;base64,{data}) format('woff2');}}"
    )


FONTS = font_face("Space Grotesk", "SpaceGrotesk.woff2") + font_face("Geist", "Geist.woff2")

(ROOT / "assets").mkdir(exist_ok=True)
for src in sorted((ROOT / "src").glob("*.svg")):
    out = ROOT / "assets" / src.name
    out.write_text(src.read_text().replace("{{FONTS}}", FONTS))
    print(f"built {out.relative_to(ROOT)}  ({out.stat().st_size // 1024} KB)")
