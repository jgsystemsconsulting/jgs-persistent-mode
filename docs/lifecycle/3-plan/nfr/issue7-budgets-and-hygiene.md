<!-- Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE. -->
<!-- SPDX-License-Identifier: MPL-2.0 -->

# Issue 7 Non-Functional Requirements

## L-NFR-5: Orchestrator LF Size Worst-Case CRLF Envelope and Cross-Skill Reload Budget
status: active
source: run issue-7-debrief-loop-efficiency, REQ-13, 2027-01-02
links: L-SCP-2, L-RES-4, L-REQ-28, L-REQ-29, L-CMP-6, L-CMP-8, L-DEC-6, L-IMP-11, L-IMP-12, L-IMP-13, L-IMP-14, L-IMP-18, L-TST-26

The pack shall enforce strict orchestrator size, worst-case CRLF octet envelope, reference absence, and cumulative 11-skill reload budgets without raising the fixed `76,800`-byte cap:

| Metric | Target | Condition/Load | Measurement |
| --- | --- | --- | --- |
| `skills/persistent-mode/SKILL.md` LF size | `<= 66,000` bytes (`>= 10,727` B reclaimed from `76,727` B baseline) | Clean repo checkout, pure LF, zero UTF-8 BOM | `python -m pytest -q tests/test_issue7_fixtures.py -k budget` |
| Worst-case CRLF octet budget (`lf_bytes + newline_count`) | `<= 76,800` bytes | Windows CRLF newline expansion (`install.py` transform write) | `python -m pytest -q tests/test_issue7_fixtures.py -k crlf_envelope` |
| Cumulative 11-skill LF size | `<= 185,000` bytes (strictly below `186,418` B baseline) | All 11 `skills/*/SKILL.md` files normalized to LF | `python -m pytest -q tests/test_issue7_fixtures.py -k budget` |
| `skills/persistent-mode/references/` file count | `0` files (directory absent) | Tracked and working tree | `python scripts/check_release.py` |

## L-NFR-6: Release Parity Exact Per-File EOL Hygiene and Stdlib-Only Purity
status: active
source: run issue-7-debrief-loop-efficiency, REQ-18, 2027-01-02
links: L-SCP-2, L-REQ-29, L-REQ-30, L-REQ-31, L-CMP-8, L-INT-14, L-IMP-15, L-IMP-16, L-IMP-17, L-IMP-18, L-TST-30

The `v0.11.0` release metadata, manifests, user guides, skill pack, installer, release gate, and pytest fixtures (`RELEASE-INFO.txt`, `.claude-plugin/plugin.json`, `.cursor-plugin/plugin.json`, `gemini-extension.json`, `CITATION.cff`, `CHANGELOG.md`, `README.md`, `docs/index.html`, `docs/guide.md`, `docs/skill-usage.md`, `docs/other-agents.md`, `SKILLS.md`, and `tests/test_issue7_fixtures.py`) shall maintain full version parity, exact per-file LF/CRLF preservation, zero external runtime dependencies beyond Python 3.9+ stdlib (and `pytest` for tests), and strict prose and encoding hygiene:

| Metric | Target | Condition/Load | Measurement |
| --- | --- | --- | --- |
| Pack surface inventory | Exact `11` skills, `8` optional agents, `13` bundled craft refs (`<= 85` lines each, 4 required headings) | All 7 hosts (`install.py` native and transform) | `python scripts/check_release.py` and `python -m pytest -q tests/test_issue7_fixtures.py -k seven_host` |
| Release prose and encoding hygiene | `0` UTF-8 BOM, `0` literal U+2014 em dashes, `0` joint ISO prefixes (`ISO 15288` only), exact per-file LF/CRLF match, MPL-2.0 headers preserved | All governed skills, refs, agents, docs, and test files | `python scripts/check_release.py`, `python install.py --agent all --with-agents --dry-run`, and `python -m pytest -q` |
