"""The maths behind the game: twelve weeks, one crore a week, four channels.

Each channel has a memory (adstock) and a ceiling (Hill saturation).
Yes, the true numbers are in this file. Peeking is allowed. It is called prior knowledge.
"""
from __future__ import annotations

import random

WEEKS = 12
CHANNELS = ("tv", "youtube", "search", "creators")
NAMES = {"tv": "TV", "youtube": "YouTube", "search": "Search", "creators": "Creators"}

# decay: share of last week's effect that survives | top: best weekly sales, in crore
# half: spend (after memory) that reaches half of the top | bend: how late the curve wakes up
BASE = {
    "tv":       dict(decay=0.70, top=2.2, half=1.20, bend=2.0),
    "youtube":  dict(decay=0.48, top=2.2, half=0.75, bend=1.5),
    "search":   dict(decay=0.12, top=2.2, half=0.50, bend=1.2),
    "creators": dict(decay=0.34, top=2.2, half=0.65, bend=1.5),
}


def market(round_no: int) -> dict[str, dict[str, float]]:
    """A new round is a new market: the same channels, with slightly different truths."""
    rng = random.Random(round_no * 7919)
    out = {}
    for c in CHANNELS:
        b = BASE[c]
        out[c] = dict(decay=min(0.85, b["decay"] * rng.uniform(0.9, 1.1)), top=b["top"] * rng.uniform(0.8, 1.2),
                      half=b["half"] * rng.uniform(0.85, 1.15), bend=b["bend"])
    return out


def step(mkt: dict, stock: dict[str, float], pick: str) -> tuple[dict[str, float], dict[str, float]]:
    """One week: old effect fades, new spend lands, every channel sells along its curve."""
    new = {c: stock[c] * mkt[c]["decay"] + (1.0 if c == pick else 0.0) for c in CHANNELS}
    sales = {}
    for c in CHANNELS:
        p, x = mkt[c], new[c] ** mkt[c]["bend"]
        sales[c] = p["top"] * x / (p["half"] ** p["bend"] + x)
    return new, sales


def run(round_no: int, picks: list[str]) -> list[dict[str, float]]:
    mkt, stock, weeks = market(round_no), dict.fromkeys(CHANNELS, 0.0), []
    for p in picks:
        stock, sales = step(mkt, stock, p)
        weeks.append(sales)
    return weeks


def total(weeks: list[dict[str, float]]) -> float:
    return sum(sum(w.values()) for w in weeks)


def optimise(round_no: int, width: int = 1500, weeks: int = WEEKS) -> tuple[list[str], float]:
    """Beam search over every plan worth keeping. It sees the true curves; the crowd does not."""
    mkt = market(round_no)
    beam = [(0.0, dict.fromkeys(CHANNELS, 0.0), [])]
    for w in range(weeks):
        nxt = []
        for score, stock, plan in beam:
            for c in CHANNELS:
                s, sales = step(mkt, stock, c)
                nxt.append((score + sum(sales.values()), s, plan + [c]))
        left = weeks - w - 1
        # rank by sales so far plus what the memory will still sell with no more spend
        def outlook(t):
            v = t[0]
            for c in CHANNELS:
                st, p = t[1][c], mkt[c]
                for _ in range(left):
                    st *= p["decay"]
                    x = st ** p["bend"]
                    v += p["top"] * x / (p["half"] ** p["bend"] + x)
            return v
        nxt.sort(key=outlook, reverse=True)
        beam = nxt[:width]
    best = max(beam, key=lambda t: t[0])
    return best[2], best[0]
