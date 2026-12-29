<!-- Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE. -->
<!-- SPDX-License-Identifier: MPL-2.0 -->

# Evolve Non-Functional Requirements

## L-NFR-1: Licensing Line-Ending Hygiene Prose Standards and Stdlib-Only Python
status: superseded
superseded-by: L-NFR-3
source: run persistent-evolve-v080, REQ-12, 2026-12-29
links: L-SCP-1, L-UC-3, L-REQ-10, L-CMP-4, L-CMP-5, L-IMP-1, L-IMP-2, L-IMP-3, L-IMP-4, L-IMP-5, L-TST-12

Every created or modified code, skill, agent, and documentation file must carry the MPL-2.0 copyright and `SPDX-License-Identifier: MPL-2.0` header, use UTF-8 without BOM, preserve exact per-file line endings (`LF` on `skills/persistent-mode/SKILL.md`, `skills/persistent-evolve/SKILL.md`, `agents/pm-evolve.md`, `README.md`, `CHANGELOG.md`, `docs/index.html`, `docs/other-agents.md`, `scripts/check_release.py`, `.github/workflows/validate.yml`, `tests/test_evolve_fixtures.py`; `CRLF` on `install.py`, `SKILLS.md`, `docs/skill-usage.md`), contain zero literal U+2014 em dashes, cite `ISO 15288` with no joint prefix, omit secrets and machine-local paths, pass plain-prose checks on durable prose, and introduce zero third-party Python dependencies.

## L-NFR-2: Human-Gated AEL Contract Governance and Verifier Pin Integrity
status: superseded
superseded-by: L-NFR-4
source: run persistent-evolve-v080, REQ-13, 2026-12-29
links: L-SCP-1, L-UC-3, L-REQ-10, L-DEC-5, L-IMP-6, L-TST-13

Automated execution waves must never edit `.ael/system.k`, `.ael/ael.pins`, or any other file under `.ael/` silently. Expanding the pack surface from 9 skills / 7 agents to 10 skills / 8 agents requires presenting the exact proposed `.ael/` diff to the operator and applying approved changes only in a dedicated gated step, preserving all 14 existing verifier pins intact and closing with `ael --no-daemon check --strict` exiting 0 (`0 errors, 0 warnings`).

## L-NFR-3: Licensing Line-Ending Hygiene Filtered Prose Standards and Stdlib-Only Python
status: active
source: run persistent-evolve-v080, REQ-12 (Round 2), 2026-12-29
links: L-SCP-1, L-UC-3, L-REQ-10, L-CMP-4, L-CMP-5, L-IMP-1, L-IMP-2, L-IMP-3, L-IMP-4, L-IMP-5, L-IMP-7, L-IMP-8, L-IMP-9, L-IMP-10, L-TST-19

Every created or modified code, skill, agent, and documentation file must carry MPL-2.0 copyright and `SPDX-License-Identifier: MPL-2.0` headers, use UTF-8 without BOM, preserve exact per-file line endings (`LF` on `skills/persistent-mode/SKILL.md`, `skills/persistent-evolve/SKILL.md`, `agents/pm-evolve.md`, `README.md`, `CHANGELOG.md`, `docs/index.html`, `docs/other-agents.md`, `scripts/check_release.py`, `.github/workflows/validate.yml`, `tests/test_evolve_fixtures.py`; `CRLF` on `install.py`, `SKILLS.md`, `docs/skill-usage.md`), contain zero literal U+2014 em dashes, cite `ISO 15288` with no joint prefix, omit secrets and machine-local paths, introduce zero third-party Python dependencies, and achieve zero unwaived real prose defects under filtered `prose_check.py` across the 6 edited Markdown prose files (`skills/persistent-evolve/SKILL.md`, `agents/pm-evolve.md`, `docs/skill-usage.md`, `docs/other-agents.md`, `README.md`, `CHANGELOG.md`), excluding only mechanical HTML `<!-- ... -->` comments, CLI `--[a-z][a-z0-9-]*` flags, shields.io `MPL--2.0` badge URLs, and normative AC-4/AC-5 `leverage` identifiers.

## L-NFR-4: Human-Gated AEL Contract Governance Pre-Commit Allow-Spec-Edit and Pin Integrity
status: active
source: run persistent-evolve-v080, REQ-13 (Round 2), 2026-12-29
links: L-SCP-1, L-UC-3, L-REQ-10, L-DEC-5, L-IMP-6, L-TST-20

Automated execution waves must never edit `.ael/system.k`, `.ael/ael.pins`, or any other file under `.ael/` silently. Expanding the pack surface from 9 skills / 7 agents to 10 skills / 8 agents requires presenting the exact proposed `.ael/` diff to the operator and applying approved changes only in a dedicated gated step while preserving all 14 existing verifier pins in `.ael/ael.pins` byte-identical, verified pre-commit via `ael --no-daemon check --strict --allow-spec-edit` exiting 0 (`32 entities`, `0 errors, 0 warnings`, `27/27` symbols, `14/14` anchors) and post-commit via unflagged `ael --no-daemon check --strict` exiting 0 once `.ael/system.k` is committed.
