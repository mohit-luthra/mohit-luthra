"""Reads open "play: <channel>" issues, moves the game on, redraws the README.

python game/play.py          play every waiting move
python game/play.py --reply  answer and close the issues that were just played
python game/play.py --draw   redraw only
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "game"))
from board import board, button, headline  # noqa: E402
from engine import CHANNELS, NAMES, WEEKS, optimise, run, total  # noqa: E402

STATE, README, ART, REPLIES = ROOT / "game/state.json", ROOT / "README.md", ROOT / "assets/game", ROOT / "game/.replies.json"
REPO = os.environ.get("GITHUB_REPOSITORY", "mohit-luthra/mohit-luthra")
MOVE = re.compile(r"^\s*play:\s*(tv|youtube|search|creators)\s*$", re.I)
LOGIN = re.compile(r"^[A-Za-z0-9-]{1,39}(\[bot\])?$")


def gh(*args: str) -> str:
    return subprocess.run(["gh", *args], check=True, capture_output=True, text=True).stdout


def move(state: dict, pick: str, by: str) -> str:
    if len(state["moves"]) == WEEKS:
        state["round"], state["moves"] = state["round"] + 1, []
    state["moves"].append({"pick": pick, "by": by})
    if by not in state["players"]:
        state["players"].append(by)
    n, r = len(state["moves"]), state["round"]
    weeks = run(r, [m["pick"] for m in state["moves"]])
    now = weeks[-1]
    lines = [f"Week {n} is on **{NAMES[pick]}**. Sales this week: ₹{sum(now.values()):.2f} crore."]
    memory = [f"{NAMES[c]} ₹{now[c]:.2f} cr" for c in CHANNELS if c != pick and now[c] > .05]
    if memory:
        lines.append(f"Not all of that is new money at work. Still selling from earlier weeks: {', '.join(memory)}. That is adstock.")
    if n == WEEKS:
        best = optimise(r)[1]
        mine = total(weeks)
        state["history"].append({"round": r, "crowd": round(mine, 2), "best": round(best, 2),
                                 "players": len({m["by"] for m in state["moves"]})})
        lines.append(f"Round over: {100 * mine / best:.0f}% of the optimiser. Its plan is now open on the board.")
    lines.append(f"[See the board](https://github.com/{REPO.split('/')[0]}). GitHub can take a minute to show the new one.")
    return "\n\n".join(lines)


def pic(name: str, alt: str, phone: bool = True, attrs: str = 'width="100%"') -> str:
    name = f"https://raw.githubusercontent.com/{REPO}/main/{name}"   # full links also work on the profile page and in the app
    small = (f'<source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="{name}-phone-dark.svg">'
             f'<source media="(max-width: 600px)" srcset="{name}-phone-light.svg">') if phone else ""
    return (f'<picture>{small}<source media="(prefers-color-scheme: dark)" srcset="{name}-dark.svg">'
            f'<img src="{name}-light.svg" alt="{alt}" {attrs}></picture>')


def draw(state: dict) -> None:
    ART.mkdir(parents=True, exist_ok=True)
    for f in ART.glob("board-*.svg"):
        f.unlink()
    tag = f"board-r{state['round']}-w{len(state['moves'])}"     # a new name each week, so no stale cached picture
    for th in ("light", "dark"):
        (ART / f"{tag}-{th}.svg").write_text(board(state, th), encoding="utf-8")
        (ART / f"{tag}-phone-{th}.svg").write_text(board(state, th, True), encoding="utf-8")
        for c in CHANNELS:
            (ART / f"{c}-{th}.svg").write_text(button(c, th), encoding="utf-8")
    alt = " ".join(headline(state))
    out = [pic(f"assets/game/{tag}", alt), "", '<p align="center">']
    for c in CHANNELS:
        url = (f"https://github.com/{REPO}/issues/new?title=play%3A+{c}&amp;body="
               "Press+the+green+button+to+play.+Do+not+change+the+title.")
        out.append(f'<a href="{url}">{pic(f"assets/game/{c}", "Put this week on " + NAMES[c], False, "width=160")}</a>')
    out += ["</p>", ""]
    if state["moves"]:
        last = state["moves"][-4:]
        first = len(state["moves"]) - len(last) + 1
        out.append("Last moves: " + ", ".join(f"week {first + i} {NAMES[m['pick']]} by [{m['by']}](https://github.com/{m['by'].replace('[bot]', '')})"
                                               for i, m in enumerate(last)) + ".")
        out.append("")
    if state["history"]:
        out += ["| Round | Crowd | Optimiser | Score | Players |", "|---|---|---|---|---|"]
        out += [f"| {h['round']} | ₹{h['crowd']:.1f} cr | ₹{h['best']:.1f} cr | {100 * h['crowd'] / h['best']:.0f}% | {h['players']} |"
                for h in state["history"][-5:][::-1]]
        out.append("")
    s = README.read_text(encoding="utf-8")
    block = "<!--GAME-->\n" + "\n".join(out) + "<!--/GAME-->"
    s, n = re.subn(r"<!--GAME-->.*?<!--/GAME-->", lambda _: block, s, flags=re.S)
    assert n == 1, "the README lost its game markers"
    README.write_text(s, encoding="utf-8")


def main() -> None:
    state = json.loads(STATE.read_text(encoding="utf-8"))
    if "--reply" in sys.argv:
        for num, body in (json.loads(REPLIES.read_text(encoding="utf-8")) if REPLIES.exists() else {}).items():
            gh("issue", "comment", num, "-R", REPO, "--body", body)
            gh("issue", "close", num, "-R", REPO)
        return
    if "--draw" not in sys.argv:
        issues = json.loads(gh("api", f"repos/{REPO}/issues?state=open&per_page=100&sort=created&direction=asc"))
        replies = {}
        for i in issues:
            title, by, num = i["title"], i["user"]["login"], i["number"]
            if "pull_request" in i or not title.lower().lstrip().startswith("play:") or not LOGIN.match(by):
                continue
            hit = MOVE.match(title)
            if num in state["seen"]:
                replies[num] = "This move is already on the board."
            elif hit:
                replies[num] = move(state, hit[1].lower(), by)
                state["seen"] = (state["seen"] + [num])[-200:]
            else:
                replies[num] = "I could not read that move. The title must be `play: tv`, `play: youtube`, `play: search` or `play: creators`."
        REPLIES.write_text(json.dumps(replies, ensure_ascii=False), encoding="utf-8")
        STATE.write_text(json.dumps(state, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    draw(state)


if __name__ == "__main__":
    main()
