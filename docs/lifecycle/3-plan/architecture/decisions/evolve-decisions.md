<!-- Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE. -->
<!-- SPDX-License-Identifier: MPL-2.0 -->

# Evolve Architectural Decisions

## L-DEC-1: Isolate Evolve Workflow Behind Thin Persistent Mode Hook
status: active
source: run persistent-evolve-v080, Resolved Decision 1, 2026-12-29
links: L-REQ-1, L-REQ-12, L-CMP-1, L-CMP-2, L-INT-7

Keep the entire capability-evolution specification in sibling skill `skills/persistent-evolve/SKILL.md` and expose it from `skills/persistent-mode/SKILL.md` via a pre-Phase-0 branch bounded to at most 5 body lines (implemented in 1 body line) plus `argument-hint`. This avoids bloating default 7-stage `persistent-mode` context while offering both standalone `/persistent-evolve` and unified `/persistent-mode evolve|recursive` entrypoints across all 7 hosts.

## L-DEC-2: Single Optional Agent Mirror with Dual-Path Lens Dispatch
status: active
source: run persistent-evolve-v080, Resolved Decision 3, 2026-12-29
links: L-RES-1, L-REQ-4, L-REQ-9, L-CMP-3

Ship one optional agent (`agents/pm-evolve.md`) instead of six per-lens agents. Tier 1 dispatch-capable hosts run five concurrent read-only lens subagents plus a fresh challenger subagent inline from the skill contract (Path (a)); single-subagent and inline hosts fall back deterministically to sequential checklists via `pm-evolve` or inline execution (Path (b)), preserving compact 10-skill / 8-agent packaging parity.

## L-DEC-3: Deterministic Elevate-First Scoring Over Telemetry Frameworks
status: active
source: run persistent-evolve-v080, Resolved Decision 3, 2026-12-29
links: L-RES-2, L-REQ-13, L-INT-8

Use the pure repository-grounded integer rubric `score = round((I * L * C * T) / E, 2)` with elevate-first track multipliers (`[ENHANCE]=1.20`, `[CONNECT]=1.15`, `[NEW]=1.00`) and 5-step deterministic tie-breakers rather than RICE or WSJF. Source repositories lack external reach or revenue telemetry, whereas this formula eliminates guesswork, prioritizes strengthening existing capabilities by default, flags `[NEW]` explicitly as scope expansion, and verifies deterministically in stdlib Python tests.

## L-DEC-4: Gitignored Evolve Workspace with Guarded Optional Export
status: active
source: run persistent-evolve-v080, Resolved Decision 4, 2026-12-29
links: L-RES-3, L-REQ-14, L-INT-9

Store persistent audit state, reports, archives, per-lens files, and `EVO-n` backlogs under gitignored `.persistent-mode/evolve/<slug>/` rather than committing `docs/evolve/`. This preserves the zero-diff read-only audit invariant, keeps inner `persistent-mode` confirmation fingerprints clean, and supports explicit report export via `--out <path>` guarded against protected lifecycle, BMAD, and `.ael/` directories.

## L-DEC-5: Mandatory Human Approval Gates for Recursive Batches and AEL Updates
status: active
source: run persistent-evolve-v080, Resolved Decision 2, 2026-12-29
links: L-REQ-7, L-NFR-4, L-IMP-6

Enforce hard human gates at two irreversible or high-impact boundaries: (1) recursive evolution halts for exact operator-selected `EVO-n` IDs before launching inner `persistent-mode` runs and halts again before any follow-up re-audit round; and (2) expanding `.ael/system.k` from 9 skills / 7 agents to 10 skills / 8 agents requires explicit operator review and authorization of the exact diff while preserving existing `.ael/ael.pins` untouched.
