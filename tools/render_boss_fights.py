"""Render the deliberately small Markdown subset used by BOSS-FIGHTS.md."""
import argparse
from html import escape
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]

def inline(text):
    text = escape(text)
    text = re.sub(r"\[([^\]\n]+)\]\((https://[^)\s]+)\)", r'<a href="\2">\1</a>', text)
    return re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)

def render(source):
    parts = []
    cases = []
    for line in source.splitlines():
        if not line:
            continue
        if line.startswith("## "):
            number = re.match(r"## IDEA-(\d+) · ", line)
            if not number:
                raise ValueError(f"Missing IDEA number: {line}")
            cases.append(number[1])
            parts.append(f'<h2 id="idea-{number[1]}">{inline(line[3:])}</h2>')
        elif line.startswith("# "):
            parts.append("<h1>" + inline(line[2:]) + "</h1>")
        else:
            parts.append("<p>" + inline(line) + "</p>")
    if len(cases) != 10 or len(set(cases)) != 10:
        raise ValueError("Expected ten distinct boss fights")
    jump = " · ".join(f'<a href="#idea-{n}">IDEA-{n}</a>' for n in cases)
    parts.insert(5, f'<nav aria-label="Jump to a boss fight">{jump}</nav>')
    return """<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Tokenmaxxing? · MutinyBIM boss fights</title>
<style>
:root{color-scheme:light dark}*{box-sizing:border-box}body{margin:0;font:1rem/1.55 system-ui,sans-serif}
main{max-width:48rem;margin:auto;padding:1.25rem}h1,h2{line-height:1.15}h2{margin-top:2.5rem;padding-top:.65rem;border-top:1px solid}
nav{line-height:2;overflow-wrap:anywhere}a:focus-visible{outline:2px solid;outline-offset:3px}
</style></head>
<body><main><p><a href="./">Back to the Ideas Register</a></p>
""" + "\n".join(parts) + "\n</main></body></html>\n"

def main():
    args = argparse.ArgumentParser()
    args.add_argument("--check", action="store_true")
    options = args.parse_args()
    target = ROOT / "boss-fights.html"
    expected = render((ROOT / "BOSS-FIGHTS.md").read_text())
    if options.check:
        if target.read_text() != expected:
            raise SystemExit("boss-fights.html is stale; run tools/render_boss_fights.py")
    else:
        target.write_text(expected)

if __name__ == "__main__":
    main()
