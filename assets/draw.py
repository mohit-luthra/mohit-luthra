"""Tiny SVG kit. Text becomes outlines, so it looks the same on every machine. Standard library only."""
from __future__ import annotations

import json
from pathlib import Path

GLYPHS = json.loads((Path(__file__).parent / "glyphs.json").read_text(encoding="utf-8"))

THEMES = {
    "light": dict(ink="#1f2328", soft="#59636e", faint="#d1d9e0", wash="#f6f8fa", bg="#ffffff", on="#ffffff",
                  tv="#1A73E8", youtube="#EA4335", search="#E3A000", creators="#1E8E3E"),
    "dark": dict(ink="#f0f6fc", soft="#9198a1", faint="#3d444d", wash="#151b23", bg="#0d1117", on="#0d1117",
                 tv="#4C8DF6", youtube="#F26D6D", search="#B58900", creators="#1FA38A"),
}
STILL = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"


def width(s: str, size: float, w: int = 400) -> float:
    return sum(GLYPHS[str(w)][c][0] for c in s) * size / 1000


def text(x: float, y: float, s: str, size: float, fill: str, w: int = 400, anchor: str = "start", extra: str = "") -> str:
    total = width(s, size, w)
    x -= {"start": 0, "middle": total / 2, "end": total}[anchor]
    k, out, pen = size / 1000, [], 0
    for c in s:
        adv, d = GLYPHS[str(w)][c]
        if d:
            out.append(f'<path transform="translate({pen})" d="{d}"/>')
        pen += adv
    return f'<g {extra}><g fill="{fill}" transform="translate({x:.1f} {y:.1f}) scale({k:.4f})">{"".join(out)}</g></g>'


def rect(x, y, w, h, fill="none", r=0, extra="") -> str:
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="{fill}" {extra}/>'


def svg(w: int, h: int, body: str, css: str = "", title: str = "") -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img">'
            f"<title>{title}</title><style>{css}{STILL}</style>{body}</svg>")
