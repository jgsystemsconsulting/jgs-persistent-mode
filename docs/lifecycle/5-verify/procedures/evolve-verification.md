<!-- Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE. -->
<!-- SPDX-License-Identifier: MPL-2.0 -->

# Evolve Verification Procedures

## L-TST-1: Verify Evolve Skill Frontmatter and Hygiene Contract
status: active
source: run persistent-evolve-v080, REQ-1, 2026-12-29
links: L-REQ-1, L-IMP-1

- V-Level: `Unit`
- Command: `python -m pytest -v tests/test_evolve_fixtures.py -k test_evolve_skill_frontmatter_and_hygiene_contract`
- Oracle: Validates kebab-case YAML frontmatter (`name: persistent-evolve`, `description`, `argument-hint`), MPL-2.0 copyright and SPDX headers within first 1024 bytes, `## When to use` and `## Prerequisites` headings, UTF-8 without BOM, LF endings, zero U+2014 em dashes, zero banned tool names or local paths, and complete normative sections in `skills/persistent-evolve/SKILL.md`.
- Fail-first witness: Temp copy with a literal U+2014 em dash or missing `## Prerequisites` under `PM_EVOLVE_ROOT` exits non-zero.

## L-TST-2: Verify Persistent Mode Thin Dispatch Hook Contract
status: superseded
superseded-by: L-TST-14
source: run persistent-evolve-v080, REQ-2, 2026-12-29
links: L-REQ-2, L-IMP-2

- V-Level: `Integration`
- Command: `python -m pytest -v tests/test_evolve_fixtures.py -k test_persistent_mode_thin_hook_contract` and `python -m pytest -v tests/test_lifecycle_fixtures.py tests/test_bmad_interop_fixtures.py`
- Oracle: Confirms `evolve [flags] | recursive [flags] | ` in `argument-hint`, pre-Phase-0 opt-in dispatch branch placed between `**Read-only status (before Phase 0):**` and `1. **Trivial skip:**` spanning at most 5 non-empty body lines, total file size below 76,800 bytes, LF endings, and zero regression on lifecycle and BMAD tests.
- Fail-first witness: Temp copy with a 6-line opt-in dispatch block under `PM_EVOLVE_ROOT` exits non-zero.

## L-TST-3: Verify Archetype Detection and Capability Inventory Contract
status: active
source: run persistent-evolve-v080, REQ-3, 2026-12-29
links: L-REQ-3, L-IMP-1

- V-Level: `Unit`
- Command: `python -m pytest -v tests/test_evolve_fixtures.py -k test_archetype_detection_and_capability_inventory_contract`
- Oracle: Verifies classification across all 7 archetypes (`web/mobile app`, `CLI`, `API/service`, `library/SDK`, `MCP server`, `skill pack`, `hybrid`), grounded `CAP-n` inventory acceptance of valid relative `file:line` anchors, rejection of phantom or out-of-range lines, and normative coverage in `skills/persistent-evolve/SKILL.md`.
- Fail-first witness: Temp copy removing `MCP server` or using a nonexistent anchor exits non-zero.

## L-TST-4: Verify Five Lenses Challenger and Bounded Market Contract
status: active
source: run persistent-evolve-v080, REQ-4, 2026-12-29
links: L-REQ-4, L-IMP-1

- V-Level: `Unit`
- Command: `python -m pytest -v tests/test_evolve_fixtures.py -k test_lenses_challenger_and_bounded_market_contract`
- Oracle: Confirms exact 5-lens enum (`outcome`, `depth`, `leverage`, `experience`, `enabler`), JSON payload schema and honest-zero empty array support, Path (a)/(b) `audit_mode` recording, challenger deduplication by `(capability, scope_signature)`, disk citation checks killing phantom references, bloat-kill ledger, and `--with-market` defaulting OFF with bounds (`<= 6` queries, `<= 4` sources, `<= 3` URL-cited proposals).
- Fail-first witness: Temp copy defaulting `with_market=True` or skipping phantom-citation rejection exits non-zero.

## L-TST-5: Verify Track Tags Elevate-First Scoring and Priority Tiers
status: superseded
superseded-by: L-TST-15
source: run persistent-evolve-v080, REQ-5, 2026-12-29
links: L-REQ-5, L-IMP-1

