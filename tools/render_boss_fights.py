"""Render both bounded Markdown contributor boards; generated index stays untouched."""
import argparse
from html import escape
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
CHANNELS = {
    "Mechanical": "mechanical", "Electrical": "electrical", "Plumbing": "plumbing",
    "Fire protection": "fire-protection", "Structural": "structural", "Civil": "civil",
    "Architecture": "architecture", "Construction and trades": "construction-and-trades",
    "Real estate and owners": "real-estate-and-owners", "Software and agents": "software-and-agents",
}
HEADER = re.compile(r"## IDEA-(\d+) · ([^—]+) — (.+)$")
BOARDS = [
    ("BOSS-FIGHTS.md", "boss-fights.html", "Tokenmaxxing? · MutinyBIM boss fights", "starter-board.html", "First-PR starters"),
    ("STARTER-BOARD.md", "starter-board.html", "First-PR starters · MutinyBIM", "boss-fights.html", "Tokenmaxxing? Boss fights"),
]

def inline(text):
    text = escape(text)
    text = re.sub(r"\[([^\]\n]+)\]\((https://[^)\s]+)\)", r'<a href="\2">\1</a>', text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    return re.sub(r"`([^`]+)`", r"<code>\1</code>", text)

def rows():
    text = (ROOT / "index.html").read_text()
    match = re.search(r'<script[^>]+id="data"[^>]*>(.*?)</script>', text, re.S)
    if not match:
        raise ValueError("Missing generated register data")
    return {str(i["n"]): i for i in json.loads(match[1])["ideas"]}

def render(source, board=BOARDS[0]):
    parts = []
    cases = []
    disciplines = []
    register = rows()
    for line in source.splitlines():
        if not line:
            continue
        if line.startswith("## "):
            m = HEADER.fullmatch(line)
            if not m:
                raise ValueError(f"Missing IDEA number or discipline: {line}")
            number, discipline, name = m.groups()
            if discipline not in CHANNELS or number not in register or CHANNELS[discipline] not in register[number]["channels"]:
                raise ValueError(f"IDEA-{number} does not belong to {discipline}")
            cases.append(number)
            disciplines.append(discipline)
            parts.append(f'<h2 id="idea-{number}">{inline(line[3:])}</h2>')
        elif line.startswith("# "):
            parts.append("<h1>" + inline(line[2:]) + "</h1>")
        else:
            parts.append("<p>" + inline(line) + "</p>")
    if len(cases) != 10 or len(set(cases)) != 10 or set(disciplines) != set(CHANNELS):
        raise ValueError("Expected ten distinct ideas, one per discipline")
    jump = " · ".join(f'<a href="#idea-{n}">{escape(d)}</a>' for n, d in zip(cases, disciplines))
    first = next(i for i, part in enumerate(parts) if part.startswith("<h2"))
    parts.insert(first, f'<nav aria-label="Jump to discipline">{jump}</nav>')
    _, _, title, other, label = board
    return f"""<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<style>
:root{{color-scheme:light dark}}*{{box-sizing:border-box}}body{{margin:0;font:1rem/1.55 system-ui,sans-serif}}
main{{max-width:48rem;margin:auto;padding:1.25rem}}h1,h2{{line-height:1.15}}h2{{margin-top:2.5rem;padding-top:.65rem;border-top:1px solid}}
nav{{line-height:2;overflow-wrap:anywhere}}a:focus-visible{{outline:2px solid;outline-offset:3px}}code{{overflow-wrap:anywhere}}
</style></head>
<body><main><p><a href="./">Back to the Ideas Register</a> · <a href="{other}">{escape(label)}</a></p>
""" + "\n".join(parts) + "\n</main></body></html>\n"

def main():
    args = argparse.ArgumentParser()
    args.add_argument("--check", action="store_true")
    options = args.parse_args()
    selected = set()
    for board in BOARDS:
        source = (ROOT / board[0]).read_text()
        ids = {m[1] for m in map(HEADER.fullmatch, source.splitlines()) if m}
        if ids & selected:
            raise ValueError("A starter and boss fight share an IDEA")
        selected.update(ids)
        target = ROOT / board[1]
        expected = render(source, board)
        if options.check:
            if target.read_text() != expected:
                raise SystemExit(f"{target.name} is stale; run tools/render_boss_fights.py")
        else:
            target.write_text(expected)

if __name__ == "__main__":
    main()
