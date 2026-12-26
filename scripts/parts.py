"""Drawing helpers, tool logos, the three product demos and their native frames."""
import base64, html, re
from pathlib import Path
from system import *
D, S, EASE = MOTION["loop"], SCENES, MOTION["ease"]
_font = base64.b64encode((Path(__file__).resolve().parents[1] / "fonts" / "SpaceGrotesk.woff2").read_bytes()).decode()
FONT = f"@font-face{{font-family:'SG';src:url(data:font/woff2;base64,{_font}) format('woff2');font-weight:300 700}}"
BASE = ("text{font-family:'SG',system-ui,sans-serif}.d{font-family:'SG',system-ui,sans-serif}"
        ".m{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}"
        "@media(prefers-reduced-motion:reduce){*{animation:none!important}}")

def svg(w, h, title, css, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{html.escape(title)}">'
            f"<title>{html.escape(title)}</title><style>{FONT}{BASE}{css}</style>{body}</svg>")

def T(x, y, s, size=15, fill="#fff", w=400, a="start", cls="", extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{w}" text-anchor="{a}" class="{cls}" {extra}>{html.escape(s)}</text>'

SYS = 'style="font-family:-apple-system,system-ui,\'Segoe UI\',sans-serif"'
def t(x, y, s, role, fill, a="start", w=None): z, wt, c = TYPE[role]; return T(x, y, s, z, fill, w or wt, a, c)
def K(c, stops, base="", ease=EASE):
    d = {}
    for s, v in stops: d[round(s / D * 100, 3)] = v
    return f"@keyframes {c}{{" + "".join(f"{p}%{{{v};animation-timing-function:{ease}}}" for p, v in sorted(d.items())) + f"}}.{c}{{{base}animation:{c} {D}s infinite}}"
op, at = lambda v: f"opacity:{v}", lambda x, y: f"transform:translate({x:.1f}px,{y:.1f}px)"
def show(c, a, b, base=0):                       # visible from a to b
    F = MOTION["fade"]; st = [(0, op(int(a == 0)))] + ([(a, op(0)), (a + F, op(1))] if a else []) + ([(b, op(1)), (b + F, op(0)), (D, op(0))] if b < D else [(D, op(1))])
    return K(c, st, f"opacity:{base};")
def step(c, a, b, base=0):                       # hard cut, for numbers
    e = .001; st = [(0, op(int(a == 0)))] + ([(a - .01, op(0)), (a, op(1))] if a else []) + ([(b - .01, op(1)), (b, op(0)), (D, op(0))] if b < D else [(D, op(1))])
    return K(c, st, f"opacity:{base};", "linear")
CURSOR = lambda P: f'<path d="M0 0V17L4.6 12.8L8 20L11 18.6L7.7 11.6H14Z" fill="{P["text"]}" stroke="{P["bg"]}" stroke-width="1.3" stroke-linejoin="round"/>'
def rect(x, y, w, h, r, fill="none", st=None, x_=""): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}"' + (f' stroke="{st}"' if st else "") + f" {x_}/>"
def selection(P, x, y, w, h):
    s = STROKE["selection"]
    return rect(x, y, w, h, 0, "none", P["accent"], f'stroke-width="{s}"') + "".join(rect(x + a * w - 3.5, y + b * h - 3.5, 7, 7, 0, P["bg"], P["accent"], f'stroke-width="{s}"') for a in (0, 1) for b in (0, 1))
def slider(P, x, y, w, k, lo, hi, f):
    return (rect(x, y, w, 4, 2, P["border"]) + f'<rect x="{x}" y="{y}" width="{w * f:.1f}" height="4" rx="2" fill="{P["accent"]}" class="f{k}" style="transform-box:fill-box;transform-origin:0 0"/>'
            f'<g class="k{k}"><circle cx="{x}" cy="{y + 2}" r="8" fill="{P["knob"]}" stroke="{P["muted"]}"/></g>' + t(x, y + 28, lo, "caption", P["muted"]) + t(x + w, y + 28, hi, "caption", P["muted"], "end"))