- V-Level: `Unit`
- Command: `python -m pytest -v tests/test_evolve_fixtures.py -k test_track_tags_scoring_tiebreakers_and_tiers`
- Oracle: Confirms track enum `{[ENHANCE], [CONNECT], [NEW]}` with `scope_expansion` flag on `[NEW]`, exact calibration (`9.60`, `9.20`, `8.00` for `I=4,L=2,C=2,E=2`; `22.50` -> `Now` for `[NEW]` `I=5,L=3,C=3,E=2`), 5-level deterministic tie-breakers, and 4 priority tiers (`Now`, `Next`, `Later`, `Deferred/Killed`).
- Fail-first witness: Temp copy setting `[NEW]` multiplier above `[ENHANCE]` exits non-zero.

## L-TST-6: Verify Evolve Artifacts DAG Waves and Output Path Guard
status: superseded
superseded-by: L-TST-16
source: run persistent-evolve-v080, REQ-6, 2026-12-29
links: L-REQ-6, L-IMP-1

- V-Level: `Integration`
- Command: `python -m pytest -v tests/test_evolve_fixtures.py -k test_evolve_artifacts_dag_waves_and_out_path_guard`
- Oracle: Validates `.persistent-mode/evolve/<slug>/` layout (`state.md`, `report.md`, dated archive, `backlog.md`, `lens-<name>.md`), planning-card schema, acyclic topological wave assignment with cycle rejection, non-renumbered 7-status `EVO-n` backlog, and `--out <path>` refusal of `docs/lifecycle/`, `_bmad-output/planning-artifacts/`, `.ael/`, ancestor prefixes, symlinks, and mixed-case separator variants.
- Fail-first witness: Temp copy dropping Windows casefold or ancestor-prefix refusal exits non-zero.

## L-TST-7: Verify Report-Only and Batch-Approved Recursive State Machine
status: superseded
superseded-by: L-TST-17
source: run persistent-evolve-v080, REQ-7, 2026-12-29
links: L-UC-1, L-UC-2, L-REQ-7, L-IMP-1

- V-Level: `Acceptance`
- Command: `python -m pytest -v tests/test_evolve_fixtures.py -k test_report_only_and_recursive_approval_state_machine`
- Oracle: Proves report-only mode writes only `.persistent-mode/evolve/<slug>/` with zero product-file edits, and recursive mode rejects empty/unapproved/killed/done IDs, executes exact operator-selected `EVO-n` IDs sequentially in wave order, persists `backlog.md` and `state.md` after each item, halts cleanly on `BLOCKED` or user stop, and requires explicit human confirmation before round `R+1`.
- Fail-first witness: Temp copy advancing past `BLOCKED` or auto-starting re-audit without confirmation exits non-zero.

## L-TST-8: Verify Lifecycle Read Cap and BMAD Interop Boundary
status: superseded
superseded-by: L-TST-18
source: run persistent-evolve-v080, REQ-8, 2026-12-29
links: L-REQ-8, L-IMP-1

- V-Level: `Integration`
- Command: `python -m pytest -v tests/test_evolve_fixtures.py -k test_lifecycle_and_bmad_interop_boundary`
- Oracle: Proves audit reads of `docs/lifecycle/` stay read-only within `3/3/5` caps with zero writes, and BMAD repo detection (`_bmad/` plus `_bmad-output/planning-artifacts/`) sets `bmad_mode: enabled`, honors `no-bmad`, bans writes under `_bmad-output/planning-artifacts/`, and blocks `[NEW]` or policy-changing `EVO-n` items with `BLOCKED:bmad_prereq`.
- Fail-first witness: Temp copy permitting a `[NEW]` item with an unmet `bmad_prereq` exits non-zero.

## L-TST-9: Verify Agent Mirror Seven-Host Installer and CI Parity
status: active
source: run persistent-evolve-v080, REQ-9, 2026-12-29
links: L-UC-3, L-REQ-9, L-IMP-1, L-IMP-3

