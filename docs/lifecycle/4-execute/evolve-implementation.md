<!-- Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE. -->
<!-- SPDX-License-Identifier: MPL-2.0 -->

# Evolve Implementation Records

## L-IMP-1: Wave 1 Task 1 Evolve Skill and Agent Mirror Implementation
status: active
source: run persistent-evolve-v080, Task 1, 2026-12-29
links: L-REQ-1, L-REQ-3, L-REQ-4, L-REQ-7, L-REQ-9, L-REQ-13, L-REQ-14, L-REQ-15, L-NFR-3, L-CMP-1, L-CMP-3, L-INT-1, L-INT-8, L-INT-9, L-INT-10

Created `skills/persistent-evolve/SKILL.md` (UTF-8 without BOM, LF, MPL-2.0 header, zero U+2014 em dashes) implementing the complete archetype discovery, grounded `CAP-n` inventory, five-lens Path (a)/(b) JSON payload contract, adversarial challenger, bounded `--with-market`, elevate-first deterministic scoring, acyclic wave DAG, `.persistent-mode/evolve/<slug>/` storage, guarded `--out` export, report-only vs batch-approved recursive state machine, and lifecycle/BMAD interop contracts. Created `agents/pm-evolve.md` (LF, MPL-2.0 header, strict 3-key frontmatter `name`, `description`, `tools`) as the optional dispatch-free read-only Path (b) audit agent.

## L-IMP-2: Wave 1 Task 2 Thin Dispatch Hook Implementation
status: active
source: run persistent-evolve-v080, Task 2, 2026-12-29
links: L-REQ-12, L-NFR-3, L-CMP-2, L-INT-7

Updated `skills/persistent-mode/SKILL.md` preserving exact LF line endings, adding `evolve [flags] | recursive [flags] | ` to `argument-hint` and inserting a 1-line opt-in pre-Phase-0 dispatch branch (`**Opt-in capability evolution (before Phase 0):**`) between `**Read-only status (before Phase 0):**` and `1. **Trivial skip:**`, keeping total file size strictly below 76,800 bytes and leaving default 7-stage contracts unchanged.

## L-IMP-3: Wave 1 Task 3 Installer Release Gate and CI Parity Implementation
status: active
source: run persistent-evolve-v080, Task 3, 2026-12-29
links: L-REQ-9, L-NFR-3, L-CMP-4, L-INT-5

Updated `install.py` (preserving CRLF endings and all pinned function signatures) to expand `KIT_SKILLS` to 10 skills (`persistent-evolve`) and `KIT_AGENTS` to 8 agents (`pm-evolve`) across all 7 hosts while keeping link refusal, `PACK_MARKER`, and `_preserve_agent_pins` unchanged. Updated `scripts/check_release.py` (LF) and read-only `.github/workflows/validate.yml` (LF, `permissions: read-all`, inline `python3 -I`) with matching alphabetically sorted 10-skill and 8-agent expected lists.

## L-IMP-4: Wave 2 Task 4 Release Manifests and Documentation Synchronization
status: active
source: run persistent-evolve-v080, Task 4, 2026-12-29
links: L-REQ-11, L-NFR-3, L-CMP-4, L-INT-5

Stamped version `0.8.0` (`Tag: v0.8.0`) and 10-skill / 8-agent documentation parity across `RELEASE-INFO.txt`, `.claude-plugin/plugin.json`, `.cursor-plugin/plugin.json`, `gemini-extension.json`, `CITATION.cff`, `SKILLS.md` (CRLF), `README.md` (LF), `CHANGELOG.md` (LF), `docs/skill-usage.md` (CRLF), `docs/other-agents.md` (LF), and `docs/index.html` (LF), preserving exact `scripts/sync_version.py` match counts and keeping `It describes v0.6.0.` accurate for the rationale paper.

## L-IMP-5: Wave 3 Task 5 Deterministic Evolve Fixture Test Suite Implementation
status: active
source: run persistent-evolve-v080, Task 5, 2026-12-29
links: L-REQ-10, L-NFR-3, L-CMP-5, L-TST-10

Created `tests/test_evolve_fixtures.py` (LF, UTF-8 without BOM, MPL-2.0 header, Python 3.9+ stdlib plus pytest only, supporting `PM_EVOLVE_ROOT` temp-copy witnesses) with 11 test suites covering all v0.8.0 functional, interop, 7-host installer, CI, release-gate, and hygiene contracts while leaving `tests/test_install.py` and `tests/test_sync_version.py` untouched.

