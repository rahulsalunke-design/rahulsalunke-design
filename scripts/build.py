"""Builds the profile card into assets/: card-<dark|light>-<d|m>.svg (d = desktop, m = phone).
Run: python3 scripts/build.py"""
import random, re
from pathlib import Path
from system import *
from parts import *
O = Path(__file__).resolve().parents[1] / "assets"; O.mkdir(exist_ok=True)
OTIUM_VERSION = "v2.3"  # update when a new Otium release is out
ADV = {300: dict(R=631,S=616,a=574,e=598,h=612,k=527,l=236,n=612,u=611), 700: dict(R=632,S=606,a=578,e=577,h=616,k=564,l=266,n=616,u=616)}  # measured in the browser

def still(kind, th):
    """A product demo frozen at its best moment, for the first scene."""
    if kind == "realm": s = re.sub(r'<rect [^>]*class="dark"/>', "", realm()); s = re.sub(r'id="r([a-z])"', r'id="p\1"', s); s = re.sub(r"url\(#r([a-z])\)", r"url(#p\1)", s).replace('class="stars"', 'opacity=".35"')
    elif kind == "otium": s = re.sub(r'<g class="m(?:15|25|35)">.*?</g>', "", otium(OTIUM[th]))
    else: s = re.sub(r'<g class="s[0124]">.*?</g>', "", tabber(TABBER[th])); s = re.sub(r'<g class="press">.*?</g>', "", s)
    return re.sub(r' class="(?!sys)[^"]*"', "", s)
def back_name(W, H, x, y1, y2, fs, m):
    c = SCENE["name"]; b = f'<rect width="{W}" height="{H}" fill="{c["bg"]}"/>'
    b += f'<text x="{-30 if m else 120}" y="{H + (20 if m else 70)}" font-size="{560 if m else 880}" fill="{c["deep"]}" class="d wt" font-weight="700">R</text>'
    g = ""
    for y in (y1, y2):
        for k in (0, .496, .7): g += f'<path d="M0 {y - fs * k:.1f}H{W}"/>'
    css = ""; n = 0
    for word, y in (("Rahul", y1), ("Salunke", y2)):
        a = b7 = 0
        for ch in word + "|":
            X = x + b7 * fs / 1000; dx = (a - b7) * fs / 1000
            g += f'<g class="gv" style="--g:{dx:.2f}px"><path d="M{X:.1f} {y - fs * .8:.1f}V{y + fs * .1:.1f}"/></g>'
            if ch != "|": a += ADV[300][ch]; b7 += ADV[700][ch]
    return b + f'<g stroke="{c["ink"]}" stroke-opacity=".34" fill="none">{g}</g>'
def back_otium(W, H, cx, cy, r):
    """A ring rising behind the settings panel; it fills along with the Stand up timer."""
    c = SCENE["otium"]; L = 2 * 3.14159 * r; w = r * .28; b = f'<rect width="{W}" height="{H}" fill="{c["bg"]}"/>'
    b += "".join(f'<circle cx="{cx}" cy="{cy}" r="{r * k:.0f}" fill="none" stroke="{c["deep"]}" stroke-width="{w:.0f}"/>' for k in (1.75, 2.5, 3.25, 4, 4.75))
    b += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#3f6a5a" stroke-width="{w:.0f}"/>'
    b += f'<circle r="{r}" transform="translate({cx} {cy}) rotate(180)" fill="none" stroke="{c["lit"]}" stroke-width="{w:.0f}" stroke-linecap="round" stroke-dasharray="{L:.0f}" stroke-dashoffset="{L * .625:.0f}" class="big"/>'
    return b, L
