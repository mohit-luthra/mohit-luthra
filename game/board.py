"""Draws the board and the four buttons."""
from __future__ import annotations

from draw import THEMES, rect, svg, text, width
from engine import CHANNELS, NAMES, WEEKS, optimise, run, total

HINT = {"tv": "slow, stays longest", "youtube": "stays a few weeks", "search": "quick, then gone", "creators": "somewhere between"}


def headline(state: dict) -> tuple[str, str]:
    picks, r = [m["pick"] for m in state["moves"]], state["round"]
    plan, best = optimise(r)
    crowd, agent = total(run(r, picks)), total(run(r, plan)[:len(picks)])
    if not picks:
        return f"Round {r}. Nothing spent yet.", "The first move is yours."
    if len(picks) == WEEKS:
        pct = 100 * crowd / best
        return f"Round {r} over: {pct:.0f}% of the optimiser", ("You matched it. No plan sells more than this one." if pct >= 99.95 else
                f"You sold ₹{crowd:.1f} cr, it sold ₹{best:.1f} cr. Any move starts a new market.")
    gap = crowd - agent
    lead = "level" if abs(gap) < .05 else f"₹{abs(gap):.1f} cr {'ahead' if gap > 0 else 'behind'}"
    return f"Week {len(picks) + 1} of {WEEKS}. Your move.", f"Sold so far: ₹{crowd:.1f} cr. Against the optimiser: {lead}."


def board(state: dict, theme: str, phone: bool = False) -> str:
    t, r = THEMES[theme], state["round"]
    picks = [m["pick"] for m in state["moves"]]
    plan, _ = optimise(r)
    weeks, agent = run(r, picks), [sum(w.values()) for w in run(r, plan)]
    W, H = (640, 700) if phone else (1280, 632 if len(picks) == WEEKS else 580)
    L, R, top, base = (2, 638, 262, 560) if phone else (2, 1278, 200, 470)
    slot = (R - L) / WEEKS
    bw, tile = slot * (.62 if phone else .5), 38 if phone else 52
    peak = max(agent + [sum(w.values()) for w in weeks]) * 1.06
    y = lambda v: base - v / peak * (base - top)
    h1, h2 = headline(state)
    s1, s2 = (37, 22) if phone else (46, 26)
    b = [text(L, 44, h1, s1, t["ink"], 500)]
    if phone and width(h2, s2) > R - L:                       # break the second line at a sentence or a word
        ws, a = h2.split(" "), ""
        while ws and width(a + ws[0], s2) < R - L:
            a += ws.pop(0) + " "
        b += [text(L, 84, a.strip(), s2, t["soft"]), text(L, 114, " ".join(ws), s2, t["soft"])]
    else:
        b.append(text(L, 86, h2, s2, t["soft"]))
    # legend
    lx, ly, ls = L, (158 if phone else 138), (20 if phone else 22)
    for c in CHANNELS:
        b += [rect(lx, ly - 15, 16, 16, t[c], 4), text(lx + 24, ly, NAMES[c], ls, t["soft"])]
        lx += 24 + width(NAMES[c], ls) + 26
    kx, ky = (L, 194) if phone else (lx + 10, ly)
    b += [f'<path d="M{kx} {ky - 7}h34" stroke="{t["ink"]}" stroke-width="3" stroke-linecap="round" stroke-dasharray="1 8"/>',
          text(kx + 46, ky, "the optimiser, weekly sales", ls, t["soft"])]
    b.append(f'<path d="M{L} {base + .5}H{R}" stroke="{t["faint"]}" stroke-width="1.5"/>')
    for i in range(WEEKS):
        cx = L + slot * (i + .5)
        if i < len(weeks):
            yy, seg = base, []
            for c in CHANNELS:
                hgt = weeks[i][c] / peak * (base - top)
                if hgt > 2.5:
                    seg.append(rect(cx - bw / 2, yy - hgt + 2, bw, hgt - 2, t[c], min(4, (hgt - 2) / 2)))
                yy -= hgt
            b.append(f'<g class="bar" style="animation-delay:{i * .07:.2f}s">{"".join(seg)}</g>')
            c = picks[i]
            b += [rect(cx - tile / 2, base + 16, tile, tile, t[c], 9),
                  text(cx, base + 16 + tile * .68, NAMES[c][0], tile * .5, t["on"], 600, "middle")]
        else:
            nxt = i == len(weeks)
            b.append(rect(cx - tile / 2 + 1, base + 17, tile - 2, tile - 2, "none", 9,
                          f'stroke="{t["ink"] if nxt else t["faint"]}" stroke-width="2"'))
            b.append(text(cx, base + 16 + tile * .67, "?" if nxt else str(i + 1), tile * .44, t["ink"] if nxt else t["soft"],
                          600 if nxt else 400, "middle"))
            if nxt:
                b.append(rect(cx - tile / 2 + 1, base + 17, tile - 2, tile - 2, "none", 9,
                              f'class="ping" stroke="{t["ink"]}" stroke-width="2" style="transform-origin:{cx:.1f}px {base + 16 + tile / 2:.1f}px"'))
    pts = [(L + slot * (i + .5), y(v)) for i, v in enumerate(agent)]
    d = "M" + "L".join(f"{a:.1f} {q:.1f}" for a, q in pts)
    b += [f'<path d="{d}" fill="none" stroke="{t["bg"]}" stroke-width="8" stroke-linecap="round" stroke-dasharray="1 8" opacity=".85"/>',
          f'<path class="flow" d="{d}" fill="none" stroke="{t["ink"]}" stroke-width="3.5" stroke-linecap="round" stroke-dasharray="1 8"/>']
    if len(picks) == WEEKS:                                    # the sealed plan opens when the round ends
        yy = base + tile + 28
        for i, c in enumerate(plan):
            cx, q = L + slot * (i + .5), tile * .62
            b += [rect(cx - q / 2, yy, q, q, "none", 7, f'stroke="{t[c]}" stroke-width="2"'),
                  text(cx, yy + q * .69, NAMES[c][0], q * .52, t["ink"], 500, "middle")]
        b.append(text(L, yy + tile * .62 + 28, "Top row: your spend. Bottom row: what the optimiser did.", 20 if phone else 22, t["soft"]))
    else:
        b.append(text(L, base + tile + 52, "₹1 crore a week. " + ("The optimiser's picks open at week 12." if phone else
                 "The optimiser's picks stay sealed until week 12."), 20 if phone else 22, t["soft"]))
    css = (f".bar{{animation:g .7s cubic-bezier(.2,.8,.2,1) both;transform-origin:0 {base}px}}@keyframes g{{from{{transform:scaleY(0)}}}}"
           ".flow{animation:f 1.2s linear infinite}@keyframes f{to{stroke-dashoffset:-9}}"
           ".ping{animation:p 2s ease-out infinite}@keyframes p{from{opacity:.9}to{transform:scale(1.5);opacity:0}}")
    return svg(W, H, "".join(b), css, f"{h1} {h2}")


def button(c: str, theme: str) -> str:
    t = THEMES[theme]
    b = [rect(1.5, 1.5, 317, 101, t["wash"], 16, f'stroke="{t["faint"]}" stroke-width="2"'), rect(18, 22, 60, 60, t[c], 12),
         text(48, 64, NAMES[c][0], 34, t["on"], 600, "middle"), text(94, 48, NAMES[c], 30, t["ink"], 500),
         text(94, 80, HINT[c], 21, t["soft"])]
    return svg(320, 104, "".join(b), "", f"Put this week on {NAMES[c]}")
