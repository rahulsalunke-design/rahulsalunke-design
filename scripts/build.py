#!/usr/bin/env python3
"""Build the README's SVGs.

    python3 scripts/build.py

- src/*.svg are hand-made templates (the hero). Their {{FONTS}} placeholder is
  replaced with the brand fonts, embedded as base64: GitHub shows SVGs as
  images, and images can't load web fonts.
- The timeline, projects and tool stack are generated from the data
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

# "Previously associated with" timeline, oldest first.
# logo: "mitid" (redrawn vector), "oracle" (icons/oracle.svg), or "capillary"
# (icons/capillary.png if present, otherwise a text placeholder).
ASSOCIATIONS = [
    {"name": "MIT Institute of Design", "role": "M.Des, User Experience", "years": "2021 – 2023", "kind": "Education", "logo": "mitid"},
    {"name": "Capillary Technologies", "role": "Product Design Intern", "years": "2023", "kind": "Work", "logo": "capillary"},
    {"name": "Oracle NetSuite", "role": "UX Designer II", "years": "2023 – 2026", "kind": "Work", "logo": "oracle"},
]

# icon: one of "moon", "tabs", "book", "peak". status: small pill, top right.
PROJECTS = [
    {
        "slug": "otium",
        "name": "Otium",
        "kind": "macOS app",
        "status": "Beta v2.2 available",  # update with each Otium release
        "lines": ["Quiet nudges to stand up, drink water", "and rest your eyes while you work."],
        "chips": ["Electron", "React", "TypeScript"],
        "accent": "#6FD3A8",
        "icon": "moon",
    },
    {
        "slug": "tabber",
        "name": "Tabber",
        "kind": "Chrome extension",
        "status": "WIP",
        "lines": ["Spot the tabs you forgot about, then", "close, archive or put them to sleep."],
        "chips": ["JavaScript", "Chrome API"],
        "accent": "#F5B544",
        "icon": "tabs",
    },
    {
        "slug": "digital-experience-realm",
        "name": "Digital Experience Realm",
        "kind": "Web experience",
        "status": "WIP",
        "lines": ["Stand on Everest at dawn or under the", "southern lights, right in your browser."],
        "chips": ["Paper", "Claude Code", "Antigravity"],
        "accent": "#4DB2FF",
        "icon": "peak",
    },
]

# Logos live in icons/ (Figma and VS Code from Devicon, MIT; Claude, OpenAI,
# GitHub and Cursor from Simple Icons, CC0; Paper's mark from paper.design).
# "color" fills single-colour logos; None keeps the logo's own colours.
TOOLS = [
    {"name": "Figma", "icon": "figma.svg", "color": None},
    {"name": "Paper", "icon": "paper.svg", "color": None},
    {"name": "Claude Code", "icon": "claude.svg", "color": "#D97757"},
    {"name": "OpenAI Codex", "icon": "openai.svg", "color": "#FFFFFF"},
    {"name": "VS Code", "icon": "vscode.svg", "color": None},
    {"name": "Cursor", "icon": "cursor.svg", "color": "#FFFFFF"},
    {"name": "GitHub", "icon": "github.svg", "color": "#FFFFFF"},
]
TOOLS = [t for t in TOOLS if not t.get("hidden")]

# Hidden for now: the "Case studies on rahulsalunke.in" link on the timeline.
# Set to True to bring it back (and un-comment the Portfolio button in README.md).
SHOW_PORTFOLIO = False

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
        h = size + 17
        # Baseline = chip centre + half of Geist's cap height (~0.71em), so the
        # letters sit optically centred in the pill.
        base = y + h / 2 + size * 0.355
        out.append(
            f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{h}" rx="{h / 2}" '
            f'fill="{color}" fill-opacity=".06" stroke="{color}" stroke-opacity=".14"/>'
            f'<text x="{x + w / 2:.1f}" y="{base:.1f}" text-anchor="middle" class="body" '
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


def section(w: int, h: int, top: bool = False, bottom: bool = False, r: float = 28) -> str:
    """Plain full-bleed background so stacked images read as one block.
    Only the very first and last images round their outer corners."""
    a, b = (r if top else 0), (r if bottom else 0)
    d = (f"M0 {a}A{a} {a} 0 0 1 {a} 0H{w - a}A{a} {a} 0 0 1 {w} {a}"
         f"V{h - b}A{b} {b} 0 0 1 {w - b} {h}H{b}A{b} {b} 0 0 1 0 {h - b}Z")
    return f'<path d="{d}" fill="{BG}"/>'


def panel(w: int, h: int, r: float = 28) -> str:
    return (
        f'<rect width="{w}" height="{h}" rx="{r}" fill="{BG}"/>'
        f'<rect width="{w}" height="{h}" rx="{r}" fill="url(#dots)"/>'
        f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="{r - .5}" fill="none" stroke="#fff" stroke-opacity=".08"/>'
    )


# --------------------------------------------------------------------------
# Previously associated with (timeline)
#   Desktop: logos on a horizontal dotted line, oldest to newest.
#   Phone:   a vertical line with one stop per row.
# --------------------------------------------------------------------------

WORK_COLOR, EDU_COLOR = "#4DB2FF", "#C792EA"


def org_logo(o, x: float, cy: float, h: float, anchor: str = "middle") -> str:
    """Logo about h tall, vertically centred on cy. anchor: middle (x = centre) or start (x = left)."""
    kind = o["logo"]
    if kind == "oracle":
        # Official Oracle NetSuite logo (netsuite.com, dark-background version):
        # small ORACLE above a large NetSuite, viewBox 88.2 x 32.
        oh = h * 1.5
        ow = oh * 88.1991 / 32
        left = x - ow / 2 if anchor == "middle" else x
        inner = (ROOT / "icons" / "oracle-netsuite.svg").read_text()
        return inner.replace("<svg ", f'<svg x="{left:.1f}" y="{cy - oh / 2:.1f}" width="{ow:.1f}" height="{oh:.1f}" ', 1)
    if kind == "mitid":
        # MIT ID mark: orange rounded square with a square window and a dot, plus the name.
        m = h * 1.4  # mark size
        tw = text_width("MIT INSTITUTE", h * 0.6) + m * 0.3 + m
        left = x - tw / 2 if anchor == "middle" else x
        top = cy - m / 2
        s = m / 100
        mark = (
            f'<g transform="translate({left:.1f} {top:.1f}) scale({s:.4f})">'
            '<path fill-rule="evenodd" fill="#F2A71E" d="M18 0H82A18 18 0 0 1 100 18V82A18 18 0 0 1 82 100H18A18 18 0 0 1 0 82V18A18 18 0 0 1 18 0Z'
            'M34 26H74A8 8 0 0 1 82 34V74A8 8 0 0 1 74 82H34A8 8 0 0 1 26 74V34A8 8 0 0 1 34 26Z'
            'M14.5 14.5m-7 0a7 7 0 1 0 14 0a7 7 0 1 0 -14 0Z"/></g>'
        )
        tx = left + m * 1.3
        fs = h * 0.6
        return mark + (
            f'<text x="{tx:.1f}" y="{cy - fs * 0.12:.1f}" class="body" font-size="{fs:.1f}" font-weight="500" letter-spacing=".5" fill="#fff">MIT INSTITUTE</text>'
            f'<text x="{tx:.1f}" y="{cy + fs * 0.98:.1f}" class="body" font-size="{fs:.1f}" font-weight="500" letter-spacing=".5" fill="#fff">OF DESIGN</text>'
        )
    # capillary
    png = ROOT / "icons" / "capillary.png"
    if png.exists():
        # Butterfly + "capillary" wordmark (300 x 65 file), with TECHNOLOGIES set
        # under the wordmark so the full company name reads clearly.
        ih = h * 1.2
        w = ih * 300 / 65
        fs = h * 0.4
        block = ih + fs * 1.1
        top = cy - block / 2
        left = x - w / 2 if anchor == "middle" else x
        tx = left + w * 0.285  # where the wordmark starts, after the butterfly
        data = base64.b64encode(png.read_bytes()).decode()
        return (
            f'<image x="{left:.1f}" y="{top:.1f}" width="{w:.1f}" height="{ih:.1f}" href="data:image/png;base64,{data}"/>'
            f'<text x="{tx:.1f}" y="{top + ih + fs * 0.95:.1f}" class="body" font-size="{fs:.1f}" font-weight="500" '
            f'letter-spacing="{fs * 0.32:.1f}" fill="#fff" fill-opacity=".85">TECHNOLOGIES</text>'
        )
    return (
        f'<text x="{x:.1f}" y="{cy + h * 0.36:.1f}" text-anchor="{anchor}" class="display" font-size="{h * 1.05:.0f}" '
        f'font-weight="700" fill="#fff">capillary</text>'
    )


def timeline(mobile: bool = False) -> str:
    title = "Previously associated with: " + "; ".join(f'{o["name"]}, {o["role"]}, {o["years"]}' for o in ASSOCIATIONS)
    parts = []
    if not mobile:
        W, H, pad, gap = 1280, 330, 64, 24
        cw = (W - 2 * pad - 2 * gap) / 3
        y = 196
        parts += [section(W, H),
                  f'<text x="{pad}" y="72" class="body up" font-size="15" font-weight="500" letter-spacing="2.2" fill="#fff" fill-opacity=".45">PREVIOUSLY ASSOCIATED WITH</text>',
                  (f'<text x="{W - pad}" y="72" text-anchor="end" class="body up" font-size="16" fill="#4DB2FF">Case studies on rahulsalunke.in  ↗</text>' if SHOW_PORTFOLIO else ''),
                  f'<line x1="{pad}" y1="{y}" x2="{W - pad}" y2="{y}" stroke="#fff" stroke-opacity=".12" stroke-dasharray="4 6"/>']
        for i, o in enumerate(ASSOCIATIONS):
            cx = pad + cw / 2 + i * (cw + gap)
            c = WORK_COLOR if o["kind"] == "Work" else EDU_COLOR
            parts.append(
                f'<g class="up" style="animation-delay:{i * .15:.2f}s">{org_logo(o, cx, 140, 30)}'
                f'<circle cx="{cx:.1f}" cy="{y}" r="7" fill="{BG}" stroke="{c}" stroke-width="2.5"/>'
                f'<text x="{cx:.1f}" y="{y + 44}" text-anchor="middle" class="body" font-size="17" font-weight="500" fill="#fff" fill-opacity=".85">{escape(o["role"])}</text>'
                f'<text x="{cx:.1f}" y="{y + 72}" text-anchor="middle" class="body" font-size="15" fill="#fff" fill-opacity=".45">{o["years"]}  ·  {o["kind"]}</text></g>'
            )
        return svg(W, H, title, "".join(parts))
    W, pad, step, top = 720, 48, 150, 128
    H = top + step * len(ASSOCIATIONS) - 30 + pad
    lx = pad + 10
    parts += [section(W, H),
              f'<text x="{pad}" y="72" class="body up" font-size="20" font-weight="500" letter-spacing="2.2" fill="#fff" fill-opacity=".45">PREVIOUSLY ASSOCIATED WITH</text>',
              f'<line x1="{lx}" y1="{top + 10}" x2="{lx}" y2="{top + step * (len(ASSOCIATIONS) - 1) + 10}" stroke="#fff" stroke-opacity=".14" stroke-dasharray="4 6"/>']
    for i, o in enumerate(ASSOCIATIONS):
        y = top + i * step
        c = WORK_COLOR if o["kind"] == "Work" else EDU_COLOR
        parts.append(
            f'<g class="up" style="animation-delay:{i * .15:.2f}s">'
            f'<circle cx="{lx}" cy="{y + 10}" r="8" fill="{BG}" stroke="{c}" stroke-width="3"/>'
            f'{org_logo(o, lx + 40, y + 10, 30, anchor="start")}'
            f'<text x="{lx + 40}" y="{y + 64}" class="body" font-size="21" font-weight="500" fill="#fff" fill-opacity=".85">{escape(o["role"])}</text>'
            f'<text x="{lx + 40}" y="{y + 94}" class="body" font-size="18" fill="#fff" fill-opacity=".45">{o["years"]}  ·  {o["kind"]}</text></g>'
        )
    return svg(W, H, title, "".join(parts))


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
    # a mountain with the sun rising behind it
    "peak": '<path d="M12 47L27 25L36 38L41 31L52 47Z" fill="none" stroke="{a}" stroke-width="2.5" stroke-linejoin="round"/>'
            '<circle cx="43" cy="20" r="4.5" fill="none" stroke="{a}" stroke-width="2.5"/>',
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


def status_pill(right: float, cy: float, text: str, a: str, size: int) -> str:
    """Status label in the card's accent colour, right edge at `right`."""
    w, h = text_width(text, size) + 24, size + 15
    return (
        f'<rect x="{right - w:.1f}" y="{cy - h / 2:.1f}" width="{w:.1f}" height="{h}" rx="{h / 2}" '
        f'fill="{a}" fill-opacity=".12" stroke="{a}" stroke-opacity=".4"/>'
        f'<text x="{right - w / 2:.1f}" y="{cy + size * 0.355:.1f}" text-anchor="middle" class="body" '
        f'font-size="{size}" font-weight="500" fill="{a}">{escape(text)}</text>'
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
        f'{status_pill(w - 32, 58, p["status"], a, 16)}'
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
        f'{status_pill(w - 28, 52, p["status"], a, 13)}'
        f'<text x="28" y="124" class="body" font-size="13" font-weight="500" letter-spacing="1.6" fill="{a}">{escape(p["kind"].upper())}</text>'
        f'<text x="28" y="156" class="display" font-size="{name_size}" font-weight="500" fill="#fff">{escape(p["name"])}</text>'
        f"{lines}"
        f'{chips(28, 240, p["chips"], size=13)}</g>'
    ), H


