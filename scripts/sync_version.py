# Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE.
# SPDX-License-Identifier: MPL-2.0
"""Stamp the version from RELEASE-INFO.txt into every file that carries it.

Usage: python scripts/sync_version.py [NEW_VERSION]
With NEW_VERSION the RELEASE-INFO.txt Version and Tag lines are rewritten first.
CHANGELOG.md and CITATION.cff date-released stay manual; check_release.py verifies the result.
"""
import pathlib
import re
import sys

SEMVER = r"\d+\.\d+\.\d+"
RI = pathlib.Path("RELEASE-INFO.txt")

# file -> [(pattern with one capture group for the prefix and one for the suffix, expected hits)]
TARGETS = {
    "RELEASE-INFO.txt": [(rf"(^Tag:\s*v){SEMVER}()", 1)],
    ".claude-plugin/plugin.json": [(rf'("version"\s*:\s*"){SEMVER}(")', 1)],
    ".cursor-plugin/plugin.json": [(rf'("version"\s*:\s*"){SEMVER}(")', 1)],
    "gemini-extension.json": [(rf'("version"\s*:\s*"){SEMVER}(")', 1)],
    "CITATION.cff": [(rf"(^version:\s*){SEMVER}()", 1)],
    "README.md": [
        (rf"(badge/version-){SEMVER}(-)", 1),
        (rf"(jgs-persistent-mode v){SEMVER}()", 1),
        (rf"(^v){SEMVER}(\. See \[CHANGELOG)", 1),
    ],
    "docs/index.html": [
        (rf'("softwareVersion":"){SEMVER}(")', 1),
        (rf"(REV <b>){SEMVER}(</b>)", 1),
        (rf"(Install jgs-persistent-mode \(){SEMVER}(\))", 1),
        (rf'(<span class="tl">Rev</span><b>){SEMVER}(</b>)', 1),
    ],
}


def main():
    text = RI.read_text(encoding="utf-8", newline="")
    if len(sys.argv) > 1:
        new = sys.argv[1].lstrip("v")
        if not re.fullmatch(SEMVER, new):
            sys.exit(f"not a semver: {new}")
        text = re.sub(rf"(^Version:\s*){SEMVER}", rf"\g<1>{new}", text, count=1, flags=re.M)
    m = re.search(rf"^Version:\s*({SEMVER})", text, re.M)
    if not m:
        sys.exit("RELEASE-INFO.txt has no Version: line")
    ver = m.group(1)
    staged: list[tuple[pathlib.Path, str]] = []
    problems = []
    for name, rules in TARGETS.items():
        p = pathlib.Path(name)
        s = text if name == "RELEASE-INFO.txt" else p.read_text(encoding="utf-8", newline="")
        for pat, want in rules:
            s, n = re.subn(pat, rf"\g<1>{ver}\g<2>", s, flags=re.M)
            if n != want:
                problems.append(f"{name}: pattern {pat!r} matched {n}, expected {want}")
        staged.append((p, s))
    if problems:
        sys.exit("sync_version FAILED:\n" + "\n".join(problems))
    for p, s in staged:
        p.write_text(s, encoding="utf-8", newline="")
    print(f"synced {ver} into {len(TARGETS)} files; add the CHANGELOG.md section, then run check_release.py")


if __name__ == "__main__":
    main()