# ---------- product demos, all 380 x 216 ----------
LUCIDE = dict(person='<circle cx="12" cy="5" r="1"/><path d="m9 20 3-6 3 6M6 8l6 2 6-2M12 10v4"/>',
  glass='<path d="M5.116 4.104A1 1 0 0 1 6.11 3h11.78a1 1 0 0 1 .994 1.105L17.19 20.21A2 2 0 0 1 15.2 22H8.8a2 2 0 0 1-2-1.79zM6 12a5 5 0 0 1 6 0 5 5 0 0 0 6 0"/>',
  eye='<path d="M2.062 12.348a1 1 0 0 1 0-.696 10.75 10.75 0 0 1 19.876 0 1 1 0 0 1 0 .696 10.75 10.75 0 0 1-19.876 0"/><circle cx="12" cy="12" r="3"/>',
  list='<path d="M3 5h.01M3 12h.01M3 19h.01M8 5h13M8 12h13M8 19h13"/>',
  grid='<rect width="7" height="7" x="3" y="3" rx="1"/><rect width="7" height="7" x="14" y="3" rx="1"/><rect width="7" height="7" x="14" y="14" rx="1"/><rect width="7" height="7" x="3" y="14" rx="1"/>')
def icon(n, x, y, z, c, sw=1.75): return f'<g transform="translate({x} {y}) scale({z / 24})" fill="none" stroke="{c}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{LUCIDE[n]}</g>'
C = 2 * 3.14159 * 33
def otium(Q):
    b = rect(.5, .5, 379, 215, 12, Q["bg"], Q["border"]) + T(16, 28, "Otium", 15, Q["text"], 600)
    b += rect(312, 10, 56, 26, 8, Q["hover"]) + rect(340, 12, 26, 22, 6, Q["surface"]) + icon("list", 319, 16, 14, Q["muted"]) + icon("grid", 346, 16, 14, Q["text"])
    for i, (ic, l, f, m) in enumerate((("person", "Stand up", .75, None), ("glass", "Water", 39 / 60, "39 min"), ("eye", "Eye break", 12 / 60, "12 min"))):
        x = 12 + i * 121; cx = x + 57
        b += rect(x + .5, 44.5, 113, 159, 12, Q["surface"], Q["border"]) + f'<circle cx="{cx}" cy="94" r="33" fill="none" stroke="{Q["track"]}" stroke-width="5"/>'
        b += f'<circle r="33" transform="translate({cx} 94) rotate(-90)" fill="none" stroke="{Q["accent"]}" stroke-width="5" stroke-linecap="round" stroke-dasharray="{C:.1f}" stroke-dashoffset="{C * (1 - f):.1f}"' + (' class="ring"' if i == 0 else "") + "/>"
        b += icon(ic, cx - 13, 81, 26, Q["accent"]) + T(cx, 158, l, 13, Q["text"], 600, "middle")
        b += T(cx, 180, m, 13, Q["muted"], a="middle") if m else "".join(f'<g class="m{n}">{T(cx, 180, f"{n} min", 13, Q["muted"], a="middle")}</g>' for n in (15, 25, 35, 45))
    return f"<g {SYS} class='sys'>{b}</g>"
TABS = [("M", "On tab hoarding and open loops", 52, "#1a73e8"), ("Z", "Zeigarnik effect - Wikipedia", 41, "#5f6368"), ("Y", "Talk: Designing calm software", 23, "#0b6e99"), ("O", "Otium, pull requests", 3, "#2f7d5d"), ("C", "Calendar, this week", 1, "#b3541e")]
def tabber(Q):
    b = rect(.5, .5, 379, 215, 8, Q["bg"], Q["border"])
    for n, s in enumerate(("5 tabs · 0 stale", "5 tabs · 1 stale", "5 tabs · 2 stale", "5 tabs · 3 stale", "2 tabs · 0 stale")): b += f'<g class="s{n}">{T(14, 26, s, 14, Q["text"], 600)}</g>'
    for i, (l, n, d, c) in enumerate(TABS):
        y = 38 + i * 26; old = d >= 7
        b += f'<g class="{"gone" if old else "up"}"' + (f' style="animation-delay:{i * .05:.2f}s"' if old else "") + ">"
        if old: b += f'<g class="h{d}">{rect(8, y, 364, 24, 4, Q["hover"])}</g>'
        b += rect(14, y + 4, 16, 16, 3, c) + T(22, y + 15.8, l, 10, "#fff", 700, "middle") + T(40, y + 17, n, 13, Q["text"])
        b += T(364, y + 17, f"{d}d", 13, Q["muted"], a="end") + (f'<g class="h{d}">{T(330, y + 17, "stale", 13, Q["accent"], 500, "end")}</g>' if old else "") + "</g>"
    b += rect(14.5, 176.5, 132, 28, 4, "none", Q["border"]) + f'<g class="press">{rect(14.5, 176.5, 132, 28, 4, Q["hover"], Q["accent"])}</g><g class="btn">{T(80.5, 195, "Archive all stale", 13, Q["text"], a="middle")}</g>'
    return f"<g {SYS} class='sys'>{b}</g>"
