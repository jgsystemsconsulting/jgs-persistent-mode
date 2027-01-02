<!-- Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE. -->
<!-- SPDX-License-Identifier: MPL-2.0 -->

# Product Requirements Document

Index references: [Stage 1 Elicit](1-elicit/index.md) | [Stage 3 Plan](3-plan/index.md)

## Problem and Vision

`jgs-persistent-mode` v0.11.0 is an 11-skill, 8-agent, 13-reference portable workflow pack aligned with ISO 15288 lifecycle traceability. Building on `persistent-evolve`, bundled craft references, and guided `persistent-setup`, v0.11.0 delivers GitHub issue #7: an unconditional Operator Journey Debrief in `## Completion Report`, a single final zero-edit confirmation pass for `improve=N` with `unconfirmed_circles` debt tracking and `improve + 2` / `improve + 4` headroom, depth-1 real-directory root-anchored `<root>/coverage/` and `<root>/htmlcov/` `F-full` exclusions, Stage 4 Path (a) 3-step flush-snapshot-dispatch ordering, Stage 6 `Wave L` untouched close-out link tolerance, and `~19.4 KiB` (`19,893` B reclaimed from `76,727` B) of durable headroom reclamation on `skills/persistent-mode/SKILL.md` (`<= 66,000` B LF, worst-case CRLF `<= 76,800` B).

## Users and Actors

