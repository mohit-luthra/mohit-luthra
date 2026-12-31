"""Draws the still-life of this profile: hero, agent loop, decay and lift figures. python3 assets/make.py"""
import json
import math
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from draw import THEMES, rect, svg, text, width  # noqa: E402

LAYERS = [("Data", "19M rows, cleaned"), ("Causal inference", "with ads vs without"), ("MMM", "where the next rupee goes"),
          ("Agentic AI", "proposes, you approve"), ("P10 to P90", "a range on every answer")]


def plate_art(i, t):
    rnd = random.Random(4)
    if i == 0:
        o = []
        for a in range(9):
            for b in range(9):
                c = [t["tv"], t["youtube"], t["search"], t["creators"]][rnd.randrange(4)] if rnd.random() < .34 else t["faint"]
                o.append(rect(17 + a * 18, 17 + b * 18, 12, 12, c, 3))
        return "".join(o)
    line = lambda pts: "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    if i == 1:
        a = [(16 + k * 4, 128 - k * .7 - 9 * math.sin(k / 3.2)) for k in range(41)]
        b = [(x, y - max(0, k - 18) * 2.5) for k, (x, y) in enumerate(a)]
        area = line(b[18:] + a[18:][::-1]) + "Z"
        return (f'<path d="M88 18V172" stroke="{t["soft"]}" stroke-width="2" stroke-dasharray="4 6"/><path d="{area}" fill="{t["tv"]}" opacity=".22"/>'
                f'<path d="{line(a)}" fill="none" stroke="{t["soft"]}" stroke-width="4" stroke-dasharray="7 6"/>'
                f'<path d="{line(b)}" fill="none" stroke="{t["tv"]}" stroke-width="6" stroke-linecap="round"/>')
    if i == 2:
        o = []
        for c, h, m in (("youtube", 140, 34), ("creators", 104, 60), ("search", 74, 18)):
            p = [(18 + k * 3.9, 168 - h * (k * 4) ** 1.4 / (m ** 1.4 + (k * 4) ** 1.4)) for k in range(41)]
            o.append(f'<path d="{line(p)}" fill="none" stroke="{t[c]}" stroke-width="6" stroke-linecap="round"/><circle cx="{p[17][0]:.1f}" cy="{p[17][1]:.1f}" r="8" fill="{t[c]}" stroke="{t["bg"]}" stroke-width="3"/>')
        return "".join(o)
    if i == 3:
        ns = [(48, 48, "tv"), (142, 48, "search"), (142, 142, "creators"), (48, 142, "youtube")]
        o = [f'<path d="M48 48H142V142H48Z" fill="none" stroke="{t["faint"]}" stroke-width="5"/>',
             f'<path class="run" d="M48 48H142V142H48Z" fill="none" stroke="{t["ink"]}" stroke-width="5" stroke-linecap="round" stroke-dasharray="40 336"/>']
        return "".join(o + [f'<circle cx="{x}" cy="{y}" r="21" fill="{t[c]}" stroke="{t["bg"]}" stroke-width="4"/>' for x, y, c in ns])
    mid = [(16 + k * 4, 132 - k * 1.9) for k in range(41)]
    fan = lambda s: line([(x, y - s * max(0, k - 12) * 1.0) for k, (x, y) in enumerate(mid)] + [(x, y + s * max(0, k - 12)) for k, (x, y) in enumerate(mid)][::-1]) + "Z"
    return (f'<path d="{fan(1.75)}" fill="{t["creators"]}" opacity=".2"/><path d="{fan(.9)}" fill="{t["creators"]}" opacity=".32"/>'
            f'<path d="{line(mid)}" fill="none" stroke="{t["creators"]}" stroke-width="6" stroke-linecap="round"/>')


