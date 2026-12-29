<!-- Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE. -->
<!-- SPDX-License-Identifier: MPL-2.0 -->

# Evolve Known Issues

## L-KI-1: Backlog Scope Signature Column and Re-Audit Merge Edge Cases
status: active
source: run persistent-evolve-v080, F-14, 2026-12-29
links: L-REQ-14, L-INT-9, L-CMP-1, L-CMP-5, L-IMP-7, L-IMP-10, L-TST-16

The 10-column `backlog.md` schema in `skills/persistent-evolve/SKILL.md` specifies cross-round reconciliation by `(capability, scope_signature)` on re-audit round `R > 1` without a dedicated `Scope Signature` column, and the fixture helper `merge_backlog` in `tests/test_evolve_fixtures.py` overwrites an existing cleared `bmad_prereq` on reconciled rows and mints a fresh `EVO-n` ID when a `DEFERRED` or `DONE` signature recurs. Severity: MINOR (non-blocking). Follow-on polish can add an explicit `Scope Signature` column and preserve cleared prerequisites and terminal statuses across re-audits.

## L-KI-2: Standalone Persistent Mode Scan Exclusion Note for Evolve State
status: active
source: run persistent-evolve-v080, F-15, 2026-12-29
links: L-REQ-12, L-REQ-14, L-CMP-2, L-INT-7, L-INT-9, L-IMP-8, L-TST-14

Standalone `/persistent-mode` and `status all` sessions loading only `skills/persistent-mode/SKILL.md` do not explicitly restate that `.persistent-mode/evolve/<slug>/state.md` is excluded from Phase 0 single-writer and status scans (the exclusion is stated in `skills/persistent-evolve/SKILL.md`). Severity: MINOR (non-blocking), mitigated in practice by the nested depth-2 `evolve/` path and distinct `# Persistent Evolve State` heading. Follow-on polish can add one concise exclusion note inside `skills/persistent-mode/SKILL.md` while keeping the file below 76,800 bytes.