def realm():
    R = REALM; pts = lambda L: "M" + "L".join(f"{x} {y}" for x, y in L) + "Z"
    stars = "".join(f'<circle cx="{(37 * i * i + 53 * i) % 380}" cy="{(29 * i + 13 * i * i) % 82}" r="{.5 + (i % 3) * .28:.2f}" fill="#fff" opacity="{.45 + (i % 4) * .15:.2f}"/>' for i in range(1, 46))
    far = [(150,106),(160,103),(172,105),(182,101),(192,104),(206,103),(214,106)]
    peak = [(128,156),(146,128),(160,116),(172,112),(184,117),(196,109),(206,103),(214,97),(222,104),(230,115),(244,122),(258,134),(270,150),(276,160)]
    lit = [(214,97),(222,104),(230,115),(244,122),(258,134),(270,150),(244,146),(232,130),(222,118)]
    right = [(262,134),(280,120),(292,117),(304,122),(322,112),(340,109),(358,113),(380,117),(380,170),(262,170)]
    dark = [(146,178),(162,158),(178,146),(196,136),(212,134),(226,141),(240,150),(256,146),(276,152),(292,142),(306,135),(320,137),(334,150),(350,164),(380,152),(380,216),(130,216)]
    snowy = [[(212,134),(226,141),(238,150),(226,156),(214,148),(206,150)],[(306,135),(320,137),(332,149),(318,156),(308,146),(298,150)],[(178,146),(190,140),(186,154),(172,160)]]
    return (f'<defs><clipPath id="rc"><rect width="380" height="216" rx="8"/></clipPath>'
      f'<linearGradient id="rn" x2="0" y2="1"><stop stop-color="#0b0a1a"/><stop offset="1" stop-color="#352a55"/></linearGradient>'
      f'<linearGradient id="rd" x2="0" y2="1"><stop stop-color="{R["violet"]}"/><stop offset=".62" stop-color="{R["haze"]}"/><stop offset=".8" stop-color="#cfa3a6"/><stop offset="1" stop-color="{R["amber"]}"/></linearGradient>'
      f'<linearGradient id="rg" x2="0" y2="1"><stop stop-color="#b495ac"/><stop offset=".5" stop-color="#80698c"/><stop offset="1" stop-color="#5c4467"/></linearGradient>'
      f'<linearGradient id="rs" x2=".3" y2="1"><stop stop-color="#7a4f72"/><stop offset="1" stop-color="{R["snow"]}"/></linearGradient>'
      f'<radialGradient id="ru"><stop stop-color="#ffe9bd"/><stop offset=".25" stop-color="#ffc67e" stop-opacity=".75"/><stop offset="1" stop-color="#ffb066" stop-opacity="0"/></radialGradient></defs>'
      f'<g clip-path="url(#rc)"><rect width="380" height="108" fill="url(#rn)"/><rect width="380" height="108" fill="url(#rd)" class="dawn"/><g class="stars">{stars}</g>'
      f'<g class="dawn"><g class="sun"><circle cx="318" cy="100" r="62" fill="url(#ru)"/><circle cx="318" cy="100" r="9" fill="#fff6df"/></g></g>'
      f'<rect y="106" width="380" height="110" fill="url(#rg)"/><path d="{pts(far)}" fill="#8b7296"/>'
      f'<path d="{pts(peak)}" fill="#5f4a69"/><path d="{pts(lit)}" fill="#c98f86" class="dawn"/><path d="{pts(right)}" fill="#6a4f68"/><path d="{pts(dark)}" fill="{R["rock"]}"/>'
      + "".join(f'<path d="{pts(s)}" fill="#9a7f9c"/>' for s in snowy) +
      f'<path d="M0 216V210C40 200 84 203 124 199C168 192 196 170 238 157C262 150 280 152 300 163C326 180 350 194 380 204V216Z" fill="url(#rs)"/><path d="M124 199C168 192 196 170 238 157C262 150 280 152 300 163" fill="none" stroke="#e2a88f" stroke-width="1.2" class="dawn"/>'
      f'<rect y="106" width="380" height="110" fill="#0b0a1a" opacity=".62" class="dark"/></g>')

