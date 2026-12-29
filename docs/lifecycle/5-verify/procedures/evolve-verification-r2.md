<!-- Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE. -->
<!-- SPDX-License-Identifier: MPL-2.0 -->

# Evolve Verification Procedures Round 2

## L-TST-14: Verify Persistent Mode Thin Dispatch Hook and Non-Flag Fallthrough Contract
status: active
source: run persistent-evolve-v080, REQ-2 (Round 2), 2026-12-29
links: L-REQ-12, L-IMP-2, L-IMP-8, L-IMP-10

- V-Level: `Integration`
- Command: `python -m pytest -v tests/test_evolve_fixtures.py -k test_persistent_mode_thin_hook_contract` and `python -m pytest -v tests/test_lifecycle_fixtures.py tests/test_bmad_interop_fixtures.py`
- Oracle: Confirms `evolve [flags] | recursive [flags] | ` in `argument-hint`, pre-Phase-0 opt-in dispatch branch between `**Read-only status (before Phase 0):**` and `1. **Trivial skip:**` spanning at most 5 non-empty body lines, explicit non-flag remaining-text fallthrough to Phase 0 matching `status` precedence (verified on `/persistent-mode recursive descent parser` and `/persistent-mode evolve auth schema` -> Phase 0 vs `/persistent-mode evolve --focus api` -> `persistent-evolve`), total size strictly below 76,800 bytes, LF endings, and zero regression across lifecycle and BMAD tests.
- Fail-first witness: Temp copy with a 6-line opt-in dispatch block or missing the non-flag fallthrough clause under `PM_EVOLVE_ROOT` exits non-zero.

## L-TST-15: Verify Track Tags Tier-First Ranking Elevate-First Scoring and Priority Tiers
status: active
source: run persistent-evolve-v080, REQ-5 (Round 2), 2026-12-29
links: L-REQ-13, L-IMP-1, L-IMP-10

- V-Level: `Unit`
- Command: `python -m pytest -v tests/test_evolve_fixtures.py -k test_track_tags_scoring_tiebreakers_and_tiers`
- Oracle: Confirms track enum `{[ENHANCE], [CONNECT], [NEW]}` with `scope_expansion` flag on `[NEW]`, exact formula calibration (`9.60`, `9.20`, `8.00` for `I=4,L=2,C=2,E=2`; `22.50` -> `Now` for `[NEW]` `I=5,L=3,C=3,E=2`), `proposal_rank_key` sorting by `TIER_ORDER` (`Now` < `Next` < `Later` < `Deferred/Killed`) before `-score` and the 5-step tie-breakers (proving `Next`-tier score `9.0` with `C == 1` sorts behind `Now`-tier score `8.0` with `I=4, C=2`), and 4 priority tiers (`Now`, `Next`, `Later`, `Deferred/Killed`).
- Fail-first witness: Temp copy omitting `TIER_ORDER` from `proposal_rank_key` or setting `[NEW]` multiplier above `[ENHANCE]` exits non-zero.

## L-TST-16: Verify Evolve Artifacts Reconciliation Hardened Output Guard and Direct Skill Clauses
status: active
source: run persistent-evolve-v080, REQ-6 (Round 2), 2026-12-29
links: L-REQ-14, L-IMP-1, L-IMP-7, L-IMP-10

- V-Level: `Integration`
- Command: `python -m pytest -v tests/test_evolve_fixtures.py -k test_evolve_artifacts_dag_waves_and_out_path_guard`
- Oracle: Validates `.persistent-mode/evolve/<slug>/` layout (`state.md`, `report.md`, dated archive, `backlog.md`, `lens-<name>.md`), planning-card schema, acyclic wave DAG with cycle rejection, Round-1 ledger-only kills vs re-audit `KILLED`, `(capability, scope_signature)` reconciliation on `R > 1`, `.persistent-mode/evolve/` scan exclusion, `"lens": "market"` plus `"urls"` schema, `--out <path>` accepting repository-relative paths only while refusing empty, POSIX `/`, Windows drive-letter, UNC `\\`/`//`, `..` root escape, `.git/`, protected boundaries/ancestors/Windows casefold variants, and raw-segment symlinks or Windows junctions before normalizing while writing strictly to the normalized path, plus direct assertions against `skills/persistent-evolve/SKILL.md` and `agents/pm-evolve.md`.
- Fail-first witness: Temp copy removing UNC, `..`, `.git/`, or raw-segment refusal clauses from `skills/persistent-evolve/SKILL.md` under `PM_EVOLVE_ROOT`, or checking symlinks post-normalize, exits non-zero.

## L-TST-17: Verify Report-Only and Recursive State Machine with Direct Skill Clauses
status: active
source: run persistent-evolve-v080, REQ-7 (Round 2), 2026-12-29
links: L-UC-1, L-UC-2, L-REQ-7, L-IMP-1, L-IMP-10

