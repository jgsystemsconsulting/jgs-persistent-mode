<!-- Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE. -->
<!-- SPDX-License-Identifier: MPL-2.0 -->

# Product Requirements Document

Index references: [Stage 1 Elicit](1-elicit/index.md) | [Stage 3 Plan](3-plan/index.md)

## Problem and Vision

`jgs-persistent-mode` v0.8.0 introduces `persistent-evolve`, an opt-in, repository-agnostic capability audit, planning report, persistent `EVO-n` backlog, and batch-approved recursive evolution workflow aligned with ISO 15288 lifecycle traceability. It sits beside `persistent-mode` behind a thin pre-Phase-0 hook so regular 7-stage runs stay lean while operators can audit and iteratively elevate any codebase under explicit human approval gates.

## Users and Actors

- [L-ACT-1: Operator and Repository Maintainer](1-elicit/actors/evolve-actors.md#l-act-1-operator-and-repository-maintainer)
- [L-ACT-2: Coding Agent Host Runtime](1-elicit/actors/evolve-actors.md#l-act-2-coding-agent-host-runtime)

## Scope and Non-Goals

- [L-SCP-1: Opt-In Capability Evolution Audit and Batch Recursive Scope](1-elicit/scope/evolve-scope.md#l-scp-1-opt-in-capability-evolution-audit-and-batch-recursive-scope)

## Use-Case Map

- [L-UC-1: Run Report-Only Repository Capability Audit](1-elicit/use-cases/evolve-use-cases.md#l-uc-1-run-report-only-repository-capability-audit)
- [L-UC-2: Execute Batch-Approved Recursive Evolution Loop](1-elicit/use-cases/evolve-use-cases.md#l-uc-2-execute-batch-approved-recursive-evolution-loop)
- [L-UC-3: Install and Verify Ten-Skill Eight-Agent Pack Across Seven Hosts](1-elicit/use-cases/evolve-use-cases.md#l-uc-3-install-and-verify-ten-skill-eight-agent-pack-across-seven-hosts)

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

## Non-Functional Requirements

- [L-NFR-3: Licensing Line-Ending Hygiene Filtered Prose Standards and Stdlib-Only Python](3-plan/nfr/evolve-constraints.md#l-nfr-3-licensing-line-ending-hygiene-filtered-prose-standards-and-stdlib-only-python)
- [L-NFR-4: Human-Gated AEL Contract Governance Pre-Commit Allow-Spec-Edit and Pin Integrity](3-plan/nfr/evolve-constraints.md#l-nfr-4-human-gated-ael-contract-governance-pre-commit-allow-spec-edit-and-pin-integrity)

## Success Metrics and Glossary

- **Release parity:** 10 skills and 8 optional agents verified across all 7 supported hosts (`claude`, `zcode`, `openclaw`, `copilot`, `codex`, `gemini`, `cursor`), `scripts/check_release.py` exiting 0, full pytest suite passing, and pre-commit `ael --no-daemon check --strict --allow-spec-edit` exiting 0 after operator approval (unflagged `ael --no-daemon check --strict` exiting 0 post-commit).
- **Zero default bloat:** `skills/persistent-mode/SKILL.md` stays strictly under 76,800 bytes with a pre-Phase-0 evolve hook of at most 5 body lines.
- **`CAP-n`:** Grounded repository capability anchor backed by verified relative `file:line` references.
- **`EVO-n`:** Non-renumbered capability-evolution proposal tracked across audit rounds in `.persistent-mode/evolve/<slug>/backlog.md`.
- **Elevate-first:** Ranking policy giving `[ENHANCE]` (`1.20`) and `[CONNECT]` (`1.15`) priority multipliers over scope-expanding `[NEW]` (`1.00`).
