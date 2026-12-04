#!/usr/bin/env python3
"""Build the README's SVGs.

    python3 scripts/build.py

- src/*.svg are hand-made templates (the hero). Their {{FONTS}} placeholder is
  replaced with the brand fonts, embedded as base64: GitHub shows SVGs as
  images, and images can't load web fonts.
- The experience strip and the project cards are generated from the data
  below. To change a project, edit PROJECTS and rebuild.

Everything is written to assets/.
"""
import base64
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# --------------------------------------------------------------------------
# Content
# --------------------------------------------------------------------------

EXPERIENCE = [
    {
        "company": "Oracle NetSuite",
        "meta": "UX Designer II  ·  2023 – 2026",
        "lines": ["Setup, integration and migration workflows", "for enterprise finance and supply chain."],
        "chips": ["Enterprise ERP", "Integrations", "0 → 1"],
    },
    {
        "company": "Capillary Technologies",
        "meta": "Product Design Intern  ·  2023",
        "lines": ["Request management redesign for a retail", "CRM and loyalty platform."],
        "chips": ["CRM", "Ticketing", "Design system"],
    },
]

# icon: one of "moon", "tabs", "book"
PROJECTS = [
    {
        "slug": "otium",
        "name": "Otium",
        "kind": "macOS app",
        "lines": ["A calm menu bar app for healthy", "work breaks and wellness reminders."],
        "chips": ["Electron", "React", "TypeScript"],
        "accent": "#6FD3A8",
        "icon": "moon",
    },
    {
        "slug": "tab-debt",
        "name": "Tab Debt",
        "kind": "Chrome extension",
        "lines": ["Take stock of your open tabs and", "clear out the stale ones."],
        "chips": ["JavaScript", "Chrome API"],
        "accent": "#F5B544",
        "icon": "tabs",
    },
    {
        "slug": "forward-deployed-designer",
        "name": "Forward-Deployed Designer",
        "kind": "Tutorials",
        "lines": ["Hands-on HTML guides to AI, design", "and coding tools, made with Claude."],
        "chips": ["Claude Code", "Figma", "HTML"],
        "accent": "#4DB2FF",
        "icon": "book",
    },
]

# Logos live in icons/ (Figma and VS Code from Devicon, MIT; Claude, OpenAI,
# GitHub and Cursor from Simple Icons, CC0; Paper's mark from paper.design).
# "color" fills single-colour logos; None keeps the logo's own colours.
TOOLS = [
    {"name": "Figma", "icon": "figma.svg", "color": None},
    {"name": "Paper", "icon": "paper.svg", "color": None, "hidden": True},  # show later: delete "hidden"
    {"name": "Claude Code", "icon": "claude.svg", "color": "#D97757"},
    {"name": "Codex", "icon": "openai.svg", "color": "#FFFFFF"},
    {"name": "VS Code", "icon": "vscode.svg", "color": None},
    {"name": "Cursor", "icon": "cursor.svg", "color": "#FFFFFF"},
    {"name": "GitHub", "icon": "github.svg", "color": "#FFFFFF"},
]
TOOLS = [t for t in TOOLS if not t.get("hidden")]

# --------------------------------------------------------------------------
# Shared pieces
# --------------------------------------------------------------------------

BG = "#0B0F14"


def font_face(family: str, file: str) -> str:
    data = base64.b64encode((ROOT / "fonts" / file).read_bytes()).decode()
    return (
        f"@font-face{{font-family:'{family}';font-weight:300 700;"
        f"src:url(data:font/woff2;base64,{data}) format('woff2');}}"
    )


FONTS = font_face("Space Grotesk", "SpaceGrotesk.woff2") + font_face("Geist", "Geist.woff2")

BASE_CSS = """
.display{font-family:'Space Grotesk',ui-sans-serif,system-ui,sans-serif}
.body{font-family:'Geist',ui-sans-serif,system-ui,sans-serif}
.up{animation:up .8s cubic-bezier(.2,.7,.2,1) both}
@keyframes up{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
"""


def text_width(s: str, size: float) -> float:
    """Rough width of Geist text; good enough to size chips."""
    narrow, wide = set("il.,'|!:;· 1→"), set("mwMW")
    units = sum(0.3 if c in narrow else 0.82 if c in wide else 0.6 if c.isupper() else 0.53 for c in s)
    return units * size


