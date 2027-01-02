<!-- Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE. -->
<!-- SPDX-License-Identifier: MPL-2.0 -->

# Issue 7 Architecture Components

## L-CMP-6: Core Loop Orchestrator and Debrief Confirmation State Engine
status: active
source: run issue-7-debrief-loop-efficiency, Architecture Components (Task 1), 2027-01-02
links: L-ACT-2, L-RES-4, L-REQ-16, L-REQ-18, L-REQ-20, L-REQ-21, L-REQ-22, L-REQ-24, L-REQ-25, L-REQ-26, L-REQ-27, L-REQ-28, L-NFR-5, L-INT-11, L-INT-12, L-INT-13, L-INT-14, L-DEC-6, L-DEC-7, L-IMP-11

- **Artifact:** `skills/persistent-mode/SKILL.md` (LF-only, zero `references/`, `<= 66,000` B LF, worst-case CRLF `<= 76,800` B).
- **Responsibility:** Enforce Phase 0 guardrails and resume reconciliation, two-phase Case A `improve=N` single final zero-edit confirmation pass with `unconfirmed_circles` persistence, depth-1 real-directory `<root>/coverage/` and `<root>/htmlcov/` `F-full` exclusions, Stage 4 Path (a) 3-step flush-snapshot-dispatch ordering, Stage 6 `Wave L` untouched close-out link tolerance, and unconditional `## Completion Report` Operator Journey Debrief (including `[STAGE 7 BYPASSED - PROVISIONAL]` early-stop fallback).
- **Boundaries:** Calls sibling stage skills `persistent-{execute,verify,review,retro,setup}` and preserves all inline core invariants verbatim when packaged by `install.py` across native hosts and Gemini `.toml` / Cursor `.mdc` transforms.

## L-CMP-7: Stage 4 to 7 and Setup Sibling Contracts
status: active
source: run issue-7-debrief-loop-efficiency, Architecture Components (Tasks 2 to 4), 2027-01-02
links: L-ACT-2, L-REQ-17, L-REQ-19, L-REQ-23, L-REQ-25, L-REQ-26, L-REQ-27, L-NFR-5, L-INT-12, L-INT-13, L-DEC-6, L-DEC-7, L-IMP-12, L-IMP-13, L-IMP-14

- **Artifacts:** `skills/persistent-{execute,verify,review,retro,setup}/SKILL.md`, four bundled craft references (`lifecycle-authoring.md`, `test-procedures-and-vcrm.md`, `artifact-craft-qa.md`, `rca-and-known-issues.md`, each `<= 85` lines LF-only), and four optional agent mirrors (`agents/pm-{execute,verify,review,retro}.md`).
- **Responsibility:** Own delegated stage-level contracts for Path (a) 3-step pre-wave ordering, `Wave L` flat depth-1 supersession recording and human-authorized `elicit.md` narrowing, Stage 5 final confirmation re-validation of strictly read-only Try-3 probes, Stage 6 untouched `6-review/` / `7-retro/` link tolerance, Stage 7 fixed-budget (`<= 25` lines/round) per-circle Journey Debrief with `improve=0`/doc-only streamlined path, and `persistent-setup` `improve + 2` minimum / `improve + 4` recommended (`Iterative polish` `improve=2 max-rounds=6`) headroom rules.
- **Boundaries:** Invoked by `L-CMP-6` during 7-stage loops or directly by the operator in standalone mode while staying within the cumulative 11-skill LF budget (`<= 185,000` B).

## L-CMP-8: Deterministic Issue 7 Hardening Fixture Suite
status: active
source: run issue-7-debrief-loop-efficiency, Architecture Components (Task 8), 2027-01-02
links: L-REQ-23, L-REQ-29, L-NFR-5, L-NFR-6, L-INT-14, L-IMP-18, L-TST-21, L-TST-22, L-TST-23, L-TST-24, L-TST-25, L-TST-26, L-TST-27

- **Artifacts:** `tests/test_issue7_fixtures.py` (new, LF-only, Python 3.9+ stdlib plus `pytest` only, honoring `PM_ISSUE7_ROOT` for isolated temp-copy fail-first witnesses) and updated `tests/test_setup_fixtures.py` (LF-only).
- **Responsibility:** Enforce orchestrator LF/CRLF/EOL/BOM and cumulative 11-skill size budgets, execute paired positive and seeded-violation negative controls across all four issue #7 capabilities plus `max-rounds` headroom, and verify real 7-host `install.py` native and Gemini `.toml` (`tomllib.loads`) / Cursor `.mdc` transform invariant survival inside `tmp_path`.
- **Boundaries:** Exercises `install.py`, `scripts/check_release.py`, and skill/reference/agent/guide files strictly in read-only or temporary directories without mutating live host paths, `.ael/ael.pins`, `tests/test_install.py`, or `tests/test_sync_version.py`.