def hero(th, phone=False):
    t = THEMES[th]
    W, H = (640, 900) if phone else (1280, 560)
    cx, y0, gap, k = (182, 778, 100, 1.02) if phone else (862, 462, 92, .9)
    big = 58 if phone else 62
    lines = [("AI knows everything", 84 if phone else 226), ("except your business.", 152 if phone else 300)]
    b = []
    d = .1
    for s, y in lines:                                       # words rise one after the other
        x = 0 if not phone else 8
        for wd in s.split(" "):
            b.append(text(x, y, wd, big, t["ink"], 500, "start", f'class="w" style="animation-delay:{d:.2f}s"'))
            x += width(wd + " ", big, 500)
            d += .09
    sub = ["I build the part it is missing,", "and make it prove its numbers."]
    for j, s in enumerate(sub):
        b.append(text(8 if phone else 0, (208 if phone else 366) + j * 38, s, 29 if phone else 30, t["soft"], 400, "start", f'class="w" style="animation-delay:{.75 + j * .1:.2f}s"'))
    for i, (n, s) in enumerate(LAYERS):
        y = y0 - i * gap
        dl = .35 + i * .16
        b.append(f'<g class="drop" style="animation-delay:{dl:.2f}s"><g transform="matrix({.866 * k:.3f} {.5 * k:.3f} {-.866 * k:.3f} {.5 * k:.3f} {cx} {y - 95 * k:.1f})">'
                 f'<rect width="190" height="190" x="7" y="7" rx="14" fill="{t["ink"]}" opacity=".07"/>'
                 f'<rect width="190" height="190" rx="14" fill="{t["bg"]}" stroke="{t["faint"]}" stroke-width="2.5"/>'
                 f'<rect class="glow" style="animation-delay:{2.2 + i * .28:.2f}s" width="190" height="190" rx="14" fill="none" stroke="{t["ink"]}" stroke-width="3.5"/>{plate_art(i, t)}</g></g>')
        ex = cx + 165 * k                                    # right corner of the plate
        lx = ex + 16
        b.append(f'<g class="lab" style="animation-delay:{dl + .35:.2f}s"><path d="M{ex + 3:.0f} {y:.0f}H{lx + 14:.0f}" stroke="{t["soft"]}" stroke-width="2"/>'
                 + text(lx + 24, y - 1, n, 25, t["ink"], 500) + text(lx + 24, y + 24, s, 18.5, t["soft"]) + "</g>")
    css = (".w{animation:w .7s cubic-bezier(.2,.8,.2,1) both}@keyframes w{from{opacity:0;transform:translateY(22px)}}"
           ".drop{animation:d .75s cubic-bezier(.2,1.1,.3,1) both}@keyframes d{from{opacity:0;transform:translateY(-90px)}}"
           ".lab{animation:l .5s ease-out both}@keyframes l{from{opacity:0;transform:translateX(-14px)}}"
           ".glow{opacity:0;animation:o 5s ease-in-out infinite}@keyframes o{0%,22%,100%{opacity:0}9%{opacity:.85}}"
           ".run{animation:r 3s linear infinite}@keyframes r{to{stroke-dashoffset:-376}}")
    return svg(W, H, "".join(b), css, "AI knows everything except your business. A stack of five layers: data, causal inference, MMM, agentic AI, and a range on every answer.")