def chips(x: float, y: float, labels, size=15, color="#fff") -> str:
    out = []
    for label in labels:
        w = text_width(label, size) + 26
        out.append(
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{size + 17}" rx="{(size + 17) / 2}" '
            f'fill="{color}" fill-opacity=".06" stroke="{color}" stroke-opacity=".14"/>'
            f'<text x="{x + w / 2:.1f}" y="{y + size + 3.5}" text-anchor="middle" class="body" '
            f'font-size="{size}" fill="#fff" fill-opacity=".72">{escape(label)}</text>'
        )
        x += w + 10
    return "".join(out)


def svg(w: int, h: int, title: str, body: str, extra_css: str = "") -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
        f'role="img" aria-label="{escape(title)}">'
        f"<title>{escape(title)}</title>"
        f"<defs><style>{FONTS}{BASE_CSS}{extra_css}</style>"
        f'<pattern id="dots" width="24" height="24" patternUnits="userSpaceOnUse">'
        f'<circle cx="2" cy="2" r="1.1" fill="#fff" fill-opacity=".07"/></pattern></defs>'
        f"{body}</svg>"
    )


def panel(w: int, h: int, r: float = 28) -> str:
    return (
        f'<rect width="{w}" height="{h}" rx="{r}" fill="{BG}"/>'
        f'<rect width="{w}" height="{h}" rx="{r}" fill="url(#dots)"/>'
        f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="{r - .5}" fill="none" stroke="#fff" stroke-opacity=".08"/>'
    )


# --------------------------------------------------------------------------
# Experience strip
#   Desktop: two panels side by side (1280 wide).
#   Phone:   panels stacked (720 wide), so the text stays readable.
# --------------------------------------------------------------------------


def experience(mobile: bool = False) -> str:
    W = 720 if mobile else 1280
    pad = 48 if mobile else 64
    gap = 24 if mobile else 32
    col_w = W - 2 * pad if mobile else (W - 2 * pad - gap) / 2
    ph = 250  # panel height
    top = 108
    H = top + (2 * ph + gap if mobile else ph) + pad - 8
    parts = [panel(W, H)]
    head_size = 20 if mobile else 15
    parts.append(
        f'<text x="{pad}" y="72" class="body up" font-size="{head_size}" font-weight="500" letter-spacing="2.2" '
        'fill="#fff" fill-opacity=".45">WHERE I’VE DESIGNED</text>'
        f'<text x="{W - pad}" y="72" text-anchor="end" class="body up" font-size="{head_size + 1}" fill="#4DB2FF">'
        f'{"Case studies ↗" if mobile else "Case studies on rahulsalunke.in  ↗"}</text>'
    )
    s = 1.12 if mobile else 1  # text scale on phones
    for i, job in enumerate(EXPERIENCE):
        x = pad if mobile else pad + i * (col_w + gap)
        y = top + i * (ph + gap) if mobile else top
        delay = f"animation-delay:{0.15 + i * 0.15:.2f}s"
        lines = "".join(
            f'<text x="{x + 32}" y="{y + 132 + j * 30}" class="body" font-size="{18 * s:.0f}" fill="#fff" fill-opacity=".62">{escape(l)}</text>'
            for j, l in enumerate(job["lines"])
        )
        parts.append(
            f'<g class="up" style="{delay}">'
            f'<rect x="{x}" y="{y}" width="{col_w}" height="{ph}" rx="18" fill="#fff" fill-opacity=".025" stroke="#fff" stroke-opacity=".08"/>'
            f'<circle cx="{x + 39}" cy="{y + 44}" r="6" fill="none" stroke="#4DB2FF" stroke-width="2"/>'
            f'<text x="{x + 56}" y="{y + 55}" class="display" font-size="{30 * s:.0f}" font-weight="500" fill="#fff">{escape(job["company"])}</text>'
            f'<text x="{x + 32}" y="{y + 90}" class="body" font-size="{16 * s:.0f}" fill="#fff" fill-opacity=".42">{escape(job["meta"])}</text>'
            f"{lines}"
            f"{chips(x + 32, y + 188, job['chips'], size=round(15 * s))}</g>"
        )
    return svg(W, H, "Where I've designed: Oracle NetSuite and Capillary Technologies", "".join(parts))


