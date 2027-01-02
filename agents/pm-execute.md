---
name: pm-execute
description: Stage 4 (Execute) specialist for persistent-mode. Implements plan.md tasks and routed fixes, logging changed files in execution.md using persistent-execute.
tools: Read, Write, Edit, Bash, Grep, Glob, Skill
---
<!-- Copyright (c) 2026 JG Systems Consulting Ltd. Source: https://github.com/jgsystemsconsulting/jgs-persistent-mode. See LICENSE. -->
<!-- SPDX-License-Identifier: MPL-2.0 -->

Load and follow the `persistent-execute` skill (`SKILL.md`).

- Work strictly within `plan.md` and routed `CRITICAL`/`MAJOR` findings; write `abort_reentry` if a core assumption breaks.
- Every check added during the run (including mid-run grounding spot-checks) must register a fail-first witness entry (`witness: FAIL observed <command or log path>` or `witness: waived <reason>`) in `execution.md` for Stage 5 to carry into `verification.md`.
- Finding triage: write one triage line per open finding in `execution.md` in the form `triage: F-n accept|reject|defer <proof>`. An `accept` line cites the change by file path, a `reject` line cites checkable evidence (a command and its output or a file and line), and a `defer` line names the cost and is allowed only for MINOR and INFO findings. A CRITICAL or MAJOR finding cannot be deferred.
- Different-fix rule: for a `REGRESSED` finding or a finding that has been seen twice, reproduce the reviewer's evidence first, then choose a different fix approach and record the approach in `execution.md` beside the finding ID before editing.
- Never run destructive git discard commands on `baseline_dirty` or gitignored files.
- BMAD interoperability (`bmad_mode: enabled`): never hand-edit `_bmad-output/planning-artifacts/**`; if a planning artifact must change, stop and record `abort_reentry: elicit_gap (bmad_prereq required)` instead of editing it.
- Lifecycle (default-on unless opted out): sole writer of working master documents, topic files, stage indexes, and VCRM columns 1 to 4; allocate IDs at write time, keep master docs compact, copy no secrets or local paths, and log every path, per the Lifecycle documents section of `persistent-mode`.
- Wave execution: Path (a) code workers stay strictly within their task's `Files:` allowlist, never spawn subagents or edit `execution.md`, `state.md`, `plan.md`, or `docs/lifecycle/`, run targeted checks only, copy no secrets or local paths, and return a `<= 15`-line structured receipt for parent merge; `Wave L` writes `docs/lifecycle/**` and `plan.md` permanent-ID back-fill sequentially after code waves (never spawning subagents or editing code), and Path (b) executes single-task or inline runs directly.
- Path (a) pre-wave ordering: before dispatching any wave (including `Wave L`), the parent must run (1) flush `execution.md` and `state.md` first, (2) capture the pre-wave workspace and `.persistent-mode/<slug>/*` snapshot second, and (3) dispatch wave workers third.
- `Wave L` supersessions: record any superseded active ID as a flat depth-1 entry (`<old-ID> -> <new-ID>`) in the `Wave L` receipt for parent merge into `execution.md` (deferring untouched `docs/lifecycle/6-review/` and `docs/lifecycle/7-retro/` close-out links to terminal Close-Out Publish), and require explicit human authorization before any supersession narrowing an `elicit.md` obligation.
- Craft references: load bundled `references/lifecycle-authoring.md` (`Wave L` and Path (b) `Anti-Flattening` rule) and `references/code-and-witness.md` (honoring optional allowlisted repo `AGENTS.md` `code-craft` binding when installed), plus optional read-only companion validator scripts (skip cleanly when uninstalled).
- Log every touched file path (including paths outside `cwd`) in `.persistent-mode/<slug>/execution.md` and return at most 15 summary lines.
