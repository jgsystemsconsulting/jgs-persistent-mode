<!-- Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE. -->
<!-- SPDX-License-Identifier: MPL-2.0 -->

# System Architecture

Index references: [Stage 3 Plan](3-plan/index.md) | [Stage 4 Execute](4-execute/index.md)

## System Context

`jgs-persistent-mode` v0.8.0 is a portable Markdown skill pack, Python 3.9+ stdlib cross-host installer, read-only release-gate/CI suite, and static metadata companion page supporting 7 coding-agent hosts (`claude`, `zcode`, `openclaw`, `copilot`, `codex`, `gemini`, `cursor`). `persistent-evolve` extends the pack as an isolated sibling skill reached directly or via a thin pre-Phase-0 dispatch branch in `persistent-mode`, interoperating cleanly with `docs/lifecycle/` and BMAD-governed repositories without creating shadow trees or mutating planning artifacts.

## Component Decomposition

- [L-CMP-1: Isolated Persistent Evolve Skill Specification](3-plan/architecture/components/evolve-components.md#l-cmp-1-isolated-persistent-evolve-skill-specification)
- [L-CMP-2: Thin Pre-Phase-0 Dispatch Hook in Persistent Mode](3-plan/architecture/components/evolve-components.md#l-cmp-2-thin-pre-phase-0-dispatch-hook-in-persistent-mode)
- [L-CMP-3: Optional Evolve Agent Mirror](3-plan/architecture/components/evolve-components.md#l-cmp-3-optional-evolve-agent-mirror)
- [L-CMP-4: Seven-Host Installer Release Gate and Read-Only CI](3-plan/architecture/components/evolve-components.md#l-cmp-4-seven-host-installer-release-gate-and-read-only-ci)
- [L-CMP-5: Deterministic Evolve Fixture and Contract Test Suite](3-plan/architecture/components/evolve-components.md#l-cmp-5-deterministic-evolve-fixture-and-contract-test-suite)

## Interface and Data Contract Register

- [L-INT-1: Skill and Agent Frontmatter Metadata Contract](3-plan/architecture/interfaces/evolve-interfaces.md#l-int-1-skill-and-agent-frontmatter-metadata-contract)
- [L-INT-5: Seven-Host Installer Release Gate and CI Parity Interface](3-plan/architecture/interfaces/evolve-interfaces.md#l-int-5-seven-host-installer-release-gate-and-ci-parity-interface)
- [L-INT-7: Pre-Phase-0 Evolution Invocation Dispatch Interface with Non-Flag Fallthrough](3-plan/architecture/interfaces/evolve-interfaces.md#l-int-7-pre-phase-0-evolution-invocation-dispatch-interface-with-non-flag-fallthrough)
- [L-INT-8: Per-Lens JSON Payload Challenger Tier-First Ranking and Market Schema Contract](3-plan/architecture/interfaces/evolve-interfaces.md#l-int-8-per-lens-json-payload-challenger-tier-first-ranking-and-market-schema-contract)
- [L-INT-9: Persistent Evolve Workspace Reconciliation Scan Exclusion and Hardened Output Guard](3-plan/architecture/interfaces/evolve-interfaces.md#l-int-9-persistent-evolve-workspace-reconciliation-scan-exclusion-and-hardened-output-guard)
- [L-INT-10: Lifecycle Read Cap Cleared BMAD Prerequisite and Canonical Lookup Boundary](3-plan/architecture/interfaces/evolve-interfaces.md#l-int-10-lifecycle-read-cap-cleared-bmad-prerequisite-and-canonical-lookup-boundary)

## Data Flow and Runtime Topology

1. **Invocation:** Operator calls `/persistent-evolve [recursive] [flags]` or `/persistent-mode evolve|recursive [flags]`; `persistent-mode` short-circuits before Phase 0 directly to `persistent-evolve`.
2. **Discovery and audit (strictly read-only):** Archetype detection and `CAP-n` inventory feed five specialist lenses (`outcome`, `depth`, `leverage`, `experience`, `enabler`) via Path (a) parallel read-only subagents (`lens-<name>.md`) or Path (b) sequential `pm-evolve`/inline execution, plus optional bounded `--with-market`, followed by an independent adversarial `challenger` pass.
3. **Persistence and gate:** Deterministic elevate-first scoring, priority tiers, and acyclic wave DAG emit `.persistent-mode/evolve/<slug>/` (`state.md`, `report.md`, dated archive, `backlog.md`) plus optional guarded `--out <path>`. Report-only stops cleanly; recursive mode pauses for exact operator-selected `EVO-n` IDs, runs inner `/persistent-mode` sequentially in wave order, halts on `BLOCKED` or user stop, and requires explicit confirmation before re-auditing.

Implementation records:
- [L-IMP-1: Wave 1 Task 1 Evolve Skill and Agent Mirror Implementation](4-execute/evolve-implementation.md#l-imp-1-wave-1-task-1-evolve-skill-and-agent-mirror-implementation)
- [L-IMP-2: Wave 1 Task 2 Thin Dispatch Hook Implementation](4-execute/evolve-implementation.md#l-imp-2-wave-1-task-2-thin-dispatch-hook-implementation)
- [L-IMP-3: Wave 1 Task 3 Installer Release Gate and CI Parity Implementation](4-execute/evolve-implementation.md#l-imp-3-wave-1-task-3-installer-release-gate-and-ci-parity-implementation)
- [L-IMP-4: Wave 2 Task 4 Release Manifests and Documentation Synchronization](4-execute/evolve-implementation.md#l-imp-4-wave-2-task-4-release-manifests-and-documentation-synchronization)
- [L-IMP-5: Wave 3 Task 5 Deterministic Evolve Fixture Test Suite Implementation](4-execute/evolve-implementation.md#l-imp-5-wave-3-task-5-deterministic-evolve-fixture-test-suite-implementation)
- [L-IMP-6: Wave 4 Task 6 Operator-Approved AEL Contract Update](4-execute/evolve-implementation.md#l-imp-6-wave-4-task-6-operator-approved-ael-contract-update)
- [L-IMP-7: Round 2 Wave 1 Task 7 Evolve Skill and Agent Mirror Hardening](4-execute/evolve-implementation.md#l-imp-7-round-2-wave-1-task-7-evolve-skill-and-agent-mirror-hardening)
- [L-IMP-8: Round 2 Wave 1 Task 8 Persistent Mode Thin Hook Precedence Guard](4-execute/evolve-implementation.md#l-imp-8-round-2-wave-1-task-8-persistent-mode-thin-hook-precedence-guard)
- [L-IMP-9: Round 2 Wave 1 Task 9 Optional Subagents Documentation Wording Alignment](4-execute/evolve-implementation.md#l-imp-9-round-2-wave-1-task-9-optional-subagents-documentation-wording-alignment)
- [L-IMP-10: Round 2 Wave 2 Task 10 Evolve Fixture Test Suite Hardening and Drift Assertions](4-execute/evolve-implementation.md#l-imp-10-round-2-wave-2-task-10-evolve-fixture-test-suite-hardening-and-drift-assertions)

## Quality Attributes

- **Isolation and zero default bloat:** Full evolve specification lives outside `skills/persistent-mode/SKILL.md`, keeping normal runs unaffected and file size under 75 KiB.
- **Safety and portability:** Stdlib-only Python 3.9+, read-only CI (`permissions: read-all`), symlink/junction refusal, `PACK_MARKER` ownership checks, Windows case-folded protected-path refusal, and MPL-2.0 / plain-prose hygiene across all 7 hosts.
- **Governance integrity:** Hard human gates govern recursive batch selection, re-audit continuation, BMAD planning prerequisites, and `.ael/` contract changes.

## Decision Register

- [L-DEC-1: Isolate Evolve Workflow Behind Thin Persistent Mode Hook](3-plan/architecture/decisions/evolve-decisions.md#l-dec-1-isolate-evolve-workflow-behind-thin-persistent-mode-hook)
- [L-DEC-2: Single Optional Agent Mirror with Dual-Path Lens Dispatch](3-plan/architecture/decisions/evolve-decisions.md#l-dec-2-single-optional-agent-mirror-with-dual-path-lens-dispatch)
- [L-DEC-3: Deterministic Elevate-First Scoring Over Telemetry Frameworks](3-plan/architecture/decisions/evolve-decisions.md#l-dec-3-deterministic-elevate-first-scoring-over-telemetry-frameworks)
- [L-DEC-4: Gitignored Evolve Workspace with Guarded Optional Export](3-plan/architecture/decisions/evolve-decisions.md#l-dec-4-gitignored-evolve-workspace-with-guarded-optional-export)
- [L-DEC-5: Mandatory Human Approval Gates for Recursive Batches and AEL Updates](3-plan/architecture/decisions/evolve-decisions.md#l-dec-5-mandatory-human-approval-gates-for-recursive-batches-and-ael-updates)