# --------------------------------------------------------------------------
# Projects
#   Desktop: one full-width row per project (1280 wide).
#   Phone:   one card per project (640 wide).
# --------------------------------------------------------------------------

ICONS = {
    # a crescent moon
    "moon": '<path d="M34 16a16 16 0 1 0 14 22A13 13 0 0 1 34 16z" fill="none" stroke="{a}" stroke-width="2.5" stroke-linejoin="round"/>',
    # stacked browser tabs
    "tabs": '<rect x="14" y="26" width="36" height="22" rx="4" fill="none" stroke="{a}" stroke-width="2.5"/>'
            '<path d="M18 26v-5a3 3 0 0 1 3-3h10a3 3 0 0 1 3 3v5" fill="none" stroke="{a}" stroke-width="2.5"/>'
            '<path d="M34 21h9a3 3 0 0 1 3 3v2" fill="none" stroke="{a}" stroke-width="2.5" stroke-opacity=".5"/>',
    # an open book
    "book": '<path d="M32 22c-5-4-11-5-17-4v26c6-1 12 0 17 4 5-4 11-5 17-4V18c-6-1-12 0-17 4z" fill="none" stroke="{a}" stroke-width="2.5" stroke-linejoin="round"/>'
            '<path d="M32 22v26" stroke="{a}" stroke-width="2.5"/>',
}


def glow(gid: str, a: str, cx: str) -> str:
    return (
        f'<radialGradient id="{gid}" cx="{cx}" cy="0%" r="80%"><stop offset="0" stop-color="{a}" stop-opacity=".2"/>'
        f'<stop offset="1" stop-color="{a}" stop-opacity="0"/></radialGradient>'
    )


def icon(p, x, y, scale: float = 1) -> str:
    a = p["accent"]
    return (
        f'<g transform="translate({x} {y}) scale({scale})"><rect width="64" height="64" rx="16" fill="{a}" fill-opacity=".1" stroke="{a}" stroke-opacity=".3"/>'
        f'{ICONS[p["icon"]].format(a=a)}</g>'
    )


def card_phone(p, i: int, w: int) -> tuple[str, int]:
    """One stacked card for the phone image. Returns (svg, height)."""
    H = 312
    a = p["accent"]
    long_name = len(p["name"]) >= 16
    lines = "".join(
        f'<text x="32" y="{186 + j * 30}" class="body" font-size="21" fill="#fff" fill-opacity=".6">{escape(l)}</text>'
        for j, l in enumerate(p["lines"])
    )
    return (
        f"<defs>{glow(f'g{i}', a, '100%')}</defs>{panel(w, H, 18)}"
        f'<rect width="{w}" height="{H}" rx="18" fill="url(#g{i})"/>'
        f'<g class="up" style="animation-delay:{i * 0.12:.2f}s">{icon(p, 32, 40, 0.81)}'
        f'<text x="138" y="64" class="body" font-size="15" font-weight="500" letter-spacing="1.8" fill="{a}">{escape(p["kind"].upper())}</text>'
        f'<text x="138" y="{101 if long_name else 105}" class="display" font-size="{26 if long_name else 34}" font-weight="500" fill="#fff">{escape(p["name"])}</text>'
        f'<text x="{w - 32}" y="76" text-anchor="end" class="body" font-size="26" fill="#fff" fill-opacity=".4">↗</text>'
        f'<line x1="32" y1="138" x2="{w - 32}" y2="138" stroke="#fff" stroke-opacity=".07"/>'
        f"{lines}"
        f'{chips(32, 240, p["chips"], size=17)}</g>'
    ), H