PAST = [("Oracle NetSuite", "UX Designer II", "2023–2026"), ("Capillary Technologies", "Product Design Intern", "2023"), ("MIT Institute of Design", "M.Des, User Experience", "2021–2023")]

# ---------- tool logos, drawn once and reused ----------
# Figma and VS Code from Devicon (MIT); Claude, OpenAI, GitHub and Cursor from Simple Icons (CC0);
# Paper's mark from paper.design; Antigravity from its app icon.
TOOLS = dict(figma="Figma", paper="Paper", claude="Claude Code", openai="OpenAI Codex", antigravity="Antigravity", vscode="VS Code", cursor="Cursor", github="GitHub")
def logos(P):
    d, out = Path(__file__).resolve().parents[1] / "icons", ""
    for n in TOOLS:
        if n == "antigravity":
            out += f'<symbol id="i-{n}" viewBox="6 6 52 52"><image width="64" height="64" href="data:image/png;base64,{base64.b64encode((d / "antigravity.png").read_bytes()).decode()}"/></symbol>'; continue
        s = (d / f"{n}.svg").read_text(); vb = re.search(r'viewBox="([^"]+)"', s)[1]
        s = re.sub(r"<title>.*?</title>", "", re.search(r"<svg[^>]*>(.*)</svg>", s, re.S)[1])
        s = re.sub(r'id="(\w+)"', rf'id="{n}-\1"', s); s = re.sub(r"url\(#(\w+)\)", rf"url(#{n}-\1)", s)
        c = {"claude": "#D97757"}.get(n, P["text"]); out += f'<symbol id="i-{n}" viewBox="{vb}"><g fill="{c}">{s}</g></symbol>'
    return out
def tool(P, n, x, y, z=17):                      # y is the text baseline; returns the mark with its name
    return f'<use href="#i-{n}" x="{x}" y="{y - z * .5 - 5:.1f}" width="{z}" height="{z}"/>' + t(x + z + 7, y, TOOLS[n], "caption", P["text"])

# ---------- native frames: where each app really lives ----------
def tray(x, y, z, c):                            # Otium's own menu bar icon
    k = z / 580
    return (f'<g transform="translate({x} {y}) scale({k:.4f}) translate(-222 -222)"><circle cx="512" cy="512" r="250" fill="none" stroke="{c}" stroke-opacity=".35" stroke-width="70"/>'
            f'<path d="M512 262A250 250 0 1 1 262 512" fill="none" stroke="{c}" stroke-width="70" stroke-linecap="round"/><path d="M387 578A125 125 0 0 1 637 578Z" fill="{c}"/><path d="M352 578H672" stroke="{c}" stroke-width="48" stroke-linecap="round"/></g>')