def projects(mobile: bool = False) -> str:
    """All projects in one image, with boxes lined up with the experience boxes.
    Desktop: three cards side by side. Phone: cards stacked."""
    title = "Currently building: " + "; ".join(f'{p["name"]} ({p["status"]}): {" ".join(p["lines"])}' for p in PROJECTS)
    if mobile:
        W, inset, gap = 720, 48, 16
        w = W - 2 * inset
        parts, y = [], 0
        for i, p in enumerate(PROJECTS):
            body, h = card_phone(p, i, w)
            parts.append(f'<g transform="translate({inset} {y})">{body}</g>')
            y += h + gap
        return svg(W, y - gap, title, section(W, y - gap) + "".join(parts))
    W, inset, gap = 1280, 64, 24
    w = (W - 2 * inset - 2 * gap) / 3
    parts = []
    for i, p in enumerate(PROJECTS):
        body, h = card_desktop(p, i, w)
        parts.append(f'<g transform="translate({inset + i * (w + gap):.1f} 0)">{body}</g>')
    return svg(W, h, title, section(W, h) + "".join(parts))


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
    parts = [section(W, H)]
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
    body = section(W, H) + (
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
    body = section(W, H, bottom=True) + q + (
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
write("timeline.svg", timeline())
write("timeline-m.svg", timeline(mobile=True))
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