- V-Level: `Acceptance`
- Command: `python -m pytest -v tests/test_evolve_fixtures.py -k test_report_only_and_recursive_approval_state_machine`
- Oracle: Proves report-only mode writes only `.persistent-mode/evolve/<slug>/` with zero product-file diff, recursive mode rejects empty/unapproved/killed/done IDs, executes exact operator-selected `EVO-n` IDs sequentially in wave order, updates `backlog.md` and `state.md` after every item, halts cleanly on `BLOCKED` or user stop leaving remaining approved IDs unstarted, refuses re-audit round `R+1` until explicit confirmation, and directly asserts Phase 6 report-only, exact `EVO-n` gate, `BLOCKED` halt, and `re_audit_pending` consent clauses in `skills/persistent-evolve/SKILL.md`.
- Fail-first witness: Temp copy removing `re_audit_pending` or `BLOCKED` halt clauses from `skills/persistent-evolve/SKILL.md` under `PM_EVOLVE_ROOT`, or advancing past a `BLOCKED` item, exits non-zero.

## L-TST-18: Verify Lifecycle Read Cap Cleared BMAD Prerequisite and Direct Skill Clauses
status: active
source: run persistent-evolve-v080, REQ-8 (Round 2), 2026-12-29
links: L-REQ-15, L-IMP-1, L-IMP-7, L-IMP-10

- V-Level: `Integration`
- Command: `python -m pytest -v tests/test_evolve_fixtures.py -k test_lifecycle_and_bmad_interop_boundary`
- Oracle: Proves audit reads of `docs/lifecycle/` stay read-only within `3/3/5` caps with zero writes, BMAD repo detection (`_bmad/` plus `_bmad-output/planning-artifacts/`) sets `bmad_mode: enabled`, honors `no-bmad`, forbids writes under `_bmad-output/planning-artifacts/`, blocks missing (`MISSING:bmad_prereq`) or uncleared (`BLOCKED:bmad_prereq`) prerequisites on `[NEW]` or policy items, allows `PROCEED` under `bmad_mode="enabled"` when `bmad_prereq: cleared (<skill>, <commit-or-ref>)` is recorded, directs canonical `bmad-prd` lookup via `_bmad/_config/bmad-help.csv`, and directly asserts all lifecycle and BMAD clauses in `skills/persistent-evolve/SKILL.md`.
- Fail-first witness: Temp copy removing `bmad_prereq: cleared` or `_bmad/_config/bmad-help.csv` guidance from `skills/persistent-evolve/SKILL.md` under `PM_EVOLVE_ROOT`, or allowing an uncleared `[NEW]` item to return `PROCEED`, exits non-zero.

## L-TST-19: Verify Line Endings License Headers Stdlib-Only Imports and Filtered Prose Hygiene
status: active
source: run persistent-evolve-v080, REQ-12 (Round 2), 2026-12-29
links: L-NFR-3, L-IMP-1, L-IMP-2, L-IMP-3, L-IMP-4, L-IMP-5, L-IMP-7, L-IMP-8, L-IMP-9, L-IMP-10

- V-Level: `System`
- Command: `python -m pytest -v tests/test_evolve_fixtures.py -k test_v080_eol_headers_and_prose_hygiene` plus filtered `prose_check.py` over the 6 edited Markdown prose files (`skills/persistent-evolve/SKILL.md`, `agents/pm-evolve.md`, `docs/skill-usage.md`, `docs/other-agents.md`, `README.md`, `CHANGELOG.md`)
- Oracle: Confirms exact LF/CRLF preservation on all v0.8.0 target files, MPL-2.0 headers, stdlib-only AST imports, zero U+2014 em dashes, zero joint prefix on `ISO 15288`, and zero unwaived real prose defects under filtered `prose_check.py` excluding only HTML `<!-- ... -->` comments, CLI `--[a-z][a-z0-9-]*` flags, shields.io `MPL--2.0` badge URLs, and normative AC-4/AC-5 `leverage` identifiers.
- Fail-first witness: Temp copy converting `SKILLS.md` to LF exits non-zero under `PM_EVOLVE_ROOT`, and temp copy adding a real slop phrase to `README.md` makes the filtered `prose_check.py` check exit 1.

## L-TST-20: Verify Pre-Commit Allow-Spec-Edit AEL Contract and Verifier Pin Integrity
status: active
source: run persistent-evolve-v080, REQ-13 (Round 2), 2026-12-29
links: L-NFR-4, L-IMP-6

- V-Level: `Acceptance`
- Command: `ael --no-daemon check --strict --allow-spec-edit` and `git diff -- .ael/ael.pins`
- Oracle: Confirms `.ael/ael.pins` remains byte-identical (all 14 existing verifier pins untouched), `.ael/system.k` holds only the Round 1 Task 6 operator-approved diff with zero Round 2 `.ael/` edits, and pre-commit `ael --no-daemon check --strict --allow-spec-edit` exits 0 (`32 entities`, `0 active changes`, `0 errors, 0 warnings`, `27/27` symbols, `14/14` anchors; unflagged `ael --no-daemon check --strict` exits 0 post-commit once `.ael/system.k` is committed).
- Fail-first witness: Waived because `ael` is an existing external pinned contract verifier binary (no newly added check).