def mac(w, h, k, art, dark, m):
    """A Mac desktop. The app hangs from its menu bar icon. Returns the art and the icon's centre."""
    bar, ink = ("#1b2622", "#f2f6f4") if dark else ("#eef4f0", "#1c2622"); ix = 200 if m else 262; pw = 380 * k
    px = min(max(ix - pw / 2, 8), w - pw - 8)
    b = (f'<defs><clipPath id="mc"><rect width="{w}" height="{h}" rx="10"/></clipPath><linearGradient id="mw" x2=".6" y2="1"><stop stop-color="#a9cbb9"/><stop offset="1" stop-color="#5b8a77"/></linearGradient></defs>'
         f'<g clip-path="url(#mc)"><rect width="{w}" height="{h}" fill="url(#mw)"/><circle cx="{w * .2:.0f}" cy="{h}" r="{h * .62:.0f}" fill="#fff" opacity=".13"/><path d="M0 {h * .8:.0f}H{w}V{h}H0Z" fill="#2f5145" opacity=".28"/>'
         f'<rect width="{w}" height="26" fill="{bar}"/>')
    x = 14
    for s, wt, a in (("Finder", 700, 52), ("File", 400, 34), ("Edit", 400, 36), ("View", 400, 0))[:2 if m else 4]: b += T(x, 17.5, s, 13, ink, wt); x += a
    b += '<g class="on1">' + rect(ix - 15, 3, 30, 20, 5, ink, None, 'opacity=".18"') + "</g>" + tray(ix - 8, 5, 16, ink)
    r = w - 14; b += T(r, 17.5, "9:41" if m else "Mon 9:41 AM", 13, ink, 500, "end"); r -= 44 if m else 94
    b += rect(r - 22.5, 8.5, 20, 10, 3, "none", ink, 'stroke-opacity=".5"') + rect(r - 20.5, 10.5, 13, 6, 1.5, ink) + f'<path d="M{r - 1} 11.5v4" stroke="{ink}" stroke-opacity=".5" stroke-width="1.5"/>'
    wx = r - 40; b += f'<path d="M{wx - 7} 11.5a10 10 0 0 1 14 0M{wx - 4} 14.7a5.6 5.6 0 0 1 8 0" fill="none" stroke="{ink}" stroke-width="1.7" stroke-linecap="round"/><circle cx="{wx}" cy="18" r="1.3" fill="{ink}"/>'
    b += f'</g><g class="pop1" style="transform-origin:{ix}px 28px">' + rect(px, 34, pw, 216 * k, 12, "#000", None, 'opacity=".35" filter="url(#sh)"') + f'<g transform="translate({px:.1f} 31) scale({k})">{art}</g></g>'
    return f'<g {SYS} class="sys">{b}</g>', (ix, 13)
def chrome(w, h, k, art, dark, m):
    """A Chrome window. Tabber opens from the toolbar, and archived tabs leave the strip."""
    strip, on, field, ink, mut, page, line = ("#1f2023", "#3a3b3f", "#28292c", "#e8eaed", "#9aa0a6", "#151618", "#292b2e") if dark else ("#dee3ea", "#ffffff", "#eff2f6", "#202124", "#5f6368", "#ffffff", "#e6e9ed")
    pw = 380 * k; px = w - pw - 8; ix = w - 50; tw = (w - (58 if m else 84)) / 5; x0 = 12 if m else 62
    b = f'<defs><clipPath id="cc"><rect width="{w}" height="{h}" rx="10"/></clipPath></defs><g clip-path="url(#cc)"><rect width="{w}" height="{h}" fill="{page}"/><rect width="{w}" height="34" fill="{strip}"/>'
    if not m: b += "".join(f'<circle cx="{16 + i * 16}" cy="17" r="5" fill="{c}"/>' for i, c in enumerate(("#ff5f57", "#febc2e", "#28c840")))
    short = ("On tab…", "Zeigar…", "Design…", "Otium", "Calen…")
    for i, (l, n, d, c) in enumerate(TABS):
        X = x0 + i * tw; b += f'<g class="{"gone" if d >= 7 else "strip"}">' + (f'<path d="M{X:.1f} 34V14a7 7 0 0 1 7-7H{X + tw - 7:.1f}a7 7 0 0 1 7 7V34Z" fill="{on}"/>' if i == 3 else "")
        b += rect(round(X + 7, 1), 14, 12, 12, 3, c) + T(round(X + 13, 1), 23.2, l, 8, "#fff", 700, "middle") + T(round(X + 23, 1), 24, short[i], 11, ink if i == 3 else mut) + "</g>"
    b += f'<rect y="34" width="{w}" height="32" fill="{on}"/><path d="M22 45l-5 5 5 5M17 50h11" fill="none" stroke="{mut}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>' + rect(40, 39, w - 122, 22, 11, field) + T(54, 54, "github.com", 12, mut)
    b += '<g class="on2">' + rect(ix - 13, 37, 26, 26, 13, ink, None, 'opacity=".16"') + "</g>" + rect(ix - 8, 42, 16, 16, 4, "#1c4fb8") + icon("list", ix - 5.5, 44.5, 11, "#fff", 2.6) + "".join(f'<circle cx="{w - 20}" cy="{y}" r="1.5" fill="{mut}"/>' for y in (45, 50, 55))
    b += "".join(rect(24, 90 + i * 24, (w - 48) * f, 9, 4.5, line) for i, f in enumerate((.42, .86, .78, .82, .6, .8, .5)) if 90 + i * 24 < h - 14)
    b += f'</g><g class="pop2" style="transform-origin:{ix}px 64px">' + rect(px, 72, pw, 216 * k, 10, "#000", None, 'opacity=".4" filter="url(#sh)"') + f'<g transform="translate({px:.1f} 68) scale({k})">{art}</g></g>'
    return f'<g {SYS} class="sys">{b}</g>', (ix, 50), tw