def loop(th, phone=False):
    """The agent proposes, a person opens the gate, code does the sums."""
    t = THEMES[th]
    steps = [("Agent proposes", "one exact change", "tv"), ("You approve", "nothing moves without it", "youtube"),
             ("Code computes", "the model never does sums", "search"), ("Answer", "with its range", "creators")]
    b = []
    if phone:
        W, H = 640, 470
        P = [(46, 60 + i * 116) for i in range(4)]
    else:
        W, H = 1280, 210
        P = [(170 + i * 313, 62) for i in range(4)]
    path = f"M{P[0][0]} {P[0][1]}L{P[-1][0]} {P[-1][1]}"
    b.append(f'<path d="{path}" stroke="{t["faint"]}" stroke-width="4"/>')
    for i, ((x, y), (n, s, c)) in enumerate(zip(P, steps)):
        if i == 1:
            g = (f'M{x - 26} {y}H{x + 26}' if phone else f'M{x} {y - 26}V{y + 26}')
            b.append(f'<circle cx="{x}" cy="{y}" r="36" fill="{t["bg"]}" stroke="{t[c]}" stroke-width="4"/><path class="gate" d="{g}" stroke="{t[c]}" stroke-width="8" stroke-linecap="round" style="transform-origin:{x}px {y}px"/>')
        else:
            b.append(f'<circle cx="{x}" cy="{y}" r="24" fill="{t["bg"]}" stroke="{t[c]}" stroke-width="4"/><circle class="s{i}" cx="{x}" cy="{y}" r="24" fill="{t[c]}"/>')
        b += ([text(x + 62, y + 2, n, 30, t["ink"], 500), text(x + 62, y + 32, s, 23, t["soft"])] if phone else
              [text(x, y + 82, n, 30, t["ink"], 500, "middle"), text(x, y + 114, s, 23, t["soft"], 400, "middle")])
    dx, dy = (0, 116) if phone else (313, 0)
    gap = .8 if not phone else .55
    st = lambda f: f"transform:translate({dx * f:.0f}px,{dy * f:.0f}px)"
    b.append(f'<circle class="tok" cx="{P[0][0]}" cy="{P[0][1]}" r="11" fill="{t["ink"]}" stroke="{t["bg"]}" stroke-width="4"/>')
    css = (f".tok{{animation:t 7s cubic-bezier(.5,0,.3,1) infinite;opacity:0}}@keyframes t{{0%{{opacity:0}}5%{{opacity:1;{st(0)}}}20%{{{st(gap)}}}44%{{{st(gap)}}}58%{{{st(2)}}}66%{{{st(2)}}}82%{{opacity:1;{st(3)}}}90%,100%{{opacity:0;{st(3)}}}}}"
           ".gate{animation:g 7s ease-in-out infinite}@keyframes g{0%,34%{transform:rotate(0)}42%,62%{transform:rotate(90deg)}72%,100%{transform:rotate(0)}}"
           ".s0{animation:a 7s infinite}@keyframes a{0%,8%{opacity:1}20%,92%{opacity:.18}100%{opacity:1}}"
           ".s2{animation:c 7s infinite}@keyframes c{0%,54%{opacity:.18}60%,68%{opacity:1}80%,100%{opacity:.18}}"
           ".s3{animation:e 7s infinite}@keyframes e{0%,78%{opacity:.18}84%,92%{opacity:1}100%{opacity:.18}}")
    return svg(W, H, "".join(b), css, "Agent proposes, you approve, code computes, the answer comes with its range.")


def decay(th, phone=False):
    """tdw-rag README example: cosine similarity, then the same scores after decay."""
    t = THEMES[th]
    rows = [("$12", "Mar 2021", .84, .070), ("$18", "Aug 2023", .82, .116), ("$25", "May 2026", .79, .547)]
    W, H, x0, x1, fs = (640, 400, 190, 540, 25) if phone else (1280, 360, 260, 1130, 27)
    gap = 82
    b = [text(0, 34, "Most similar", 32, t["ink"], 500, "start", 'class="A"'), text(0, 34, "True now", 32, t["ink"], 500, "start", 'class="B"'),
         text(0, 68, "vector search ranks a five year old price first" if not phone else "vector search picks the 2021 price", 23, t["soft"], 400, "start", 'class="A"'),
         text(0, 68, "the same three pages, with decay on their age" if not phone else "same pages, with decay on their age", 23, t["soft"], 400, "start", 'class="B"')]
    css = (".A{opacity:0;animation:A 10s infinite}@keyframes A{0%,36%{opacity:1}42%,94%{opacity:0}100%{opacity:1}}"
           ".B{animation:B 10s infinite}@keyframes B{0%,36%{opacity:0}42%,94%{opacity:1}100%{opacity:0}}")
    for i, (p, when, s, f) in enumerate(rows):
        y0, slot = 112, 2 - i
        full = (x1 - x0) / .84
        win = t["tv"] if i == 2 else t["faint"]
        r = [text(0, y0 + 27, p, 34, t["ink"], 500), text(76 if phone else 84, y0 + 26, when, 19 if phone else 22, t["soft"]),
             f'<g class="b{i}" style="transform-origin:{x0}px 0px">' + rect(x0, y0, full * f, 40, win) + "</g>",
             f'<g class="v{i}">' + text(x0 + full * f + 14, y0 + 29, f"{f:.3f}", fs, t["ink"], 500, "start", 'class="B"') + "</g>",
             text(x0 + full * s + 14, y0 + 29, f"{s:.2f}", fs, t["ink"], 500, "start", 'class="A"')]
        b.append(f'<g class="r{i}">{"".join(r)}</g>')
        css += (f".r{i}{{transform:translateY({slot * gap}px);animation:r{i} 10s cubic-bezier(.6,0,.2,1) infinite}}@keyframes r{i}{{0%,46%,100%{{transform:translateY({i * gap}px)}}56%,94%{{transform:translateY({slot * gap}px)}}}}"
                f".b{i}{{animation:b{i} 10s cubic-bezier(.6,0,.2,1) infinite}}@keyframes b{i}{{0%,36%,100%{{transform:scaleX({s / f:.3f})}}46%,94%{{transform:scaleX(1)}}}}")
    return svg(W, H, "".join(b), css, "Similarity ranks the 2021 price of 12 dollars first at 0.84. After decay the current 25 dollar price wins with 0.547.")


