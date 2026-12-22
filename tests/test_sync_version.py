# Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE.
# SPDX-License-Identifier: MPL-2.0
"""Unit tests for scripts/sync_version.py."""
from __future__ import annotations

import os
import pathlib
import re
import sys
import tempfile
import unittest
from unittest import mock

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import sync_version  # noqa: E402


def _seed_targets(root: pathlib.Path, version: str = "1.2.3") -> dict[str, str]:
    files = {
        "RELEASE-INFO.txt": f"Product: jgs-persistent-mode\nVersion: {version}\nTag: v{version}\n",
        ".claude-plugin/plugin.json": f'{{\n  "version": "{version}"\n}}\n',
        ".cursor-plugin/plugin.json": f'{{\n  "version": "{version}"\n}}\n',
        "gemini-extension.json": f'{{\n  "version": "{version}"\n}}\n',
        "CITATION.cff": f"version: {version}\n",
        "README.md": (
            f"![v](https://img.shields.io/badge/version-{version}-blue)\n"
            f"jgs-persistent-mode v{version}\n"
            f"v{version}. See [CHANGELOG.md]\n"
        ),
        "docs/index.html": (
            f'{{"softwareVersion": "{version}"}}\n'
            f"REV <b>{version}</b>\n"
            f'<span class="tl">Rev</span><b>{version}</b>\n'
        ),
    }
    for rel, content in files.items():
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8", newline="\n")
    return files


class SyncVersionTests(unittest.TestCase):
    def _run_in_tmp(self, root: pathlib.Path, argv: list[str]) -> None:
        cwd = os.getcwd()
        os.chdir(root)
        try:
            with mock.patch.object(sys, "argv", ["sync_version.py", *argv]):
                sync_version.main()
        finally:
            os.chdir(cwd)

    def test_sync_updates_all_targets(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            _seed_targets(root, "1.2.3")
            self._run_in_tmp(root, ["2.0.0"])
            for rel in sync_version.TARGETS:
                content = (root / rel).read_text(encoding="utf-8")
                self.assertIn("2.0.0", content, rel)
                self.assertNotIn("1.2.3", content, rel)
            self.assertIn("Version: 2.0.0", (root / "RELEASE-INFO.txt").read_text(encoding="utf-8"))

    def test_sync_aborts_without_partial_writes_on_pattern_mismatch(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            originals = _seed_targets(root, "1.2.3")
            # Break the last target (docs/index.html) while earlier targets match cleanly.
            broken_html = originals["docs/index.html"].replace("REV <b>1.2.3</b>", "REV BROKEN")
            (root / "docs/index.html").write_text(broken_html, encoding="utf-8", newline="\n")
            originals["docs/index.html"] = broken_html

            with self.assertRaises(SystemExit) as ctx:
                self._run_in_tmp(root, ["2.0.0"])
            self.assertIn("sync_version FAILED", str(ctx.exception))

            # Every file, including RELEASE-INFO.txt and earlier targets, stays untouched.
            for rel, expected in originals.items():
                actual = (root / rel).read_text(encoding="utf-8")
                self.assertEqual(actual, expected, f"{rel} was modified despite mismatch")

    def test_patterns_match_the_real_repo_files(self) -> None:
        for rel, patterns in sync_version.TARGETS.items():
            text = (REPO_ROOT / rel).read_text(encoding="utf-8")
            for pattern, expected in patterns:
                self.assertEqual(len(re.findall(pattern, text, re.M)), expected, f"{rel}: {pattern}")

    def test_sync_rejects_invalid_semver(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            _seed_targets(root, "1.2.3")
            with self.assertRaises(SystemExit) as ctx:
                self._run_in_tmp(root, ["not-a-version"])
            self.assertIn("not a semver", str(ctx.exception))


if __name__ == "__main__":
    unittest.main()
