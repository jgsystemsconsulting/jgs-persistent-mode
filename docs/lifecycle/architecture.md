<!-- Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE. -->
<!-- SPDX-License-Identifier: MPL-2.0 -->

# System Architecture

Index references: [Stage 3 Plan](3-plan/index.md) | [Stage 4 Execute](4-execute/index.md)

## System Context

`jgs-persistent-mode` v0.11.0 is a portable Markdown skill pack (`11` skills, `8` optional agent mirrors, `13` bundled stage craft references), Python 3.9+ stdlib cross-host installer, read-only release-gate/CI suite, and static metadata companion page supporting 7 coding-agent hosts (`claude`, `zcode`, `openclaw`, `copilot`, `codex`, `gemini`, `cursor`). Alongside `persistent-evolve` and guided `persistent-setup`, v0.11.0 hardens the 7-stage loop with an unconditional Operator Journey Debrief, two-phase Case A single final zero-edit confirmation (`unconfirmed_circles`), depth-1 real-directory root-anchored `<root>/coverage/` and `<root>/htmlcov/` `F-full` exclusions, Path (a) 3-step flush-snapshot-dispatch ordering, Stage 6 `Wave L` untouched close-out link tolerance, and `<= 66,000` B LF / `<= 76,800` B worst-case CRLF orchestrator headroom.

## Component Decomposition