def card_desktop(p, i: int, w: float) -> tuple[str, int]:
    """One of the three side-by-side cards. Returns (svg, height)."""
    H = 300
    a = p["accent"]
    name_size = 24 if len(p["name"]) < 16 else 21
    lines = "".join(
        f'<text x="28" y="{196 + j * 24}" class="body" font-size="16" fill="#fff" fill-opacity=".6">{escape(l)}</text>'
        for j, l in enumerate(p["lines"])
    )
    return (
        f"<defs>{glow(f'g{i}', a, '100%')}</defs>{panel(w, H, 18)}"
        f'<rect width="{w}" height="{H}" rx="18" fill="url(#g{i})"/>'
        f'<g class="up" style="animation-delay:{i * 0.12:.2f}s">{icon(p, 28, 28, 0.75)}'
        f'<text x="{w - 28:.0f}" y="56" text-anchor="end" class="body" font-size="22" fill="#fff" fill-opacity=".4">↗</text>'
        f'<text x="28" y="124" class="body" font-size="13" font-weight="500" letter-spacing="1.6" fill="{a}">{escape(p["kind"].upper())}</text>'
        f'<text x="28" y="156" class="display" font-size="{name_size}" font-weight="500" fill="#fff">{escape(p["name"])}</text>'
        f"{lines}"
        f'{chips(28, 240, p["chips"], size=13)}</g>'
    ), H


def projects(mobile: bool = False) -> str:
    """All projects in one image, with boxes lined up with the experience boxes.
    Desktop: three cards side by side. Phone: cards stacked."""
    title = "Currently building: " + "; ".join(f'{p["name"]}: {" ".join(p["lines"])}' for p in PROJECTS)
    if mobile:
        W, inset, gap = 720, 48, 16
        w = W - 2 * inset
        parts, y = [], 0
        for i, p in enumerate(PROJECTS):
            body, h = card_phone(p, i, w)
            parts.append(f'<g transform="translate({inset} {y})">{body}</g>')
            y += h + gap
        return svg(W, y - gap, title, "".join(parts))
    W, inset, gap = 1280, 64, 24
    w = (W - 2 * inset - 2 * gap) / 3
    parts = []
    for i, p in enumerate(PROJECTS):
        body, h = card_desktop(p, i, w)
        parts.append(f'<g transform="translate({inset + i * (w + gap):.1f} 0)">{body}</g>')
    return svg(W, h, title, "".join(parts))


# --------------------------------------------------------------------------
# Design tool stack
#   Desktop: one row of tiles. Phone: a grid of four columns.
# --------------------------------------------------------------------------

import re


def logo(t, i: int, x: float, y: float, size: float) -> str:
    """Place a logo file as a nested <svg>, with its ids made unique."""
    raw = (ROOT / "icons" / t["icon"]).read_text()
    raw = re.sub(r"<title>.*?</title>", "", raw)
    raw = re.sub(r'id="([^"]+)"', rf'id="t{i}-\1"', raw)
    raw = re.sub(r"url\(#([^)]+)\)", rf"url(#t{i}-\1)", raw)
    raw = raw.replace("<svg ", f'<svg x="{x:.1f}" y="{y:.1f}" width="{size}" height="{size}" ', 1)
    if t["color"]:
        raw = raw.replace("<svg ", f'<svg fill="{t["color"]}" ', 1)
    return raw