def lift(th, phone=False):
    t = THEMES[th]
    rows = [("The truth, planted by me", 14.0, "creators"), ("With a counterfactual", 10.6, "tv"), ("Before vs after", 104.4, "youtube")]
    W, H, x1 = (640, 290, 500) if phone else (1280, 270, 1120)
    b, css = [], ".g{animation:g 1.1s cubic-bezier(.2,.8,.2,1) both;transform-origin:0 0}@keyframes g{from{transform:scaleX(0)}}"
    for i, (n, v, c) in enumerate(rows):
        if phone:
            y, x0 = 34 + i * 94, 2
            b.append(text(0, y - 8, n, 25, t["soft"]))
        else:
            y, x0 = 20 + i * 82, 330
            b.append(text(0, y + 31, n, 27, t["soft"]))
        w = (x1 - x0) * v / 104.4
        b += [f'<g class="g" style="animation-delay:{i * .25}s;transform-origin:{x0}px 0px">{rect(x0, y, w, 42, t[c], 4)}</g>', text(x0 + w + 14, y + 32, f"+{v:g}%", 30, t["ink"], 500)]
    return svg(W, H, "".join(b), css, "True lift 14 percent, counterfactual estimate 10.6 percent, before versus after 104.4 percent.")


def play(th, phone=False):
    """A sample round of mohitluthra.com/play that plays itself, then shows its score. The figures come from the real game."""
    t, g = THEMES[th], json.loads((HERE / "demo.json").read_text())
    ch, nm = ["tv", "youtube", "search", "creators"], ["TV", "YouTube", "Search", "Creators"]
    W, H, L, R, top, base = (640, 745, 4, 636, 200, 465) if phone else (1280, 640, 4, 1276, 150, 440)
    slot, D = (R - L) / 12, 14
    bw, tile = slot * (.64 if phone else .5), 38 if phone else 50
    y = lambda v: v / (max(g["best"]) * 1.1) * (base - top)
    b, css = [], ""
    big = 40 if phone else 50
    ask = ["You have ₹12 crore for ads.", "Where does it go?"]
    if phone:
        b += [text(2, 50 + i * 50, s, big, t["ink"], 500) for i, s in enumerate(ask)]
        sy, sx, anchor = 148, 2, "start"
    else:
        b += [text(2, 50, " ".join(ask), big, t["ink"], 500)]
        sy, sx, anchor = 106, 2, "start"
    at = lambda i: 4 + i * 4.6                                  # percent of the loop when week i lands
    # while playing: which week; at the end: the score
    b.append(text(sx, sy, "₹1 crore a week. Twelve taps.", 28, t["soft"], 400, anchor, 'class="ask"'))
    b.append(text(sx, sy, f"{g['pct']}% of the best possible plan. Can you beat it?", 26 if phone else 28, t["ink"], 500, anchor, 'class="won"'))
    b.append(f'<path d="M{L} {base + .5}H{R}" stroke="{t["faint"]}" stroke-width="1.5"/>')
    for i, (k, w) in enumerate(zip(g["plan"], g["weeks"])):
        cx, yy, seg = L + slot * (i + .5), base, []
        for c, v in zip(ch, w):
            h = y(v)
            if h > 3:
                seg.append(rect(cx - bw / 2, yy - h + 2, bw, h - 2, t[c], min(4, (h - 2) / 2)))
            yy -= h
        b.append(rect(cx - tile / 2 + 1, base + 15, tile - 2, tile - 2, "none", 9, f'stroke="{t["faint"]}" stroke-width="2"'))
        b.append(f'<g class="b{i}" style="transform-origin:0 {base}px">{"".join(seg)}</g>')
        b.append(f'<g class="k{i}">' + rect(cx - tile / 2, base + 14, tile, tile, t[ch[k]], 9)
                 + text(cx, base + 14 + tile * .68, nm[k][0], tile * .5, t["on"], 600, "middle") + "</g>")
        a = at(i)
        css += (f".b{i}{{animation:b{i} {D}s cubic-bezier(.2,.9,.25,1) infinite}}@keyframes b{i}{{0%,{a:.1f}%{{transform:scaleY(0)}}{a + 5:.1f}%,97%{{transform:none;opacity:1}}100%{{transform:none;opacity:0}}}}"
                f".k{i}{{animation:k{i} {D}s infinite}}@keyframes k{i}{{0%,{a:.1f}%{{opacity:0}}{a + 1:.1f}%,97%{{opacity:1}}100%{{opacity:0}}}}")
    pts = "L".join(f"{L + slot * (i + .5):.1f} {base - y(v):.1f}" for i, v in enumerate(g["best"]))
    b.append(f'<path class="won" d="M{pts}" fill="none" stroke="{t["ink"]}" stroke-width="3.5" stroke-linecap="round" stroke-dasharray="1 8"/>')
    css += (f".won{{animation:won {D}s infinite}}@keyframes won{{0%,63%{{opacity:0}}67%,97%{{opacity:1}}100%{{opacity:0}}}}"
            f".ask{{opacity:0;animation:ask {D}s infinite}}@keyframes ask{{0%,61%{{opacity:1}}64%,98%{{opacity:0}}100%{{opacity:1}}}}")
    # the button
    bwid, bh, by = (W - 8, 104, base + 92) if phone else (420, 92, base + 98)
    bx = 4 if phone else (W - bwid) / 2
    mid = bx + bwid / 2
    label = "Play now"
    lw = width(label, 40, 600)
    b.append(rect(bx, by, bwid, bh, t["ink"], 20))
    b.append(f'<path d="M{mid - lw / 2 - 32:.1f} {by + bh / 2 - 17}v34l28 -17z" fill="{t["bg"]}"/>')
    b.append(text(mid + 20, by + bh / 2 + 14, label, 40, t["bg"], 600, "middle"))
    if phone:
        b.append(text(W / 2, by + bh + 46, "30 seconds. No login.", 27, t["soft"], 400, "middle"))
    else:
        b.append(text(bx + bwid + 28, by + bh / 2 + 9, "30 seconds. No login.", 26, t["soft"]))
    return svg(W, H, "".join(b), css, "A marketing budget game that plays itself. Click to play: 30 seconds, no login.")


for name, fn in dict(hero=hero, play=play, loop=loop, decay=decay, lift=lift).items():
    for th in THEMES:
        (HERE / f"{name}-{th}.svg").write_text(fn(th), encoding="utf-8")
        (HERE / f"{name}-phone-{th}.svg").write_text(fn(th, True), encoding="utf-8")