- [L-CMP-1: Isolated Persistent Evolve Skill Specification](3-plan/architecture/components/evolve-components.md#l-cmp-1-isolated-persistent-evolve-skill-specification)
- [L-CMP-2: Thin Pre-Phase-0 Dispatch Hook in Persistent Mode](3-plan/architecture/components/evolve-components.md#l-cmp-2-thin-pre-phase-0-dispatch-hook-in-persistent-mode)
- [L-CMP-3: Optional Evolve Agent Mirror](3-plan/architecture/components/evolve-components.md#l-cmp-3-optional-evolve-agent-mirror)
- [L-CMP-4: Seven-Host Installer Release Gate and Read-Only CI](3-plan/architecture/components/evolve-components.md#l-cmp-4-seven-host-installer-release-gate-and-read-only-ci)
- [L-CMP-5: Deterministic Evolve Fixture and Contract Test Suite](3-plan/architecture/components/evolve-components.md#l-cmp-5-deterministic-evolve-fixture-and-contract-test-suite)
- [L-CMP-6: Core Loop Orchestrator and Debrief Confirmation State Engine](3-plan/architecture/components/issue7-components.md#l-cmp-6-core-loop-orchestrator-and-debrief-confirmation-state-engine)
- [L-CMP-7: Stage 4 to 7 and Setup Sibling Contracts](3-plan/architecture/components/issue7-components.md#l-cmp-7-stage-4-to-7-and-setup-sibling-contracts)
- [L-CMP-8: Deterministic Issue 7 Hardening Fixture Suite](3-plan/architecture/components/issue7-components.md#l-cmp-8-deterministic-issue-7-hardening-fixture-suite)

## Interface and Data Contract Register

- [L-INT-1: Skill and Agent Frontmatter Metadata Contract](3-plan/architecture/interfaces/evolve-interfaces.md#l-int-1-skill-and-agent-frontmatter-metadata-contract)
- [L-INT-5: Seven-Host Installer Release Gate and CI Parity Interface](3-plan/architecture/interfaces/evolve-interfaces.md#l-int-5-seven-host-installer-release-gate-and-ci-parity-interface)
- [L-INT-7: Pre-Phase-0 Evolution Invocation Dispatch Interface with Non-Flag Fallthrough](3-plan/architecture/interfaces/evolve-interfaces.md#l-int-7-pre-phase-0-evolution-invocation-dispatch-interface-with-non-flag-fallthrough)
- [L-INT-8: Per-Lens JSON Payload Challenger Tier-First Ranking and Market Schema Contract](3-plan/architecture/interfaces/evolve-interfaces.md#l-int-8-per-lens-json-payload-challenger-tier-first-ranking-and-market-schema-contract)
- [L-INT-9: Persistent Evolve Workspace Reconciliation Scan Exclusion and Hardened Output Guard](3-plan/architecture/interfaces/evolve-interfaces.md#l-int-9-persistent-evolve-workspace-reconciliation-scan-exclusion-and-hardened-output-guard)
- [L-INT-10: Lifecycle Read Cap Cleared BMAD Prerequisite and Canonical Lookup Boundary](3-plan/architecture/interfaces/evolve-interfaces.md#l-int-10-lifecycle-read-cap-cleared-bmad-prerequisite-and-canonical-lookup-boundary)
- [L-INT-11: State Unconfirmed Circles and Two-Phase Confirmation Contract](3-plan/architecture/interfaces/issue7-interfaces.md#l-int-11-state-unconfirmed-circles-and-two-phase-confirmation-contract)
- [L-INT-12: Retro Journey Debrief and Completion Report Contract](3-plan/architecture/interfaces/issue7-interfaces.md#l-int-12-retro-journey-debrief-and-completion-report-contract)
- [L-INT-13: F-Full Depth-1 Coverage Exclusion and Wave L Flat Supersession Boundary](3-plan/architecture/interfaces/issue7-interfaces.md#l-int-13-f-full-depth-1-coverage-exclusion-and-wave-l-flat-supersession-boundary)
- [L-INT-14: Seven-Host Installer Transform Invariant Survival Boundary](3-plan/architecture/interfaces/issue7-interfaces.md#l-int-14-seven-host-installer-transform-invariant-survival-boundary)

## Data Flow and Runtime Topology

1. **Invocation:** Operator calls `/persistent-evolve [recursive] [flags]` or `/persistent-mode evolve|recursive [flags]`; `persistent-mode` short-circuits before Phase 0 directly to `persistent-evolve`.
2. **Discovery and audit (strictly read-only):** Archetype detection and `CAP-n` inventory feed five specialist lenses (`outcome`, `depth`, `leverage`, `experience`, `enabler`) via Path (a) parallel read-only subagents (`lens-<name>.md`) or Path (b) sequential `pm-evolve`/inline execution, plus optional bounded `--with-market`, followed by an independent adversarial `challenger` pass.
3. **Persistence and gate:** Deterministic elevate-first scoring, priority tiers, and acyclic wave DAG emit `.persistent-mode/evolve/<slug>/` (`state.md`, `report.md`, dated archive, `backlog.md`) plus optional guarded `--out <path>`. Report-only stops cleanly; recursive mode pauses for exact operator-selected `EVO-n` IDs, runs inner `/persistent-mode` sequentially in wave order, halts on `BLOCKED` or user stop, and requires explicit confirmation before re-auditing.
4. **Core 7-stage loop runtime (`persistent-mode`):** Phase 0 initializes or resumes `.persistent-mode/<slug>/state.md`; Stage 4 runs Path (a) waves in strict 3-step order (flush `execution.md` and `state.md` first, capture pre-wave snapshot second, dispatch workers third) followed by sequential `Wave L` lifecycle updates; Convergence Case A transitions directly through intermediate `Plan -> Retro` circles while `improve_remaining > 0` (incrementing `unconfirmed_circles`) before gating `DONE` (`green`) on one single final zero-edit confirmation pass anchored to depth-1 real-directory `<root>/coverage/` and `<root>/htmlcov/` `F-full` exclusions; and every terminal or early stop emits an unconditional Operator Journey Debrief (`Before -> After -> Why`, tradeoffs/deferred items, and strictly read-only "Try these 3 things" probes, or `[STAGE 7 BYPASSED - PROVISIONAL]` fallback).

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
- [L-IMP-11: Wave 1 Task 1 Orchestrator Headroom Reclamation and Core Issue 7 Invariants](4-execute/issue7-implementation.md#l-imp-11-wave-1-task-1-orchestrator-headroom-reclamation-and-core-issue-7-invariants)
- [L-IMP-12: Wave 1 Task 2 Execute Skill Lifecycle Authoring Reference and Execute Agent Mirror](4-execute/issue7-implementation.md#l-imp-12-wave-1-task-2-execute-skill-lifecycle-authoring-reference-and-execute-agent-mirror)
- [L-IMP-13: Wave 1 Task 3 Verify and Review Skills Craft References and Agent Mirrors](4-execute/issue7-implementation.md#l-imp-13-wave-1-task-3-verify-and-review-skills-craft-references-and-agent-mirrors)
- [L-IMP-14: Wave 2 Task 4 Retro Skill RCA Reference Retro Agent and Setup Headroom Rules](4-execute/issue7-implementation.md#l-imp-14-wave-2-task-4-retro-skill-rca-reference-retro-agent-and-setup-headroom-rules)
- [L-IMP-15: Wave 2 Task 5 User Guides and Skill Index Documentation Alignment](4-execute/issue7-implementation.md#l-imp-15-wave-2-task-5-user-guides-and-skill-index-documentation-alignment)
- [L-IMP-16: Wave 3 Task 6 Release Metadata Manifests Changelog and Companion Page Sync](4-execute/issue7-implementation.md#l-imp-16-wave-3-task-6-release-metadata-manifests-changelog-and-companion-page-sync)
- [L-IMP-17: Wave 3 Task 7 Operator-Approved AEL System Contract Update](4-execute/issue7-implementation.md#l-imp-17-wave-3-task-7-operator-approved-ael-system-contract-update)
- [L-IMP-18: Wave 4 Task 8 Setup Fixture Updates and Deterministic Issue 7 Hardening Suite](4-execute/issue7-implementation.md#l-imp-18-wave-4-task-8-setup-fixture-updates-and-deterministic-issue-7-hardening-suite)
- [L-IMP-19: Wave L Lifecycle Drift Closure and Master VCRM Authoring](4-execute/issue7-implementation.md#l-imp-19-wave-l-lifecycle-drift-closure-and-master-vcrm-authoring)

## Quality Attributes

- **Durable headroom and zero default bloat:** `skills/persistent-mode/SKILL.md` stays `<= 66,000` B LF (`56,834` B LF achieved; `19,893` B / `~19.4 KiB` reclaimed) and `<= 76,800` B worst-case CRLF (`57,099` B achieved; `19,701` B / `~19.2 KiB` buffer) with zero `skills/persistent-mode/references/`, while cumulative 11-skill LF size stays `<= 185,000` B (`170,080` B achieved).
- **Safety, terminal assurance, and portability:** Stdlib-only Python 3.9+, read-only CI (`permissions: read-all`), non-dereferencing depth-1 coverage exclusions, mandatory final zero-edit confirmation before `DONE`/`green`, symlink/junction refusal, `PACK_MARKER` ownership checks, and inline invariant survival across Gemini `.toml` and Cursor `.mdc` transforms.
- **Governance integrity:** Hard human gates govern recursive batch selection, re-audit continuation, pre-run `F-full` opt-outs, `elicit.md` narrowing supersessions, BMAD planning prerequisites, and `.ael/` contract changes.

## Decision Register

- [L-DEC-1: Isolate Evolve Workflow Behind Thin Persistent Mode Hook](3-plan/architecture/decisions/evolve-decisions.md#l-dec-1-isolate-evolve-workflow-behind-thin-persistent-mode-hook)
- [L-DEC-2: Single Optional Agent Mirror with Dual-Path Lens Dispatch](3-plan/architecture/decisions/evolve-decisions.md#l-dec-2-single-optional-agent-mirror-with-dual-path-lens-dispatch)
- [L-DEC-3: Deterministic Elevate-First Scoring Over Telemetry Frameworks](3-plan/architecture/decisions/evolve-decisions.md#l-dec-3-deterministic-elevate-first-scoring-over-telemetry-frameworks)
- [L-DEC-4: Gitignored Evolve Workspace with Guarded Optional Export](3-plan/architecture/decisions/evolve-decisions.md#l-dec-4-gitignored-evolve-workspace-with-guarded-optional-export)
- [L-DEC-5: Mandatory Human Approval Gates for Recursive Batches and AEL Updates](3-plan/architecture/decisions/evolve-decisions.md#l-dec-5-mandatory-human-approval-gates-for-recursive-batches-and-ael-updates)
- [L-DEC-6: Reclaim Ten KiB on Persistent Mode Skill via Subtraction and Sibling Delegation](3-plan/architecture/decisions/issue7-decisions.md#l-dec-6-reclaim-ten-kib-on-persistent-mode-skill-via-subtraction-and-sibling-delegation)
- [L-DEC-7: Two-Phase Case A Single Final Confirmation Pass with Unconfirmed Circles](3-plan/architecture/decisions/issue7-decisions.md#l-dec-7-two-phase-case-a-single-final-confirmation-pass-with-unconfirmed-circles)
