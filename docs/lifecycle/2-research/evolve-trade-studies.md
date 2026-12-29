<!-- Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE. -->
<!-- SPDX-License-Identifier: MPL-2.0 -->

# Evolve Trade Studies

## L-RES-1: Agent Packaging and Lens Dispatch Trade Study
status: active
source: run persistent-evolve-v080, L-RES-1, 2026-12-29
links: L-REQ-4, L-REQ-9, L-CMP-1, L-CMP-3, L-DEC-2

Evaluated three packaging options for `persistent-evolve` lens execution:
- Option A (Selected): one optional `agents/pm-evolve.md` mirror plus inline specialist lens contracts. On Tier 1 dispatch-capable hosts (Path (a)), the orchestrator dispatches five fresh concurrent read-only lens subagents (`outcome`, `depth`, `leverage`, `experience`, `enabler`) writing isolated `lens-<name>.md` files, followed by one fresh adversarial `challenger` subagent. On single-subagent or Tier 2 hosts (Path (b)), `pm-evolve` (or an inline session) executes the five checklists and challenger pass sequentially. `pm-evolve` carries `Read, Write, Grep, Glob, Bash, WebFetch, WebSearch, Skill` (no `Edit`, no subagent dispatch tool).
- Option B (Rejected): six separate agent files (`pm-evolve-outcome` through `pm-evolve-challenger`). Nearly doubles agent count (7 to 13), duplicates boilerplate, and adds zero benefit for the five hosts without agent mirrors.
- Option C (Rejected): skill-only without `pm-evolve.md`. Breaks `--with-agents` symmetry on Claude Code and ZCode for isolated Path (b) execution.

## L-RES-2: Deterministic Elevate-First Scoring Rubric Trade Study
status: active
source: run persistent-evolve-v080, L-RES-2, 2026-12-29
links: L-REQ-13, L-INT-8, L-DEC-3

Compared a repository-grounded integer scoring formula against telemetry-dependent frameworks (RICE and WSJF):
- Option A (Selected): `score = round((I * L * C * T) / E, 2)` with challenger-verified integers (`I` in `1..5`, `L` in `1..3`, `C` in `1..3`, `E` in `1..5`) and elevate-first track multiplier `T` (`[ENHANCE]=1.20`, `[CONNECT]=1.15`, `[NEW]=1.00`), 5-step deterministic tie-breakers, and four explicit priority tiers (`Now`, `Next`, `Later`, `Deferred/Killed`). Requires zero external analytics, prevents LLM guesswork, tests cleanly with stdlib Python, and still lets genuinely high-impact `[NEW]` items reach `Now` while explicitly carrying `scope_expansion: true`.
- Option B (Rejected): RICE (`Reach * Impact * Confidence / Effort`) or WSJF (`Cost of Delay / Job Size`). Requires user-volume or revenue telemetry absent from source repositories and fails to encode elevate-first preference over scope expansion.

## L-RES-3: Persistent Audit Storage and Read-Only Boundary Trade Study
status: active
source: run persistent-evolve-v080, L-RES-3, 2026-12-29
links: L-REQ-7, L-REQ-14, L-REQ-15, L-INT-9, L-DEC-4

Evaluated three persistence options for audit outputs and cross-round `EVO-n` tracking:
- Option A (Selected): gitignored `.persistent-mode/evolve/<slug>/` (`state.md`, `report.md`, dated archive `report-<YYYY-MM-DD>-r<N>.md`, `backlog.md`, and `lens-<name>.md`) plus an optional operator-passed `--out <path>` copy guarded against protected paths (`docs/lifecycle/`, `_bmad-output/planning-artifacts/`, `.ael/`, and ancestor/descendant prefixes). Preserves the read-only audit invariant, avoids dirtying `git status`, and stays excluded from inner `persistent-mode` confirmation fingerprints.
- Option B (Rejected): committing `docs/evolve/` by default. Breaks the read-only audit invariant, pollutes git working trees during exploratory audits, and competes with `docs/lifecycle/` and BMAD planning folders.
- Option C (Rejected): chat-only ephemeral output. Loses `EVO-n` state across session compaction and prevents resumable batch-approved recursive loops.