def back_tabber(W, H, n):
    c = SCENE["tabber"]; b = f'<rect width="{W}" height="{H}" fill="{c["bg"]}"/>'; R = random.Random(7); hues = ["#ffb63d", "#ff7a59", "#7fe0b8", "#a9c7ff", "#ff9ecb", "#ffffff"]
    cols = 4 if n < 40 else 7; rows = n // cols; cw, ch = W / cols, H / rows
    for i in range(n):
        x = (i % cols) * cw + R.uniform(-14, 14) + (cw / 2 if (i // cols) % 2 else 0) - cw * .3; y = (i // cols) * ch + R.uniform(-6, 6) + 4; a = R.uniform(-9, 9); w = R.uniform(104, 138)
        keep = i in (cols * (rows - 1) + cols // 2, cols * (rows - 1) + 1)
        b += f'<g transform="translate({x:.0f} {y:.0f}) rotate({a:.1f})"><g class="{"" if keep else "fall"}" style="animation-delay:{R.uniform(0, .45):.2f}s"><rect width="{w:.0f}" height="32" rx="8" fill="#2f63cf" stroke="#5b87e4"/><circle cx="16" cy="16" r="6" fill="{R.choice(hues)}"/><rect x="30" y="13" width="{w - 60:.0f}" height="6" rx="3" fill="#8fb0f2"/><path d="M{w - 19:.0f} 12l8 8m0-8l-8 8" stroke="#8fb0f2" stroke-width="1.6" stroke-linecap="round"/></g></g>'
    return b
def back_realm(k, W):
    """The summit view, mirrored so the sunrise stays clear of the settings panel."""
    s = realm().replace('cx="318"', 'cx="256"').replace('fill="#8b7296"/>', 'fill="#8b7296" class="dawn"/>').replace('<rect width="380" height="216" rx="8"/>', '<rect width="380" height="216"/>')
    return f'<g transform="translate({W + (380 * k - W) / 2:.0f} 0) scale({-k} {k})">{s}</g>'

NAV = [("Rahul Salunke", "Rahul", 151), ("Otium", "Otium", 93), ("Tabber", "Tabber", 100), ("Digital Experience Realm", "Realm", 225)]
def card(th, m):
    """Reading order: who or what, then the demo with its settings beside it, then past work."""
    P = COLOR[th]; W, H, ch = (400, 796, 364) if m else (846, 560, 468)      # ch = height of the coloured scene
    left = 10 if m else 32; oy = 134 if m else 176; k = 1 if m else 1.2      # demo position and scale
    ox = left; dw, dh = 380 * k, 216 * k
    panels = [(0, ch, 400, 0)] * 4 if m else [(508, 84, 306, 106)] + [(508, oy, 306, dh)] * 3
    q = [24] * 4 if m else [528] * 4; sw = 352 if m else 266
    sy = [ch + 62] * 4 if m else [134] + [oy + 54] * 3; fr = [1, 2 / 3, 1, 1]
    nav, x = [], 14 if m else 28
    for full, short, w in NAV: w = 93 if m else w; nav.append((x, 14 if m else 18, w)); x += w
    pick = lambda i: (nav[i][0] + nav[i][2] * .7, nav[i][1] + 20); knob = lambda i, f: (q[i] + sw * f + 2, sy[i] + 2); btn = (ox + 96 * k, oy + 192 * k)
    g0 = [.2] + [s + .3 + MOTION["move"] for s in S[1:4]]; g1 = [g + MOTION["drag"] for g in g0]; click = g1[2] + 1.3; G = lambda i: g0[i] + .15
    css = "".join(show(f"sc{i}", S[i], S[i + 1], int(i == 0)) for i in range(4)); cu = [(0, at(*knob(0, 0)))]
    for i in range(4):
        cu += ([(S[i] + .3, at(*pick(i)))] if i else []) + [(g0[i], at(*knob(i, 0))), (G(i), at(*knob(i, 0))), (g1[i], at(*knob(i, fr[i]))), (g1[i] + .5, at(*knob(i, fr[i])))]
        if i == 2: cu += [(click - .1, at(*btn)), (S[3] - 1, at(*btn))]
        cu.append((S[i + 1] - .02, at(*(pick(i + 1) if i < 3 else knob(0, 0)))))
        css += K(f"k{i}", [(0, at(0, 0)), (G(i), at(0, 0)), (g1[i], at(sw * fr[i], 0)), (D, at(sw * fr[i], 0))], at(sw * fr[i], 0) + ";") + K(f"f{i}", [(0, "transform:scaleX(0)"), (G(i), "transform:scaleX(0)"), (g1[i], "transform:none"), (D, "transform:none")])
    cu.append((D, at(*knob(0, 0)))); css += K("cu", cu, at(*knob(0, 1)) + ";")
    two = lambda c, i, a, z, base="": K(c, [(0, a), (G(i), a), (g1[i], z), (D, z)], base)
    so = lambda v: f"stroke-dashoffset:{v:.1f}"
    css += two("wt", 0, "font-weight:300", "font-weight:700") + two("gv", 0, "transform:translateX(var(--g))", "transform:none") + two("ring", 1, so(C * .75), so(C * .25))
    bo, L = back_otium(W, ch, *((318, 134, 48) if m else (726, oy, 88))); css += two("big", 1, so(L * .875), so(L * .625))
    d = g1[1] - G(1); c1, c2, c3 = G(1) + d * .38, G(1) + d * .52, G(1) + d * .7
    css += step("m15", 0, c1) + step("m25", c1, c2) + step("m35", c2, c3) + step("m45", c3, D, 1); xs = {}
    for n, e in ((52, .39), (41, .49), (23, .62)): xs[n] = G(2) + (g1[2] - G(2)) * e; css += K(f"h{n}", [(0, op(0)), (xs[n], op(0)), (xs[n] + .15, op(1)), (D, op(1))])
    css += step("s0", 0, xs[52]) + step("s1", xs[52], xs[41]) + step("s2", xs[41], xs[23]) + step("s3", xs[23], click + .1) + step("s4", click + .1, D, 1)
    css += K("btn", [(0, op(.5)), (xs[52], op(.5)), (xs[52] + .15, op(1)), (click + .2, op(1)), (click + .4, op(.5)), (D, op(.5))]) + K("press", [(0, op(0)), (click - .1, op(0)), (click, op(1)), (click + .25, op(0)), (D, op(0))], "opacity:0;")
    gone = "opacity:0;transform:translateX(-14px)"; css += K("gone", [(0, "opacity:1;transform:none"), (click + .1, "opacity:1;transform:none"), (click + .35, gone), (D, gone)], "opacity:0;") + K("up", [(0, at(0, 0)), (click + .3, at(0, 0)), (click + .75, at(0, -78)), (D, at(0, -78))], at(0, -78) + ";")
    fall = "opacity:0;transform:translateY(120px) rotate(8deg)"; css += K("fall", [(0, "opacity:1;transform:none"), (click + .1, "opacity:1;transform:none"), (click + .8, fall), (D, fall)], "", "cubic-bezier(.5,0,.75,.4)")
    css += two("dawn", 3, op(0), op(1)) + two("stars", 3, op(1), op(.25)) + two("dark", 3, op(.62), op(0), "opacity:0;") + two("sun", 3, at(0, 34), at(0, 0))
    css += "text{font-family:'SG',system-ui,sans-serif;font-variant-numeric:tabular-nums}.sys text{font-family:inherit}.d{font-kerning:none}"

    ink = lambda n: SCENE[n]["ink"]; tx = 20 if m else 32
    shadow = lambda X, Y, w, h, o=.28: f'<rect x="{X}" y="{Y + 8}" width="{w}" height="{h}" rx="12" fill="#000" opacity="{o}" filter="url(#sh)"/>'
    def head(name, line, c):          # every project opens with its name and one line
        return f'<text x="{tx}" y="{92 if m else 118}" font-size="{27 if m else 40}" fill="{c}" font-weight="700" class="d">{name}</text>' + t(tx + 1, 117 if m else 148, line, "body", c)
    demo = lambda art: shadow(ox, oy, dw, dh) + f'<g transform="translate({ox} {oy}) scale({k})">{art}</g>'
    # who
    fs, y1, y2 = (70, 122, 188) if m else (96, 146, 234)
    sc0 = back_name(W, ch, tx, y1, y2, fs, m) + "".join(f'<text x="{tx}" y="{y}" font-size="{fs}" fill="{ink("name")}" font-weight="700" class="d wt">{w}</text>' for w, y in (("Rahul", y1), ("Salunke", y2)))
    sc0 += t(tx + 2, 216 if m else 268, "UX designer who builds. Open to roles." if m else "UX designer who builds the thing too. Open to UX and product design roles.", "body", ink("name"))
    pk, gap0, py = (.29, 13, 240) if m else (.648, 21.6, 288); pw, ph = 380 * pk, 216 * pk
    for i, (kind, n, st) in enumerate((("otium", "Otium", "Out now"), ("tabber", "Tabber", "WIP"), ("realm", "Realm" if m else "Digital Experience Realm", "WIP"))):
        X = tx + i * (pw + gap0); sc0 += shadow(X, py, pw, ph, .3) + f'<g transform="translate({X:.1f} {py}) scale({pk})">{still(kind, th)}</g>'
        sc0 += t(f"{X + 2:.1f}", py + ph + (20 if m else 23), n, "title", ink("name")) + (t(f"{X + 2:.1f}", py + ph + 37, st, "caption", ink("name"), w=500) if m else t(f"{X + pw - 2:.1f}", py + ph + 23, st, "caption", ink("name"), "end", w=500))
    # projects
    sc1 = bo + head("Otium", "Pomodoro for your body." if m else "Pomodoro for your body: stand, sip and look away, each on its own clock.", ink("otium")) + demo(otium(OTIUM[th]))
    veil = f'<rect width="{W}" height="{oy + 30}" fill="url(#veil)"/>'
    sc2 = back_tabber(W, ch, 32 if m else 77) + veil + head("Tabber", "Find the tabs gathering dust, then clear them." if m else "Find the tabs gathering dust, then clear them out in one go.", ink("tabber")) + demo(tabber(TABBER[th]))
    sc3 = back_realm(1.7 if m else 2.3, W) + head("Digital Experience Realm", "Everest, Antarctica, Point Nemo." if m else "Everest, Antarctica, Point Nemo. Go there, look around, stay a while.", "#ffffff")

    bg = SCENE["tabber"]["bg"]
    b = (f'<defs><clipPath id="card"><rect width="{W}" height="{H}" rx="12"/></clipPath><clipPath id="cv"><rect width="{W}" height="{ch}"/></clipPath><filter id="sh" x="-20%" y="-20%" width="140%" height="150%"><feGaussianBlur stdDeviation="12"/></filter>'
         f'<linearGradient id="veil" x2="0" y2="1"><stop offset=".78" stop-color="{bg}"/><stop offset="1" stop-color="{bg}" stop-opacity="0"/></linearGradient></defs><g clip-path="url(#card)">')
    b += '<g clip-path="url(#cv)">' + "".join(f'<g class="sc{i}">{s}</g>' for i, s in enumerate((sc0, sc1, sc2, sc3))) + "</g>"
    b += f'<rect y="{ch}" width="{W}" height="{H - ch}" fill="{P["surface"]}"/>'
    panel = lambda X, Y, w, h: shadow(X, Y, w, h, .22) + rect(X + .5, Y + .5, w - 1, h - 1, 12, P["surface"], P["border"])
    # navigation
    b += panel(10, 10, 380, 40) if m else panel(24, 14, sum(n[2] for n in NAV) + 8, 44)
    chips = [("#cf3a1c", None), ("#2f5145", "eye"), ("#1c4fb8", "list"), ("#513d68", None)]
    for i, ((X, Y, w), n) in enumerate(zip(nav, NAV)):
        b += f'<g class="sc{i}">{rect(X, Y, w, 32 if m else 36, 8, P["selected"])}</g>'
        if m: b += t(X + w / 2, Y + 21, n[1], "label", P["text"], "middle"); continue
        c, ic = chips[i]; b += rect(X + 8, Y + 7, 22, 22, 6, c)
        b += {0: T(X + 19, Y + 22.5, "R", 13, "#fff", 700, "middle", "d"), 3: f'<path d="M{X + 11} {Y + 24.5}l5-8 3 4 3-3 5 7z" fill="#f0bd86"/>'}.get(i) or icon(ic, X + 12.5, Y + 11.5, 13, "#fff", 2.2)
        b += t(X + 38, Y + 23, n[0], "label", P["text"])
    # settings, right beside the thing they change
    o, kt = OTIUM[th], TABBER[th]; N = SCENE
    about = [("Font", "Space Grotesk"), ("Does", "Design, code"), ("Based in", "India")] if m else []
    info = [("Weight", "Light", "Bold", about, [N["name"]["deep"], N["name"]["bg"], N["name"]["ink"]] if m else []),
            ("Stand up every", "15 min", "60 min", [("Type", "macOS app"), ("Status", f"{OTIUM_VERSION} out now"), ("Built with", "Electron, React")], [N["otium"]["bg"], N["otium"]["lit"], o["accent"], o["surface"]]),
            ("Untouched for", "60 days", "7 days", [("Type", "Chrome extension"), ("Status", "In progress"), ("Built with", "JavaScript")], [N["tabber"]["bg"], kt["accent"], kt["hover"], kt["bg"]]),
            ("Time of day", "Night", "Dawn", [("Type", "Web experience"), ("Status", "In progress"), ("Built with", "Three.js")], [REALM[c] for c in ("night", "violet", "haze", "amber")])]
    for i, (la, lo, hi, meta, sws) in enumerate(info):
        dx, my, gap = (100, sy[i] + 66, 26) if m else (104, sy[i] + 76, 31)
        b += f'<g class="sc{i}">' + ("" if m else panel(*panels[i])) + t(q[i], sy[i] - 20, la, "title", P["text"]) + slider(P, q[i], sy[i], sw, i, lo, hi, fr[i]) + "".join(t(q[i], my + j * gap, a, "caption", P["muted"]) + t(q[i] + dx, my + j * gap, v, "caption", P["text"]) for j, (a, v) in enumerate(meta))
        cy = my + 3 * gap; b += (t(q[i], cy, "Colours", "caption", P["muted"]) + "".join(rect(q[i] + dx + j * 24 + .5, cy - 14.5, 19, 19, 5, c, P["border"]) for j, c in enumerate(sws)) if sws else "") + "</g>"
    # past work, last and quiet
    top = ch + 238 if m else ch; b += f'<path d="M0 {top}H{W}" stroke="{P["border"]}"/>' + t(24 if m else 32, top + (32 if m else 27), "Before this", "caption", P["muted"], w=500)
    for i, (n, ro, y) in enumerate(PAST):
        if m: z = top + 60 + i * 42; b += t(24, z, n, "title", P["text"]) + t(24, z + 18, ro, "caption", P["muted"]) + t(376, z, y, "caption", P["muted"], "end")
        else: b += t(32 + i * 268, top + 53, n, "title", P["text"]) + t(32 + i * 268, top + 73, f"{ro}, {y}", "caption", P["muted"])
    b += "</g>" + rect(.5, .5, W - 1, H - 1, 12, "none", P["border"]) + f'<g class="cu">{CURSOR(dict(text="#111111", bg="#ffffff"))}</g>'
    return svg(W, H, "Rahul Salunke's work in four full-colour scenes. A cursor changes one setting in each: the weight of the name, how often Otium says stand up, when Tabber calls a tab stale, and the time of day on Everest.", css, b)

for th in COLOR:
    for m, s in ((0, "d"), (1, "m")): (O / f"card-{th}-{s}.svg").write_text(card(th, m))
