"""Builds the profile card into assets/: card-<dark|light>-<d|m>.svg (d = desktop, m = phone).
Run: python3 scripts/build.py"""
import random, re, sys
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

NAV = [("Otium", "Otium", 93), ("Tabber", "Tabber", 100), ("Digital Experience Realm", "Realm", 225)]
MADE = [[], ["claude", "vscode"], ["claude", "vscode"], ["claude", "paper", "antigravity"]]      # tools used on each project
def card(th, m, native):
    """Reading order: who or what, then the demo with its settings beside it, then past work."""
    P = COLOR[th]; ch = ((422 if native else 364) if m else (493 if native else 468)); W, H = (400, ch + 620) if m else (846, ch + 170)   # ch = height of the coloured scene
    left = 10 if m else 32; oy = 134 if m else 176; k = 1 if m else 1.2      # demo position and scale
    ox = left; dw, dh = (380 if m else 456), (274 if m else 284) if native else 216 * k
    kp = .94 if m else .98; dark = th == "dark"
    panels = [(0, ch, 400, 0)] * 4 if m else [(508, 40, 306, 106)] + [(508, oy, 306, dh)] * 3
    q = [24] * 4 if m else [528] * 4; sw = 352 if m else 266
    sy = [ch + 62] * 4 if m else [90] + [oy + 54] * 3; fr = [1, 2 / 3, 1, 1]
    nav, x = [], 14 if m else 28
    for full, short, w in NAV: w = 124 if m else w; nav.append((x, 14 if m else 18, w)); x += w
    e = (ch - 364) / 2; pk, gap0, py = (.29, 13, 226 + e) if m else (.648, 21.6, ch - 180); pw, ph = 380 * pk, 216 * pk; tx = 20 if m else 32
    pick = lambda i: (tx + pw * .6, py + ph * .6) if i == 1 else (nav[i - 1][0] + nav[i - 1][2] * .7, nav[i - 1][1] + 20)   # Otium opens from its preview
    knob = lambda i, f: (q[i] + sw * f + 2, sy[i] + 2)
    if native: art1, i1 = mac(dw, dh, kp, otium(OTIUM[th]), dark, m); art2, i2, tw = chrome(dw, dh, kp, tabber(TABBER[th]), dark, m); spot = {1: i1, 2: i2}
    btn = (ox + dw - 380 * kp - 8 + 96 * kp, oy + 68 + 192 * kp) if native else (ox + 96 * k, oy + 192 * k)
    w8 = [0, 1.25, 1.25, 0] if native else [0] * 4; g0 = [.2] + [S[i] + .3 + w8[i] + MOTION["move"] for i in (1, 2, 3)]; g1 = [g + MOTION["drag"] for g in g0]; click = g1[2] + 1.3; G = lambda i: g0[i] + .15
    css = "".join(show(f"sc{i}", S[i], S[i + 1], int(i == 0)) for i in range(4)); cu = [(0, at(*knob(0, 0)))]
    for i in range(4):
        cu += ([(S[i] + .3, at(*pick(i)))] if i else []) + ([(S[i] + .85, at(ox + spot[i][0], oy + spot[i][1])), (S[i] + 1.5, at(ox + spot[i][0], oy + spot[i][1]))] if w8[i] else []) + [(g0[i], at(*knob(i, 0))), (G(i), at(*knob(i, 0))), (g1[i], at(*knob(i, fr[i]))), (g1[i] + .5, at(*knob(i, fr[i])))]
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
    css += show("nv", S[1], D)
    for i in (1, 2) if native else ():           # the app opens from its icon
        o0, a0, z0 = S[i] + .95, "opacity:0;transform:translateY(-6px) scale(.95)", "opacity:1;transform:none"
        css += K(f"pop{i}", [(0, a0), (o0, a0), (o0 + .22, z0), (D, z0)], "", "cubic-bezier(.2,.8,.2,1)") + K(f"on{i}", [(0, op(0)), (o0 - .05, op(0)), (o0, op(1)), (D, op(1))])
    if native: css += K("strip", [(0, at(0, 0)), (click + .3, at(0, 0)), (click + .75, at(-3 * tw, 0)), (D, at(-3 * tw, 0))], at(-3 * tw, 0) + ";")
    css += "text{font-family:'SG',system-ui,sans-serif;font-variant-numeric:tabular-nums}.sys text{font-family:inherit}.d{font-kerning:none}"

    ink = lambda n: SCENE[n]["ink"]
    shadow = lambda X, Y, w, h, o=.28: f'<rect x="{X}" y="{Y + 8}" width="{w}" height="{h}" rx="12" fill="#000" opacity="{o}" filter="url(#sh)"/>'
    def head(name, line, c):          # every project opens with its name and one line
        return f'<text x="{tx}" y="{92 if m else 118}" font-size="{27 if m else 40}" fill="{c}" font-weight="700" class="d">{name}</text>' + t(tx + 1, 117 if m else 148, line, "body", c)
    demo = lambda art, n: shadow(ox, oy, dw, dh) + (f'<g transform="translate({ox} {oy})">{(art1, art2)[n]}</g>' if native else f'<g transform="translate({ox} {oy}) scale({k})">{art}</g>')
    # who
    fs, y1, y2 = (70, 84 + e, 150 + e) if m else (96, 122, 210)
    sc0 = back_name(W, ch, tx, y1, y2, fs, m) + "".join(f'<text x="{tx}" y="{y}" font-size="{fs}" fill="{ink("name")}" font-weight="700" class="d wt">{w}</text>' for w, y in (("Rahul", y1), ("Salunke", y2)))
    sc0 += t(tx + 2, 188 + e if m else 252, "UX designer who builds. Open to roles." if m else "UX designer who builds the thing too. Open to UX and product design roles.", "body", ink("name"))
    for i, (kind, n, st) in enumerate((("otium", "Otium", "Out now"), ("tabber", "Tabber", "WIP"), ("realm", "Realm" if m else "Digital Experience Realm", "WIP"))):
        X = tx + i * (pw + gap0); sc0 += shadow(X, py, pw, ph, .3) + f'<g transform="translate({X:.1f} {py}) scale({pk})">{still(kind, th)}</g>'
        sc0 += t(f"{X + 2:.1f}", py + ph + (20 if m else 23), n, "title", ink("name")) + (t(f"{X + 2:.1f}", py + ph + 37, st, "caption", ink("name"), w=500) if m else t(f"{X + pw - 2:.1f}", py + ph + 23, st, "caption", ink("name"), "end", w=500))
    # projects
    sc1 = bo + head("Otium", "Pomodoro for your body." if m else "Pomodoro for your body: stand, sip and look away, each on its own clock.", ink("otium")) + demo(otium(OTIUM[th]), 0)
    veil = f'<rect width="{W}" height="{oy + 30}" fill="url(#veil)"/>'
    sc2 = back_tabber(W, ch, 32 if m else 77) + veil + head("Tabber", "Find the tabs gathering dust, then clear them." if m else "Find the tabs gathering dust, then clear them out in one go.", ink("tabber")) + demo(tabber(TABBER[th]), 1)
    sc3 = back_realm(max(1.7 if m else 2.3, ch / 216), W) + head("Digital Experience Realm", "Everest, Antarctica, Point Nemo." if m else "Everest, Antarctica, Point Nemo. Go there, look around, stay a while.", "#ffffff")

    bg = SCENE["tabber"]["bg"]
    b = (f'<defs>{logos(P)}<clipPath id="card"><rect width="{W}" height="{H}" rx="12"/></clipPath><clipPath id="cv"><rect width="{W}" height="{ch}"/></clipPath><filter id="sh" x="-20%" y="-20%" width="140%" height="150%"><feGaussianBlur stdDeviation="12"/></filter>'
         f'<linearGradient id="veil" x2="0" y2="1"><stop offset=".78" stop-color="{bg}"/><stop offset="1" stop-color="{bg}" stop-opacity="0"/></linearGradient></defs><g clip-path="url(#card)">')
    b += '<g clip-path="url(#cv)">' + "".join(f'<g class="sc{i}">{s}</g>' for i, s in enumerate((sc0, sc1, sc2, sc3))) + "</g>"
    b += f'<rect y="{ch}" width="{W}" height="{H - ch}" fill="{P["surface"]}"/>'
    panel = lambda X, Y, w, h: shadow(X, Y, w, h, .22) + rect(X + .5, Y + .5, w - 1, h - 1, 12, P["surface"], P["border"])
    # navigation: projects only, once the first scene hands over
    b += '<g class="nv">' + (panel(10, 10, 380, 40) if m else panel(24, 14, sum(n[2] for n in NAV) + 8, 44))
    chips = [("#2f5145", "eye"), ("#1c4fb8", "list"), ("#513d68", None)]
    for i, ((X, Y, w), n) in enumerate(zip(nav, NAV)):
        b += f'<g class="sc{i + 1}">{rect(X, Y, w, 32 if m else 36, 8, P["selected"])}</g>'
        if m: b += t(X + w / 2, Y + 21, n[1], "label", P["text"], "middle"); continue
        c, ic = chips[i]; b += rect(X + 8, Y + 7, 22, 22, 6, c)
        b += icon(ic, X + 12.5, Y + 11.5, 13, "#fff", 2.2) if ic else f'<path d="M{X + 11} {Y + 24.5}l5-8 3 4 3-3 5 7z" fill="#f0bd86"/>'
        b += t(X + 38, Y + 23, n[0], "label", P["text"])
    b += "</g>"
    # settings, right beside the thing they change
    about = [("Font", "Space Grotesk"), ("Does", "Design, code"), ("Based in", "India")] if m else []
    info = [("Weight", "Light", "Bold", about),
            ("Stand up every", "15 min", "60 min", [("Type", "macOS app"), ("Status", f"{OTIUM_VERSION} out now"), ("Built in", "Electron, React")]),
            ("Untouched for", "60 days", "7 days", [("Type", "Chrome extension"), ("Status", "In progress"), ("Built in", "JavaScript")]),
            ("Time of day", "Night", "Dawn", [("Type", "Web experience"), ("Status", "In progress"), ("Built in", "Three.js")])]
    for i, (la, lo, hi, meta) in enumerate(info):
        dx, my, gap = (100, sy[i] + 66, 26) if m else (88, sy[i] + 74, 28)
        b += f'<g class="sc{i}">' + ("" if m else panel(*panels[i])) + t(q[i], sy[i] - 20, la, "title", P["text"]) + slider(P, q[i], sy[i], sw, i, lo, hi, fr[i]) + "".join(t(q[i], my + j * gap, a, "caption", P["muted"]) + t(q[i] + dx, my + j * gap, v, "caption", P["text"]) for j, (a, v) in enumerate(meta))
        cy = my + 3 * gap; b += t(q[i], cy, "Made with", "caption", P["muted"]) if MADE[i] else ""
        for n, (ox_, oy_) in zip(MADE[i], ((0, 0), (0, 26), (76, 26))): b += tool(P, n, q[i] + dx + ox_, cy + oy_)
        b += "</g>"
    # footer: the path here and the tools. Always visible
    rule = lambda y: f'<path d="M0 {y}H{W}" stroke="{P["border"]}"/>'; head2 = lambda y, s: t(24 if m else 32, y, s, "caption", P["muted"], w=500)
    dot = lambda X, Y, i: f'<circle cx="{X}" cy="{Y}" r="8" fill="{P["accent"]}" opacity=".25"/><circle cx="{X}" cy="{Y}" r="4.5" fill="{P["accent"]}"/>' if i == 3 else f'<circle cx="{X}" cy="{Y}" r="4.5" fill="{P["muted"]}"/>'
    if m:
        top = ch + 256; b += rule(top) + head2(top + 32, "Tool stack")
        for i, n in enumerate(TOOLS): b += tool(P, n, 24 + i % 2 * 176, top + 60 + i // 2 * 27)
        top += 162; b += rule(top) + f'<path d="M28 {top + 29}V{top + 29 + 42 * 3}" stroke="{P["border"]}" stroke-width="2"/>'
        for i, (n, ro, y) in enumerate(PATH): z = top + 34 + i * 42; b += dot(28, z - 5, i) + t(46, z, n, "title", P["text"]) + t(46, z + 18, ro, "caption", P["muted"]) + t(376, z, y, "caption", P["muted"], "end")
    else:
        b += rule(ch) + rule(ch + 92) + head2(ch + 119, "Tool stack")
        for i, (n, ro, y) in enumerate(PATH):
            X = 32 + i * 200; b += dot(X + 5, ch + 23, i) + t(X + 18, ch + 28, y, "caption", P["muted"]) + t(X, ch + 54, n, "title", P["text"]) + t(X, ch + 74, ro, "caption", P["muted"])
            if i < 3: b += f'<path d="M{X + (64 if y == "2023" else 106)} {ch + 23}H{X + 192}" stroke="{P["border"]}" stroke-width="2"/>'
        x = 32
        for n, w in zip(TOOLS, (70, 68, 112, 124, 104, 84, 74, 72)): b += tool(P, n, x, ch + 146); x += w + 9
    b += "</g>" + rect(.5, .5, W - 1, H - 1, 12, "none", P["border"]) + f'<g class="cu">{CURSOR(dict(text="#111111", bg="#ffffff"))}</g>'
    return svg(W, H, "Rahul Salunke's work in four full-colour scenes. A cursor changes one setting in each: the weight of the name, how often Otium says stand up, when Tabber calls a tab stale, and the time of day on Everest.", css, b)

# python3 scripts/build.py [native|clean] [folder]
native = (sys.argv[1:] or ["native"])[0] == "native"; O = Path(sys.argv[2]) if len(sys.argv) > 2 else O
for th in COLOR:
    for m, n in ((False, "d"), (True, "m")): (O / f"card-{th}-{n}.svg").write_text(card(th, m, native))
    for n, label, w in (("linkedin", "LinkedIn", 126), ("x", "@RahulSalunkeux", 186)): (O / f"link-{n}-{th}.svg").write_text(link(COLOR[th], n, label, w))