# ---------- link buttons under the card ----------
# LinkedIn and X marks from Simple Icons (CC0)
MARK = dict(linkedin="M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433c-1.144 0-2.063-.926-2.063-2.065 0-1.138.92-2.063 2.063-2.063 1.14 0 2.064.925 2.064 2.063 0 1.139-.925 2.065-2.064 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z",
  x="M18.901 1.153h3.68l-8.04 9.19L24 22.846h-7.406l-5.8-7.584-6.638 7.584H.474l8.6-9.83L0 1.154h7.594l5.243 6.932ZM17.61 20.644h2.039L6.486 3.24H4.298Z")
def link(P, n, label, w):
    c = ("#0a66c2" if P["bg"] == "#ffffff" else "#4c9be8") if n == "linkedin" else P["text"]
    return svg(w, 44, label, "text{font-family:'SG',system-ui,sans-serif}", rect(.5, .5, w - 1, 43, 12, P["surface"], P["border"]) + f'<path transform="translate(16 13) scale(.75)" d="{MARK[n]}" fill="{c}"/>' + t(44, 27, label, "label", P["text"]))

# ---------- glass: see-through floating surfaces over the coloured scenes ----------
def glass(x, y, w, h, r):
    return (f'<rect x="{x}" y="{y + 6}" width="{w}" height="{h}" rx="{r}" fill="#000" opacity=".2" filter="url(#sh)"/>'
            f'<rect x="{x + .5}" y="{y + .5}" width="{w - 1}" height="{h - 1}" rx="{r}" fill="#000" fill-opacity=".16"/><rect x="{x + .5}" y="{y + .5}" width="{w - 1}" height="{h - 1}" rx="{r}" fill="url(#gl)" stroke="url(#ge)"/>')
GLASS = ('<linearGradient id="gl" x2="0" y2="1"><stop stop-color="#fff" stop-opacity=".26"/><stop offset="1" stop-color="#fff" stop-opacity=".1"/></linearGradient>'
         '<linearGradient id="ge" x2="0" y2="1"><stop stop-color="#fff" stop-opacity=".6"/><stop offset="1" stop-color="#fff" stop-opacity=".18"/></linearGradient>')

# ---------- the career section: now first, the past as a quiet list ----------
NOW = ("Shipping my own apps", "Designed by me, built with Claude Code.", "One is out, two are on the way.")
STORY_H = (156, 310)                             # height on desktop, phone
def story(P, top, m):
    x = 24 if m else 32
    b = f'<circle cx="{x + 6}" cy="{top + 38}" r="9" fill="{P["accent"]}" opacity=".25"/><circle cx="{x + 6}" cy="{top + 38}" r="5" fill="{P["accent"]}"/>' + t(x + 22, top + 43, "Now", "caption", P["accent"], w=500)
    b += T(x, top + 77, NOW[0], 28 if m else 27, P["text"], 700, cls="d") + t(x, top + 104, NOW[1], "caption", P["muted"]) + t(x, top + 124, NOW[2], "caption", P["muted"])
    for i, (n, r, y) in enumerate(PAST):
        if m: z = top + 170 + i * 50; b += t(24, z, n, "title", P["text"]) + t(24, z + 18, r, "caption", P["muted"]) + t(376, z, y, "caption", P["muted"], "end")
        else: z = top + 48 + i * 36; b += t(372, z, n, "title", P["text"]) + t(562, z, r, "caption", P["muted"]) + t(814, z, y, "caption", P["muted"], "end")
    return b