- V-Level: `Integration`
- Command: `python -m pytest -v tests/test_evolve_fixtures.py -k test_agent_mirror_seven_host_installer_and_ci_parity`
- Oracle: Validates `agents/pm-evolve.md` strict 3-key frontmatter and MPL-2.0 header; executes `install.py` native, transform, agent, `--force` pin preservation, link refusal, foreign-file preservation, and `--uninstall` flows across all 7 hosts in temporary directories (10 skills, 8 agents); verifies sorted skill/agent parity across `install.py`, `scripts/check_release.py`, and read-only `.github/workflows/validate.yml`.
- Fail-first witness: Temp copy adding `model:` to `agents/pm-evolve.md` or dropping `persistent-evolve` from `scripts/check_release.py` exits non-zero.

## L-TST-10: Verify Full Pytest Suite and Pinned Test Preservation
status: active
source: run persistent-evolve-v080, REQ-10, 2026-12-29
links: L-REQ-10, L-CMP-5, L-IMP-5, L-IMP-10

- V-Level: `System`
- Command: `python -m pytest -v` and `git diff -- tests/test_install.py tests/test_sync_version.py`
- Oracle: Full pytest suite passes across all 6 test files (59 baseline tests plus 11 new evolve fixture tests, exit 0), AST import scan confirms stdlib-only imports in `tests/test_evolve_fixtures.py`, and `tests/test_install.py` and `tests/test_sync_version.py` show zero diff.
- Fail-first witness: Temp copy adding a non-stdlib import fails the AST import scan with exit non-zero.

## L-TST-11: Verify Release Metadata Documentation and Gate Parity
status: active
source: run persistent-evolve-v080, REQ-11, 2026-12-29
links: L-UC-3, L-REQ-11, L-IMP-4, L-IMP-9

- V-Level: `Acceptance`
- Command: `python scripts/check_release.py`, `python -m pytest -v tests/test_evolve_fixtures.py -k test_release_metadata_docs_and_gate_parity`, and `python -m pytest -v tests/test_sync_version.py`
- Oracle: `scripts/check_release.py` exits 0 (`release gate: PASS`), all 11 release targets carry `0.8.0` / `v0.8.0` and 10-skill / 8-agent parity, `README.md` and `docs/index.html` retain `It describes v0.6.0.`, and `tests/test_sync_version.py` passes.
- Fail-first witness: Temp copy reverting `RELEASE-INFO.txt` to `0.7.0` or dropping `persistent-evolve` from `SKILLS.md` exits non-zero.

## L-TST-12: Verify Line Endings License Headers Stdlib-Only Imports and Prose Hygiene
status: superseded
superseded-by: L-TST-19
source: run persistent-evolve-v080, REQ-12, 2026-12-29
links: L-NFR-1, L-IMP-1, L-IMP-2, L-IMP-3, L-IMP-4, L-IMP-5

- V-Level: `System`
- Command: `python -m pytest -v tests/test_evolve_fixtures.py -k test_v080_eol_headers_and_prose_hygiene` plus external `prose_check.py` over durable prose files (`skills/persistent-evolve/SKILL.md`, `agents/pm-evolve.md`, `docs/skill-usage.md`, `docs/other-agents.md`, `README.md`, `CHANGELOG.md`)
- Oracle: Confirms exact LF/CRLF preservation on all v0.8.0 target files, MPL-2.0 headers, stdlib-only AST imports, zero U+2014 em dashes, zero joint prefix on `ISO 15288`, and zero prose-slop findings.
- Fail-first witness: Temp copy converting `SKILLS.md` to LF exits non-zero.

## L-TST-13: Verify Operator-Approved AEL Contract and Verifier Pin Integrity
status: superseded
superseded-by: L-TST-20
source: run persistent-evolve-v080, REQ-13, 2026-12-29
links: L-NFR-2, L-IMP-6

- V-Level: `Acceptance`
- Command: `ael --no-daemon check --strict`
- Oracle: Confirms `.ael/` remains untouched before explicit operator approval, and after operator-approved `.ael/system.k` update completes with `.ael/ael.pins` untouched, `ael --no-daemon check --strict` exits 0 with 0 errors, 0 warnings, all public Python symbols covered, and all 14 verifier pin anchors resolved.
- Fail-first witness: Waived for external pinned verifier binary; pre-Task-6 run documents the unapproved 9-skill / 7-agent surface mismatch.