## L-IMP-6: Wave 4 Task 6 Operator-Approved AEL Contract Update
status: active
source: run persistent-evolve-v080, Task 6, 2026-12-29
links: L-NFR-4, L-DEC-5, L-TST-20

Following explicit operator review and authorization of the exact contract diff, updated `.ael/system.k` (LF, zero U+2014 em dashes) to reflect the 10-skill / 8-agent v0.8.0 surface and add `capability_evolution` and `isolated_evolve_skill` entities while keeping `.ael/ael.pins` (all 14 existing verifier pins) byte-identical.

## L-IMP-7: Round 2 Wave 1 Task 7 Evolve Skill and Agent Mirror Hardening
status: active
source: run persistent-evolve-v080, Task 7, 2026-12-29
links: L-REQ-14, L-REQ-15, L-NFR-3, L-CMP-1, L-CMP-3, L-INT-9, L-INT-10, L-TST-16, L-TST-18

Updated `skills/persistent-evolve/SKILL.md` and `agents/pm-evolve.md` (preserving UTF-8 without BOM, LF endings, MPL-2.0 headers, strict 3-key agent frontmatter, and zero U+2014 em dashes) to enforce repository-relative `--out <path>` refusal (empty, POSIX `/`, Windows drive-letter, UNC `\\`/`//`, `..` root escape, `.git/`, protected boundaries/ancestors/Windows casefold variants, and raw-segment symlinks/Windows junctions before normalizing with normalized-path-only writes), add explicit cleared BMAD prerequisite syntax `bmad_prereq: cleared (<skill>, <commit-or-ref>)` and canonical `_bmad/_config/bmad-help.csv` `bmad-prd` guidance, clarify Round-1 ledger-only kills vs re-audit `KILLED` and `R > 1` `(capability, scope_signature)` reconciliation, state `.persistent-mode/evolve/` single-writer and `status all` scan exclusion, and declare `"lens": "market"` plus `"urls"` schema for `lens-market.md`.

## L-IMP-8: Round 2 Wave 1 Task 8 Persistent Mode Thin Hook Precedence Guard
status: active
source: run persistent-evolve-v080, Task 8, 2026-12-29
links: L-REQ-12, L-NFR-3, L-CMP-2, L-INT-7, L-TST-14

Updated the single-line `**Opt-in capability evolution (before Phase 0):**` dispatch clause in `skills/persistent-mode/SKILL.md` (LF-only, 76,208 bytes < 76,800, 1 of 5 body-line cap) so non-flag remaining text after `evolve` or `recursive` falls through to Phase 0 as an ordinary task matching `status` precedence rules while keeping recognized `persistent-evolve` flag invocations routing cleanly before Phase 0.

## L-IMP-9: Round 2 Wave 1 Task 9 Optional Subagents Documentation Wording Alignment
status: active
source: run persistent-evolve-v080, Task 9, 2026-12-29
links: L-REQ-11, L-NFR-3, L-CMP-4, L-INT-5, L-TST-11

Harmonized 8-agent wording to `optional subagents` across `SKILLS.md` (pure CRLF preserved, line 27 heading `## Optional Subagents (\`--with-agents\`)`) and `docs/index.html` (pure LF preserved, line 160 `optional <code>--with-agents</code> subagents`), preserving exact `scripts/sync_version.py` match counts and the `It describes v0.6.0.` paper note.

## L-IMP-10: Round 2 Wave 2 Task 10 Evolve Fixture Test Suite Hardening and Drift Assertions
status: active
source: run persistent-evolve-v080, Task 10, 2026-12-29
links: L-REQ-7, L-REQ-10, L-REQ-12, L-REQ-13, L-REQ-14, L-REQ-15, L-NFR-3, L-CMP-5, L-INT-8, L-INT-9, L-INT-10, L-TST-10, L-TST-14, L-TST-15, L-TST-16, L-TST-17, L-TST-18

Hardened `tests/test_evolve_fixtures.py` (LF, UTF-8 without BOM, MPL-2.0 header, Python 3.9+ stdlib plus pytest only; `tests/test_install.py` and `tests/test_sync_version.py` untouched) with raw-segment symlink/Windows junction and normalized-write `--out` checks, pre-Phase-0 non-flag fallthrough routing tests, `TIER_ORDER`-before-`-score` ranking tests, cleared `bmad_prereq` `PROCEED` tests under `bmad_mode="enabled"`, Round-1 ledger-only vs `R > 1` reconciliation and `lens-market.md` schema tests, `optional subagents` wording lock, and direct `read_repo_text` clause assertions against `skills/persistent-evolve/SKILL.md`, `agents/pm-evolve.md`, and `skills/persistent-mode/SKILL.md`.
