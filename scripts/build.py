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
    c = SCENE["otium"]; L = 2 * 3.14159 * r; b = f'<rect width="{W}" height="{H}" fill="{c["bg"]}"/>'
    b += "".join(f'<circle cx="{cx}" cy="{cy}" r="{r * k:.0f}" fill="none" stroke="{c["deep"]}" stroke-width="{r * .13:.0f}"/>' for k in (1.42, 1.84, 2.26))
    b += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#3f6a5a" stroke-width="{r * .13:.0f}"/>'
    ang = [(0, L * .75)]
    b += f'<circle r="{r}" transform="translate({cx} {cy}) rotate(-90)" fill="none" stroke="{c["lit"]}" stroke-width="{r * .13:.0f}" stroke-linecap="round" stroke-dasharray="{L:.0f}" stroke-dashoffset="{L * .25:.0f}" class="big"/>'
    return b, L
def back_tabber(W, H, n):
    c = SCENE["tabber"]; b = f'<rect width="{W}" height="{H}" fill="{c["bg"]}"/>'; R = random.Random(7); hues = ["#ffb63d", "#ff7a59", "#7fe0b8", "#a9c7ff", "#ff9ecb", "#ffffff"]
    cols = 4 if n < 40 else 7; rows = n // cols; cw, ch = W / cols, H / rows
    for i in range(n):
        x = (i % cols) * cw + R.uniform(-14, 14) + (cw / 2 if (i // cols) % 2 else 0) - cw * .3; y = (i // cols) * ch + R.uniform(-6, 6) + 4; a = R.uniform(-9, 9); w = R.uniform(104, 138)
        keep = i in (cols * (rows - 1) + cols // 2, cols * (rows - 1) + 1)
        b += f'<g transform="translate({x:.0f} {y:.0f}) rotate({a:.1f})"><g class="{"" if keep else "fall"}" style="animation-delay:{R.uniform(0, .45):.2f}s"><rect width="{w:.0f}" height="32" rx="8" fill="#2f63cf" stroke="#5b87e4"/><circle cx="16" cy="16" r="6" fill="{R.choice(hues)}"/><rect x="30" y="13" width="{w - 60:.0f}" height="6" rx="3" fill="#8fb0f2"/><path d="M{w - 19:.0f} 12l8 8m0-8l-8 8" stroke="#8fb0f2" stroke-width="1.6" stroke-linecap="round"/></g></g>'
    return b
def back_realm(W, H, k, ox):
    s = realm().replace('cx="318"', 'cx="256"')                       # sun rises off the summit's shoulder
    s = s.replace('fill="#8b7296"/>', 'fill="#8b7296" class="dawn"/>').replace('<rect width="380" height="216" rx="8"/>', '<rect width="380" height="216"/>')
    return f'<g transform="translate({ox} 0) scale({k})">{s}</g>'

def card(th, m):
    P = COLOR[th]; W, H = (400, 778) if m else (846, 520); ch = 346 if m else H
    ox, oy = (10, 74) if m else (222, 112)
    LP = (12, 12, 198, 190); RP = (622, 12, 212, 258); BP = (12, 214, 198, 294)
    q, sw, sy = (24, 352, 408) if m else (RP[0] + 18, RP[2] - 36, RP[1] + 58); fr = [1, 2 / 3, 1, 1]
    names = ["Rahul", "Otium", "Tabber", "Realm"] if m else ["Rahul Salunke", "Otium", "Tabber", "Realm"]
    rows = [(14 + i * 93, 14) for i in range(4)] if m else [(18, 46 + i * 37) for i in range(4)]; rw, rh = (93 if m else 186), (32 if m else 35)
    pick = lambda i: (rows[i][0] + rw * .7, rows[i][1] + 18); knob = lambda i, f: (q + sw * f + 2, sy + 2); btn = (ox + 96, oy + 192)
    g0 = [.2] + [s + .3 + MOTION["move"] for s in S[1:4]]; g1 = [g + MOTION["drag"] for g in g0]; click = g1[2] + 1.3; G = lambda i: g0[i] + .15
    css = "".join(show(f"sc{i}", S[i], S[i + 1], int(i == 0)) for i in range(4))
    cu, hl = [(0, at(*knob(0, 0)))], [(0, at(*rows[0]))]
    for i in range(4):
        cu += ([(S[i] + .3, at(*pick(i)))] if i else []) + [(g0[i], at(*knob(i, 0))), (G(i), at(*knob(i, 0))), (g1[i], at(*knob(i, fr[i]))), (g1[i] + .5, at(*knob(i, fr[i])))]
        if i == 2: cu += [(click - .1, at(*btn)), (S[3] - 1, at(*btn))]
        cu.append((S[i + 1] - .02, at(*(pick(i + 1) if i < 3 else knob(0, 0))))); hl += [(S[i] + .16 if i else 0, at(*rows[i])), (S[i + 1], at(*rows[i]))]
        css += K(f"k{i}", [(0, at(0, 0)), (G(i), at(0, 0)), (g1[i], at(sw * fr[i], 0)), (D, at(sw * fr[i], 0))], at(sw * fr[i], 0) + ";") + K(f"f{i}", [(0, "transform:scaleX(0)"), (G(i), "transform:scaleX(0)"), (g1[i], "transform:none"), (D, "transform:none")])
    cu.append((D, at(*knob(0, 0)))); css += K("cu", cu, at(*knob(0, 1)) + ";") + K("hl", hl, at(*rows[0]) + ";")
    two = lambda c, i, a, z, base="": K(c, [(0, a), (G(i), a), (g1[i], z), (D, z)], base)
    css += two("wt", 0, "font-weight:300", "font-weight:700") + two("gv", 0, "transform:translateX(var(--g))", "transform:none")
    so = lambda v: f"stroke-dashoffset:{v:.1f}"; css += two("ring", 1, so(C * .75), so(C * .25))
    r = 150 if m else 250; bo, L = back_otium(W, ch, W / 2 if m else 412, 180 if m else 262, r); css += two("big", 1, so(L * .75), so(L * .25))
    d = g1[1] - G(1); c1, c2, c3 = G(1) + d * .38, G(1) + d * .52, G(1) + d * .7
    css += step("m15", 0, c1) + step("m25", c1, c2) + step("m35", c2, c3) + step("m45", c3, D, 1); x = {}
    for n, e in ((52, .39), (41, .49), (23, .62)): x[n] = G(2) + (g1[2] - G(2)) * e; css += K(f"h{n}", [(0, op(0)), (x[n], op(0)), (x[n] + .15, op(1)), (D, op(1))])
    css += step("s0", 0, x[52]) + step("s1", x[52], x[41]) + step("s2", x[41], x[23]) + step("s3", x[23], click + .1) + step("s4", click + .1, D, 1)
    css += K("btn", [(0, op(.5)), (x[52], op(.5)), (x[52] + .15, op(1)), (click + .2, op(1)), (click + .4, op(.5)), (D, op(.5))]) + K("press", [(0, op(0)), (click - .1, op(0)), (click, op(1)), (click + .25, op(0)), (D, op(0))], "opacity:0;")
    gone = "opacity:0;transform:translateX(-14px)"; css += K("gone", [(0, "opacity:1;transform:none"), (click + .1, "opacity:1;transform:none"), (click + .35, gone), (D, gone)], "opacity:0;") + K("up", [(0, at(0, 0)), (click + .3, at(0, 0)), (click + .75, at(0, -78)), (D, at(0, -78))], at(0, -78) + ";")
    fall = f"opacity:0;transform:translateY(120px) rotate(8deg)"; css += K("fall", [(0, "opacity:1;transform:none"), (click + .1, "opacity:1;transform:none"), (click + .8, fall), (D, fall)], "", "cubic-bezier(.5,0,.75,.4)")
    css += two("dawn", 3, op(0), op(1)) + two("stars", 3, op(1), op(.25)) + two("dark", 3, op(.62), op(0), "opacity:0;") + two("sun", 3, at(0, 34), at(0, 0))
    css += "text{font-family:'SG',system-ui,sans-serif;font-variant-numeric:tabular-nums}.sys text{font-family:inherit}.d{font-kerning:none}"
    # scenes
    nx, fs = (20, 70) if m else (222, 100); y1, y2 = (112, 178) if m else (104, 196)
    ink = lambda k: SCENE[k]["ink"]
    b = f'<defs><clipPath id="card"><rect width="{W}" height="{H}" rx="12"/></clipPath><clipPath id="cv"><rect width="{W}" height="{ch}"/></clipPath><filter id="sh" x="-20%" y="-20%" width="140%" height="150%"><feGaussianBlur stdDeviation="12"/></filter></defs><g clip-path="url(#card)">'
    shadow = lambda X, Y, w, h, o=.28: f'<rect x="{X}" y="{Y + 8}" width="{w}" height="{h}" rx="12" fill="#000" opacity="{o}" filter="url(#sh)"/>'
    sc0 = back_name(W, ch, nx, y1, y2, fs, m) + "".join(f'<text x="{nx}" y="{y}" font-size="{fs}" fill="{ink("name")}" font-weight="700" class="d wt">{w}</text>' for w, y in (("Rahul", y1), ("Salunke", y2)))
    sc0 += t(nx + 3, y2 + (28 if m else 42), "UX designer who builds. Open to roles." if m else "UX designer who builds the thing too.", "body", ink("name"), w=500) + ("" if m else t(nx + 3, y2 + 66, "Open to UX and product design roles.", "body", ink("name"), w=500))
    k, gap0, py = (.29, 13, 230) if m else (.505, 18, 318); pw, ph = 380 * k, 216 * k
    for i, (kind, n, st) in enumerate((("otium", "Otium", "macOS, out now"), ("tabber", "Tabber", "In progress"), ("realm", "Realm" if m else "Digital Experience Realm", "In progress"))):
        X = nx + i * (pw + gap0); sc0 += shadow(X, py, pw, ph, .3) + f'<g transform="translate({X:.1f} {py}) scale({k})">{still(kind, th)}</g>' + t(f"{X + 2:.1f}", py + ph + (21 if m else 24), n, "label", ink("name"), w=600) + t(f"{X + 2:.1f}", py + ph + (38 if m else 43), "Out now" if m and i == 0 else st, "caption", ink("name"), w=500)
    def demo(k, back, art, l1, l2):
        say = "".join(t(ox + 2, oy + (244 if m else 254) + j * 24, l, "body", ink(k), w=500) for j, l in enumerate((l1, l2)) if l)
        return back + shadow(ox, oy, 380, 216) + f'<g transform="translate({ox} {oy})">{art}</g>' + say
    sc1 = demo("otium", bo, otium(OTIUM[th]), *(("", "") if m else ("Pomodoro for your body: stand, sip and", "look away, each on its own clock.")))
    chip = lambda s, y, w, c: f'<rect x="{ox}" y="{y}" width="{w}" height="34" rx="8" fill="{c}"/>' + t(ox + 12, y + 22.5, s, "body", "#fff", w=500)
    if m: sc1 += chip("Pomodoro for your body, not just your focus.", oy + 222, 380, "#1d362c")
    sc2 = demo("tabber", back_tabber(W, ch, 32 if m else 77), tabber(TABBER[th]), "", "")
    sc2 += chip("Find the tabs gathering dust, then clear them." if m else "Find the tabs, then clear them out in one go.", oy + (222 if m else 234), 380, "#12357f")
    kx = (1.6, -128) if m else (2.41, -30); tx, ty = (22, 92) if m else (222, 84); big = 27 if m else 42
    title = [("Digital Experience Realm", ty)] if m else [("Digital Experience", ty), ("Realm", ty + 44)]
    sc3 = back_realm(W, ch, *kx) + "".join(f'<text x="{tx}" y="{y}" font-size="{big}" fill="#fff" font-weight="600" class="d">{s}</text>' for s, y in title)
    ly = title[-1][1] + (28 if m else 36); sc3 += t(tx + 1, ly, "Everest, Antarctica, Point Nemo.", "body", "#fff", w=500) + ("" if m else t(tx + 1, ly + 24, "Go there, look around, stay a while.", "body", "#fff", w=500))
    b += f'<g clip-path="url(#cv)">' + "".join(f'<g class="sc{i}">{s}</g>' for i, s in enumerate((sc0, sc1, sc2, sc3))) + "</g>"
    # floating panels
    panel = lambda X, Y, w, h: shadow(X, Y, w, h, .22) + rect(X + .5, Y + .5, w - 1, h - 1, 12, P["surface"], P["border"], 'fill-opacity=".97"')
    if m: b += panel(10, 10, 380, 40) + f'<rect y="{ch}" width="{W}" height="{H - ch}" fill="{P["surface"]}"/><path d="M0 584H400" stroke="{P["border"]}"/>'
    else: b += panel(*LP) + panel(*BP) + panel(*RP) + t(28, 36, "Layers", "caption", P["muted"], w=500)
    b += f'<g class="hl">{rect(0, 0, rw, rh, 8, P["selected"])}</g>'
    chips = [("#cf3a1c", None), ("#2f5145", "eye"), ("#1c4fb8", "list"), ("#513d68", None)]
    for i, ((X, Y), n) in enumerate(zip(rows, names)):
        if m: b += t(X + rw / 2, Y + 21, n, "label", P["text"], "middle"); continue
        c, ic = chips[i]; b += rect(X + 8, Y + 6.5, 22, 22, 6, c)
        b += {0: T(X + 19, Y + 22, "R", 13, "#fff", 700, "middle", "d"), 3: f'<path d="M{X + 11} {Y + 24}l5-8 3 4 3-3 5 7z" fill="#f0bd86"/>'}.get(i) or icon(ic, X + 12.5, Y + 11, 13, "#fff", 2.2)
        b += t(X + 40, Y + 22.5, n, "label", P["text"])
    hx, hy = (24, 616) if m else (28, 240); b += t(hx, hy, "Before this", "caption", P["muted"], w=500)
    for i, (n, ro, y) in enumerate(PAST):
        z = hy + (28 if m else 32) + i * (42 if m else 80); b += t(hx, z, n, "title", P["text"], w=600) + t(hx, z + (18 if m else 20), ro, "caption", P["muted"]) + (t(376, z, y, "caption", P["muted"], "end") if m else t(hx, z + 39, y, "caption", P["muted"]))
    o, k = OTIUM[th], TABBER[th]; N = SCENE
    info = [("Weight", "Light", "Bold", [("Font", "Space Grotesk"), ("Does", "Design, code"), ("Based in", "India")], [N["name"]["deep"], N["name"]["bg"], N["name"]["ink"]]),
            ("Stand up every", "15 min", "60 min", [("Type", "macOS app"), ("Status", f"{OTIUM_VERSION} out now"), ("Built with", "Electron")], [N["otium"]["bg"], N["otium"]["lit"], o["accent"], o["surface"]]),
            ("Untouched for", "60 days", "7 days", [("Type", "Chrome"), ("Status", "In progress"), ("Built with", "JavaScript")], [N["tabber"]["bg"], k["accent"], k["hover"], k["bg"]]),
            ("Time of day", "Night", "Dawn", [("Type", "Web"), ("Status", "In progress"), ("Built with", "Three.js")], [REALM[c] for c in ("night", "violet", "haze", "amber")])]
    dx, my, gap = (100, sy + 66, 26) if m else (78, sy + 74, 27)
    for i, (la, lo, hi, meta, sws) in enumerate(info):
        cy = my + 3 * gap; b += f'<g class="sc{i}">' + t(q, sy - 20, la, "title", P["text"]) + slider(P, q, sy, sw, i, lo, hi, fr[i]) + "".join(t(q, my + j * gap, a, "caption", P["muted"]) + t(q + dx, my + j * gap, v, "caption", P["text"]) for j, (a, v) in enumerate(meta))
        b += t(q, cy, "Colours", "caption", P["muted"]) + "".join(rect(q + dx + j * 24 + .5, cy - 14.5, 19, 19, 5, c, P["border"]) for j, c in enumerate(sws)) + "</g>"
    b += "</g>" + rect(.5, .5, W - 1, H - 1, 12, "none", P["border"]) + f'<g class="cu">{CURSOR(dict(text="#111111", bg="#ffffff"))}</g>'
    return svg(W, H, "A design tool showing Rahul Salunke's work in four full-colour scenes. A cursor changes one setting in each: the weight of the name, how often Otium says stand up, when Tabber calls a tab stale, and the time of day on Everest.", css, b)
for th in COLOR:
    for m, s in ((0, "d"), (1, "m")): (O / f"card-{th}-{s}.svg").write_text(card(th, m))
