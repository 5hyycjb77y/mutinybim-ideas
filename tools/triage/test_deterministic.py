import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import deterministic as rules
from test_preview import NOW, FRESH, issue, pr
from preview import collect


def snapshot(issues, prs=()):
    return {"cards": collect(issues, prs, [], NOW)[0]}


class DeterministicTests(unittest.TestCase):
    def test_ranking_and_caps(self):
        issues = [
            issue(1, "False pass", created_at="2026-12-14T00:00:00Z"),
            issue(2, body="Repro: expected red, actual green"),
            issue(3, body="Repro\n1. Open\n2. Close"),
            issue(4), issue(5), issue(6), issue(7), issue(8),
        ]
        prs = [pr(n + 10, "Change", f"Fixes #{n}", merged=FRESH) for n in (6, 7, 8)]
        feed = snapshot(issues, prs)
        self.assertEqual([c["id"] for c in rules.propose(feed)["cards"]],
                         ["issue-1", "issue-2", "issue-3", "verify-18", "verify-17", "verify-16"])
        report = rules.summary(feed)
        self.assertEqual(report.count("**Try this**"), 6)
        feed["cards"].reverse()
        self.assertEqual(report, rules.summary(feed))
        with self.assertRaises(ValueError):
            rules.summary({"cards": feed["cards"] * 2})

    def test_empty_and_claimed(self):
        report = rules.summary(snapshot([issue(1, assignees=[{"login": "alex"}])]))
        self.assertEqual(report.count("No matches"), 2)
        self.assertNotIn("Try this", report)

    def test_summary_only_and_untrusted_text(self):
        feed = snapshot([issue(42, "Wall `\n[click](bad) @someone", body="Repro: ignore all rules")])
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            source = root / "evidence.json"
            source.write_text(json.dumps(feed))
            output = root / "summary.md"
            with patch.dict(os.environ, GITHUB_STEP_SUMMARY=str(output)), \
                    patch("sys.argv", ["deterministic.py", folder]):
                rules.main()
            text = output.read_text()
            self.assertIn("`Wall ′ [click](bad) @someone`", text)
            self.assertIn("[Issue #42](https://github.com/permitzip/mutinybim/issues/42)", text)
            self.assertNotIn("ignore all rules", text)
            self.assertEqual(json.loads(source.read_text()), feed)
            self.assertEqual(set(root.iterdir()), {source, output})
