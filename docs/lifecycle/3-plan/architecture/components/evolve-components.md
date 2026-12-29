<!-- Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE. -->
<!-- SPDX-License-Identifier: MPL-2.0 -->

# Evolve Architecture Components

## L-CMP-1: Isolated Persistent Evolve Skill Specification
status: active
source: run persistent-evolve-v080, Architecture Components, 2026-12-29
links: L-ACT-2, L-RES-1, L-REQ-1, L-REQ-3, L-REQ-4, L-REQ-7, L-REQ-13, L-REQ-14, L-REQ-15, L-INT-1, L-INT-8, L-INT-9, L-INT-10, L-DEC-1, L-IMP-1, L-IMP-7

`skills/persistent-evolve/SKILL.md` encapsulates the complete capability-evolution workflow: archetype detection, `CAP-n` inventory construction, five specialist lenses (Path (a) parallel subagents and Path (b) sequential fallback), bounded opt-in `--with-market`, independent adversarial `challenger`, elevate-first deterministic scoring and tiering, acyclic dependency DAG waves, `.persistent-mode/evolve/<slug>/` storage, guarded `--out` export, report-only vs batch-approved recursive state machine, and lifecycle/BMAD interoperability.

## L-CMP-2: Thin Pre-Phase-0 Dispatch Hook in Persistent Mode
status: active
source: run persistent-evolve-v080, Architecture Components, 2026-12-29
links: L-REQ-12, L-INT-7, L-DEC-1, L-IMP-2, L-IMP-8

A minimal pre-Phase-0 branch inside `skills/persistent-mode/SKILL.md` (`argument-hint` update plus a 1-line opt-in dispatch rule within the `<= 5` body-line budget) that short-circuits `/persistent-mode evolve [flags]` and `/persistent-mode recursive [flags]` directly into `persistent-evolve` without entering Phase 0 steps 1 to 6 or bloating default 7-stage runs.

## L-CMP-3: Optional Evolve Agent Mirror
status: active
source: run persistent-evolve-v080, Architecture Components, 2026-12-29
links: L-ACT-2, L-RES-1, L-REQ-4, L-REQ-9, L-REQ-14, L-INT-1, L-INT-9, L-DEC-2, L-IMP-1, L-IMP-7

`agents/pm-evolve.md` provides a dispatch-free, read-only audit specialist agent for Claude Code and ZCode `--with-agents` installations, executing Path (b) sequential five-lens plus challenger audits under `audit_mode: single_subagent` with `Write` restricted to `.persistent-mode/evolve/<slug>/**` and validated `--out <path>` exports.

## L-CMP-4: Seven-Host Installer Release Gate and Read-Only CI
status: active
source: run persistent-evolve-v080, Architecture Components, 2026-12-29
links: L-REQ-9, L-REQ-11, L-NFR-3, L-INT-5, L-IMP-3, L-IMP-4, L-IMP-9

The packaging and validation triad (`install.py`, `scripts/check_release.py`, `.github/workflows/validate.yml`) plus `scripts/sync_version.py` and the 11 release/doc targets, synchronizing the 10-skill / 8-agent surface across `claude`, `zcode`, `openclaw`, `copilot`, `codex`, `gemini` (TOML transform), and `cursor` (MDC transform) while keeping CI strictly read-only (`permissions: read-all`, inline `python3 -I`).

## L-CMP-5: Deterministic Evolve Fixture and Contract Test Suite
status: active
source: run persistent-evolve-v080, Architecture Components, 2026-12-29
links: L-REQ-10, L-NFR-3, L-IMP-5, L-IMP-10, L-TST-10

`tests/test_evolve_fixtures.py` implements 11 stdlib-only pytest contract and simulation suites exercising `persistent-evolve` rules, `persistent-mode` thin-hook bounds, real 7-host `install.py` runs in temporary directories, release gate checks, and EOL/hygiene invariants with `PM_EVOLVE_ROOT` support for isolated fail-first mutation witnesses.
