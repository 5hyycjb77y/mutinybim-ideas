"""Rank a collector snapshot and render a read-only contributor preview."""
import argparse
import json
import os
import re
from pathlib import Path

from preview import LIMIT, checked


SHELVES = (("hands", "Needs hands"), ("decision", "Needs a decision"))
FALSE_PASS = re.compile(r"\b(?:false[- ]pass(?:es)?|passes? (?:even )?when it should fail)\b", re.I)
NUMBERED = re.compile(r"^\s*\d+[.)]\s+\S", re.M)


def signals(card):
    # Evidence affects order, never instructions, links or shelf membership.
    text = "\n".join([card["title"]] + [
        part.get("title", "") + "\n" + part["excerpt"] for part in card["context"]
    ])
    contrast = all(re.search(rf"\b{word}\b", text, re.I) for word in ("expected", "actual"))
    return bool(FALSE_PASS.search(text)), contrast, len(NUMBERED.findall(text)) >= 2


def explain(card):
    false_pass, contrast, steps = signals(card)
    if card["shelf"] == "decision":
        reason = "A linked PR merged, but the issue is still open."
        action = "Compare the first linked issue with the PR tests. Which part of the report still needs a check?"
    elif false_pass:
        reason = "The report mentions a possible false pass."
        action = "Find one input that should fail. Compare the expected warning with what the check actually reports."
    elif contrast:
        reason = "The report mentions both expected and actual results."
        action = "Find the first step where the results diverge and sketch a test that would catch the difference."
    elif steps:
        reason = "The report includes a numbered sequence to investigate."
        action = "Read through the sequence. Which step could you remove while keeping the same symptom?"
    else:
        reason = "A recent issue mentions a reproduction."
        action = "Start with the smallest example in the issue. What would you expect to see, and what happened instead?"
    return {"id": card["id"], "reason": reason, "next": action}


def propose(feed):
    if len(feed["cards"]) > LIMIT:
        raise ValueError("Snapshot exceeds the collector limit")
    rows = []
    for shelf, _ in SHELVES:
        candidates = [c for c in feed["cards"] if c["shelf"] == shelf]
        ranked = sorted(candidates, key=lambda c: (signals(c), c["time"], c["id"]), reverse=True)
        rows.extend(explain(c) for c in ranked[:3])
    return {"cards": rows}


def summary(feed):
    if not __debug__:
        raise RuntimeError("The shared validator requires Python assertions")
    rows = checked(feed, propose(feed))
    lines = [
        "## Mutiny ideas · advisory preview",
        "",
        "Pick one small check that sounds fun. A reproduction or a clear question helps, too.",
        "",
        "This is a seven-day sample. Check for active work before claiming. A merge alone doesn’t prove a fix shipped.",
    ]
    for shelf, heading in SHELVES:
        lines.extend(["", f"### {heading}", ""])
        cards = [row for row in rows if row["shelf"] == shelf]
        if not cards:
            lines.append("No matches in this sample.")
        for row in cards:
            # Keep untrusted titles in a single code span, including Markdown links.
            title = " ".join(row["title"].split()).replace("`", "′")
            links = []
            for url in row["urls"]:
                kind, number = url.split("/")[-2:]
                label = "PR" if kind == "pull" else "Issue"
                links.append(f"[{label} #{number}]({url})")
            lines.extend([f"**{' · '.join(links)}** · `{title}`", "",
                          row["reason"], "", f"**Try this**  {row['next']}", ""])
    return "\n".join(lines).rstrip() + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    root = parser.parse_args().root
    report = summary(json.loads((root / "evidence.json").read_text(encoding="utf-8")))
    if path := os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(path, "a", encoding="utf-8") as output:
            output.write(report)
    else:
        print(report, end="")


if __name__ == "__main__":
    main()