def tools(mobile: bool = False) -> str:
    W = 720 if mobile else 1280
    pad = 48 if mobile else 64
    gap = 16 if mobile else 24
    cols = 4 if mobile else len(TOOLS)
    rows = -(-len(TOOLS) // cols)
    tw = (W - 2 * pad - (cols - 1) * gap) / cols
    th = 150 if mobile else 140
    top = 108
    H = top + rows * th + (rows - 1) * gap + pad - 8
    head = 20 if mobile else 15
    icon_size = 52 if mobile else 48
    parts = [panel(W, H)]
    parts.append(
        f'<text x="{pad}" y="72" class="body up" font-size="{head}" font-weight="500" letter-spacing="2.2" '
        'fill="#fff" fill-opacity=".45">DESIGN TOOL STACK</text>'
    )
    for i, t in enumerate(TOOLS):
        r, c = divmod(i, cols)
        x = pad + c * (tw + gap)
        y = top + r * (th + gap)
        cx = x + tw / 2
        parts.append(
            f'<g class="up" style="animation-delay:{0.1 + i * 0.08:.2f}s">'
            f'<rect x="{x:.1f}" y="{y}" width="{tw:.1f}" height="{th}" rx="18" fill="#fff" fill-opacity=".025" stroke="#fff" stroke-opacity=".08"/>'
            f"{logo(t, i, cx - icon_size / 2, y + 28, icon_size)}"
            f'<text x="{cx:.1f}" y="{y + th - 26}" text-anchor="middle" class="body" font-size="{20 if mobile else 16}" '
            f'font-weight="500" fill="#fff" fill-opacity=".72">{escape(t["name"])}</text></g>'
        )
    title = "Design tool stack: " + ", ".join(t["name"] for t in TOOLS)
    return svg(W, H, title, "".join(parts))


# --------------------------------------------------------------------------
# Section label, link buttons and closing quote
# --------------------------------------------------------------------------


def label(text: str, mobile: bool = False) -> str:
    W, H, size, inset = (720, 72, 22, 48) if mobile else (1280, 64, 15, 64)
    t = text.upper()
    body = (
        f'<text x="{inset}" y="{H / 2 + size / 3:.0f}" class="body" font-size="{size}" font-weight="500" letter-spacing="2.2" '
        f'fill="#8B949E">{escape(t)}</text>'
        f'<line x1="{inset + text_width(t, size) + 2.2 * len(t) + 24:.0f}" y1="{H / 2:.0f}" x2="{W - inset}" y2="{H / 2:.0f}" stroke="#8B949E" stroke-opacity=".3"/>'
    )
    return svg(W, H, text, body)


def button(text: str, primary: bool) -> str:
    W, H = 300, 72
    fill = "#fff" if primary else BG
    color = BG if primary else "#fff"
    body = (
        f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="{(H - 2) / 2}" fill="{fill}" '
        f'stroke="#fff" stroke-opacity="{1 if primary else .18}"/>'
        f'<text x="{W / 2}" y="{H / 2 + 7}" text-anchor="middle" class="body" font-size="20" font-weight="500" fill="{color}">{escape(text)}  ↗</text>'
    )
    return svg(W, H, text, body)


def quote(mobile: bool = False) -> str:
    if mobile:
        W, H = 720, 200
        q = (
            '<text x="360" y="64" text-anchor="middle" class="display" font-size="36" fill="#fff" fill-opacity=".38">“Curiosity is the Compass.</text>'
            '<text x="360" y="112" text-anchor="middle" class="display" font-size="36" fill="#fff">Design is the Direction.”</text>'
        )
        sig_y = 160
    else:
        W, H = 1280, 150
        q = (
            '<text x="640" y="68" text-anchor="middle" class="display" font-size="30" fill="#fff" fill-opacity=".38">'
            '“Curiosity is the Compass. <tspan fill-opacity="1" fill="#fff">Design is the Direction.</tspan>”</text>'
        )
        sig_y = 112
    body = q + (
        f'<text x="{W / 2}" y="{sig_y}" text-anchor="middle" class="body" font-size="{20 if mobile else 16}" '
        f'fill="#fff" fill-opacity=".3">Rahul Salunke  ·  India</text>'
    )
    return svg(W, H, "Curiosity is the Compass. Design is the Direction.", body)


# --------------------------------------------------------------------------
# Build
# --------------------------------------------------------------------------


def write(name: str, content: str) -> None:
    out = ROOT / "assets" / name
    out.write_text(content)
    print(f"built assets/{name}  ({out.stat().st_size // 1024} KB)")


assets = ROOT / "assets"
assets.mkdir(exist_ok=True)
for old in assets.glob("*.svg"):  # start clean so renamed files don't linger
    old.unlink()
for src in sorted((ROOT / "src").glob("*.svg")):
    write(src.name, src.read_text().replace("{{FONTS}}", FONTS))
write("experience.svg", experience())
write("experience-m.svg", experience(mobile=True))
write("projects.svg", projects())
write("projects-m.svg", projects(mobile=True))
write("tools.svg", tools())
write("tools-m.svg", tools(mobile=True))
write("label-building.svg", label("Currently building"))
write("label-building-m.svg", label("Currently building", mobile=True))
write("btn-portfolio.svg", button("Portfolio", primary=True))
write("btn-linkedin.svg", button("LinkedIn", primary=False))
write("quote.svg", quote())
write("quote-m.svg", quote(mobile=True))
