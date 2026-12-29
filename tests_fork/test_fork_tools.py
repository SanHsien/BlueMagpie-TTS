"""Contract tests for this fork's maintenance tooling and governance files."""

from __future__ import annotations

import json
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class ForkContractTest(unittest.TestCase):
    def test_upstream_baseline_has_required_watermarks(self) -> None:
        data = json.loads((ROOT / "tools" / "upstream_baseline.json").read_text(encoding="utf-8"))
        for key in (
            "repo",
            "branch",
            "reviewed_through",
            "reviewed_date",
            "reviewed_pr_through",
            "reviewed_issue_through",
            "decision_log",
        ):
            self.assertIn(key, data)
        self.assertRegex(str(data["reviewed_through"]), r"^[0-9a-fA-F]{40}$")
        self.assertTrue((ROOT / data["decision_log"]).is_file())

    def test_pyproject_and_freshness_config_are_valid(self) -> None:
        pyproject = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
        self.assertEqual(pyproject["project"]["name"], "bluemagpie-tts")
        cfg = json.loads((ROOT / "tools" / "dependency-freshness.json").read_text(encoding="utf-8"))
        self.assertIn("pyproject.toml", cfg.get("pypi", []))

    def test_governance_files_and_speaker_notice_present(self) -> None:
        required = [
            "AGENTS.md",
            "FORK.md",
            "NOTICE",
            "NOTICE.md",
            "ROADMAP.md",
            "CONTRIBUTING.md",
            "SECURITY.md",
            "REVIEW.md",
            "README.md",
            "README.en.md",
            "docs/DECISIONS.md",
            "docs/DEVELOPMENT.md",
            "docs/UPSTREAM.md",
            "docs/DIVERGENCE.md",
            ".cursor/rules/no-upstream-pr.mdc",
        ]
        for rel in required:
            self.assertTrue((ROOT / rel).is_file(), f"missing {rel}")
        rule = (ROOT / ".cursor" / "rules" / "no-upstream-pr.mdc").read_text(encoding="utf-8")
        self.assertIn("SanHsien/BlueMagpie-TTS", rule)
        notice = (ROOT / "NOTICE.md").read_text(encoding="utf-8")
        self.assertIn("僅限研究用途", notice)
        self.assertFalse((ROOT / "CLAUDE.md").exists())
        self.assertFalse((ROOT / "GEMINI.md").exists())


if __name__ == "__main__":
    unittest.main()