- [L-ACT-1: Operator and Repository Maintainer](1-elicit/actors/evolve-actors.md#l-act-1-operator-and-repository-maintainer)
- [L-ACT-2: Coding Agent Host Runtime](1-elicit/actors/evolve-actors.md#l-act-2-coding-agent-host-runtime)

## Scope and Non-Goals

- [L-SCP-1: Opt-In Capability Evolution Audit and Batch Recursive Scope](1-elicit/scope/evolve-scope.md#l-scp-1-opt-in-capability-evolution-audit-and-batch-recursive-scope)
- [L-SCP-2: Operator Journey Debrief Single Final Confirmation Loop Efficiency and Lifecycle Hardening Scope](1-elicit/scope/issue7-scope.md#l-scp-2-operator-journey-debrief-single-final-confirmation-loop-efficiency-and-lifecycle-hardening-scope)

## Use-Case Map

- [L-UC-1: Run Report-Only Repository Capability Audit](1-elicit/use-cases/evolve-use-cases.md#l-uc-1-run-report-only-repository-capability-audit)
- [L-UC-2: Execute Batch-Approved Recursive Evolution Loop](1-elicit/use-cases/evolve-use-cases.md#l-uc-2-execute-batch-approved-recursive-evolution-loop)
- [L-UC-3: Install and Verify Ten-Skill Eight-Agent Pack Across Seven Hosts](1-elicit/use-cases/evolve-use-cases.md#l-uc-3-install-and-verify-ten-skill-eight-agent-pack-across-seven-hosts)
- [L-UC-4: Run Multi-Circle Improve Loop with Single Final Confirmation and Operator Journey Debrief](1-elicit/use-cases/issue7-use-cases.md#l-uc-4-run-multi-circle-improve-loop-with-single-final-confirmation-and-operator-journey-debrief)
- [L-UC-5: Stop or Resume an Unconfirmed Run with Provisional Journey Debrief](1-elicit/use-cases/issue7-use-cases.md#l-uc-5-stop-or-resume-an-unconfirmed-run-with-provisional-journey-debrief)

## Functional Requirements Map

- [L-REQ-1: Isolated Persistent Evolve Skill Packaging and Hygiene](3-plan/requirements/evolve-functional.md#l-req-1-isolated-persistent-evolve-skill-packaging-and-hygiene)
- [L-REQ-3: Repository-Agnostic Archetype Detection and Capability Inventory](3-plan/requirements/evolve-functional.md#l-req-3-repository-agnostic-archetype-detection-and-capability-inventory)
- [L-REQ-4: Five Specialist Lenses Adversarial Challenger and Bounded Market Pass](3-plan/requirements/evolve-functional.md#l-req-4-five-specialist-lenses-adversarial-challenger-and-bounded-market-pass)
- [L-REQ-7: Report-Only Stop and Batch-Approved Recursive State Machine](3-plan/requirements/evolve-functional.md#l-req-7-report-only-stop-and-batch-approved-recursive-state-machine)
- [L-REQ-9: Optional Evolve Agent Mirror Seven-Host Installer and Read-Only CI Parity](3-plan/requirements/evolve-functional.md#l-req-9-optional-evolve-agent-mirror-seven-host-installer-and-read-only-ci-parity)
- [L-REQ-10: Stdlib-Only Deterministic Evolve Fixture and Contract Test Suite](3-plan/requirements/evolve-functional.md#l-req-10-stdlib-only-deterministic-evolve-fixture-and-contract-test-suite)
- [L-REQ-11: Release Manifests Documentation and Gate Parity](3-plan/requirements/evolve-functional.md#l-req-11-release-manifests-documentation-and-gate-parity)
- [L-REQ-12: Thin Pre-Phase-0 Dispatch Hook with Non-Flag Fallthrough Guard](3-plan/requirements/evolve-functional.md#l-req-12-thin-pre-phase-0-dispatch-hook-with-non-flag-fallthrough-guard)
- [L-REQ-13: Elevate-First Track Tags Tier-First Ranking Deterministic Scoring and Priority Tiers](3-plan/requirements/evolve-functional.md#l-req-13-elevate-first-track-tags-tier-first-ranking-deterministic-scoring-and-priority-tiers)
- [L-REQ-14: Persistent Evolve Artifacts Reconciliation Scan Exclusion and Hardened Output Guard](3-plan/requirements/evolve-functional.md#l-req-14-persistent-evolve-artifacts-reconciliation-scan-exclusion-and-hardened-output-guard)
- [L-REQ-15: Lifecycle Read Cap Cleared BMAD Prerequisites and Canonical Skill Lookup](3-plan/requirements/evolve-functional.md#l-req-15-lifecycle-read-cap-cleared-bmad-prerequisites-and-canonical-skill-lookup)
- [L-REQ-16: Unconditional Operator Journey Debrief in Completion Report](3-plan/requirements/issue7-debrief-and-loop.md#l-req-16-unconditional-operator-journey-debrief-in-completion-report)
- [L-REQ-17: Fixed-Budget Per-Circle Journey Debrief in Retro and Read-Only Try-3 Ban](3-plan/requirements/issue7-debrief-and-loop.md#l-req-17-fixed-budget-per-circle-journey-debrief-in-retro-and-read-only-try-3-ban)
- [L-REQ-18: Stage-7-Bypassed Provisional Journey Debrief Fallback](3-plan/requirements/issue7-debrief-and-loop.md#l-req-18-stage-7-bypassed-provisional-journey-debrief-fallback)
- [L-REQ-19: Final Confirmation Re-Validation of Read-Only Try-3 Probes](3-plan/requirements/issue7-debrief-and-loop.md#l-req-19-final-confirmation-re-validation-of-read-only-try-3-probes)
- [L-REQ-20: Direct Intermediate Improve Circle Transition and Unconfirmed Circles Tracking](3-plan/requirements/issue7-debrief-and-loop.md#l-req-20-direct-intermediate-improve-circle-transition-and-unconfirmed-circles-tracking)
- [L-REQ-21: Single Final Zero-Edit Confirmation Gate Before Terminal Done Green](3-plan/requirements/issue7-debrief-and-loop.md#l-req-21-single-final-zero-edit-confirmation-gate-before-terminal-done-green)
- [L-REQ-22: Unconfirmed Early-Stop Blocked Red Guard Cold-Start Resume and Yellow Acceptance](3-plan/requirements/issue7-debrief-and-loop.md#l-req-22-unconfirmed-early-stop-blocked-red-guard-cold-start-resume-and-yellow-acceptance)
- [L-REQ-23: Updated Improve Plus Two Minimum and Improve Plus Four Recommended Setup Headroom](3-plan/requirements/issue7-debrief-and-loop.md#l-req-23-updated-improve-plus-two-minimum-and-improve-plus-four-recommended-setup-headroom)
- [L-REQ-24: Depth-1 Real-Directory Root-Anchored Coverage and Htmlcov F-Full Exclusions](3-plan/requirements/issue7-fingerprint-and-release.md#l-req-24-depth-1-real-directory-root-anchored-coverage-and-htmlcov-f-full-exclusions)
- [L-REQ-25: Stage 4 Path A Explicit Three-Step Flush Snapshot Dispatch Ordering](3-plan/requirements/issue7-fingerprint-and-release.md#l-req-25-stage-4-path-a-explicit-three-step-flush-snapshot-dispatch-ordering)
- [L-REQ-26: Wave L Flat Depth-1 Supersession Record and Human-Authorized Elicit Narrowing](3-plan/requirements/issue7-fingerprint-and-release.md#l-req-26-wave-l-flat-depth-1-supersession-record-and-human-authorized-elicit-narrowing)
- [L-REQ-27: Stage 6 Untouched Close-Out Link Tolerance Pending Terminal Publish](3-plan/requirements/issue7-fingerprint-and-release.md#l-req-27-stage-6-untouched-close-out-link-tolerance-pending-terminal-publish)
- [L-REQ-28: Inline Polarity-Complete Invariants and Gemini TOML Cursor MDC Transform Survival](3-plan/requirements/issue7-fingerprint-and-release.md#l-req-28-inline-polarity-complete-invariants-and-gemini-toml-cursor-mdc-transform-survival)
- [L-REQ-29: Stdlib-Only Deterministic Issue 7 Contract and Hardening Fixture Suite](3-plan/requirements/issue7-fingerprint-and-release.md#l-req-29-stdlib-only-deterministic-issue-7-contract-and-hardening-fixture-suite)
- [L-REQ-30: Wave L Lifecycle Drift Closure and Master VCRM Registration](3-plan/requirements/issue7-fingerprint-and-release.md#l-req-30-wave-l-lifecycle-drift-closure-and-master-vcrm-registration)
- [L-REQ-31: Operator-Approved AEL System Contract Sync with Byte-Identical Pins and Pinned Tests](3-plan/requirements/issue7-fingerprint-and-release.md#l-req-31-operator-approved-ael-system-contract-sync-with-byte-identical-pins-and-pinned-tests)

## Non-Functional Requirements

- [L-NFR-3: Licensing Line-Ending Hygiene Filtered Prose Standards and Stdlib-Only Python](3-plan/nfr/evolve-constraints.md#l-nfr-3-licensing-line-ending-hygiene-filtered-prose-standards-and-stdlib-only-python)
- [L-NFR-4: Human-Gated AEL Contract Governance Pre-Commit Allow-Spec-Edit and Pin Integrity](3-plan/nfr/evolve-constraints.md#l-nfr-4-human-gated-ael-contract-governance-pre-commit-allow-spec-edit-and-pin-integrity)
- [L-NFR-5: Orchestrator LF Size Worst-Case CRLF Envelope and Cross-Skill Reload Budget](3-plan/nfr/issue7-budgets-and-hygiene.md#l-nfr-5-orchestrator-lf-size-worst-case-crlf-envelope-and-cross-skill-reload-budget)
- [L-NFR-6: Release Parity Exact Per-File EOL Hygiene and Stdlib-Only Purity](3-plan/nfr/issue7-budgets-and-hygiene.md#l-nfr-6-release-parity-exact-per-file-eol-hygiene-and-stdlib-only-purity)

## Success Metrics and Glossary

- **Release parity (`v0.11.0`):** 11 skills, 8 optional agents, and 13 bundled craft references (`<= 85` lines each) verified across all 7 supported hosts (`claude`, `zcode`, `openclaw`, `copilot`, `codex`, `gemini`, `cursor`), `scripts/check_release.py` exiting 0, full 9-module pytest suite passing, and pre-commit `ael --no-daemon check --strict --allow-spec-edit` exiting 0 after operator approval (unflagged `ael --no-daemon check --strict` exiting 0 post-commit).
- **Orchestrator headroom and cross-skill budget:** `skills/persistent-mode/SKILL.md` stays `<= 66,000` bytes LF (`56,834` B LF achieved; `19,893` B / `~19.4 KiB` reclaimed), worst-case CRLF `lf_bytes + newline_count <= 76,800` bytes (`57,099` B achieved; `19,701` B / `~19.2 KiB` buffer), zero `skills/persistent-mode/references/`, pre-Phase-0 evolve hook `<= 5` body lines, and cumulative 11-skill LF size `<= 185,000` bytes (`170,080` B achieved).
- **`unconfirmed_circles`:** Persistent `state.md` debt counter tracking intermediate `improve` circles completed before the single final zero-edit confirmation pass clears it to `0` on `DONE` (`green`).
- **`CAP-n` / `EVO-n` / Elevate-first:** Grounded capability anchors, non-renumbered evolution proposals in `.persistent-mode/evolve/<slug>/backlog.md`, and `[ENHANCE]` (`1.20`) / `[CONNECT]` (`1.15`) priority multipliers over `[NEW]` (`1.00`).
