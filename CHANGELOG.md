<!-- Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE. -->
<!-- SPDX-License-Identifier: MPL-2.0 -->

# Changelog

All notable changes to jgs-persistent-mode will be documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project
uses [Semantic Versioning](https://semver.org/).

## [Unreleased]

## [0.7.0] - 2026-12-28

### Added
- **BMAD interoperability mode (`skills/persistent-mode/SKILL.md`):** Phase 0 detects BMAD-governed repositories (`_bmad/` and `_bmad-output/planning-artifacts/` present, unless `[no-bmad]` is passed), records `bmad_mode: enabled`, `bmad_prereq`, and `bmad_closeout` in `state.md`, and echoes `bmad_mode` in the Phase 0 summary.
- **Automatic shadow lifecycle suppression:** on BMAD-governed roots, `docs/lifecycle/` is disabled by default (`lifecycle: disabled (bmad-managed)`) unless `[with-lifecycle]` is explicitly passed, preventing competing PRDs or architecture docs alongside `_bmad-output/planning-artifacts/`.
- **Planning-artifact write boundary & prerequisite gate:** `_bmad-output/planning-artifacts/` (including ancestor prefixes covering it) is forbidden from Stage 4 code worker `Files:` allowlists, flagged by post-wave `stray_edit` and Stage 5 `BMAD Boundary Check`, and classified `CRITICAL` (`plan_flaw`) in Stage 6. When Stage 1 identifies a required planning-artifact change (`bmad_prereq: <skill> (<delta>)`), the loop pauses (`blocked_by: bmad_prereq`) before Stage 4 so the owning BMAD skill runs in a fresh context.
- **Stage 1-7 and `pm-*` BMAD handoffs:** all seven stage skills and `agents/pm-*.md` mirrors now read BMAD planning context read-only, check `_bmad/_config/bmad-help.csv` for canonical skills over deprecated shims, enforce BMAD trace refs, and emit a `## BMAD Closeout Handoff` block in `retro.md` for `sprint-status.yaml`, `tech-debt.md`, and `bmad-retrospective`.
- **Fixture suite (`tests/test_bmad_interop_fixtures.py`):** deterministic unit tests covering BMAD detection, lifecycle suppression, forbidden planning-artifact path matching, prerequisite gate blocking, and skill/agent contract parity.

## [0.6.0] - 2026-12-28

### Added
- **Path (a) wave-parallel Stage 4 execution (`skills/persistent-mode/SKILL.md`):** in `subagent` mode on dispatch-capable hosts with two or more tasks in `plan.md`, the parent orchestrator builds a deterministic task graph, packs independent tasks with disjoint normalised `Files:` allowlists into parallel waves, runs dependent or file-overlapping tasks in sequential waves, and dispatches one fresh, dispatch-free `pm-execute` worker per task returning a structured receipt (`<= 15` lines) for parent merge into `execution.md`.
- **`[max-parallel=N]` flag (integer `1..6`, default `3`):** controls maximum concurrent workers per wave in `persistent-mode` and is echoed in Phase 0; `max-parallel=1` forces strictly sequential per-task subagents.
- **Task-graph metadata in `plan.md` (`skills/persistent-plan/SKILL.md`):** mandatory `- Files:` allowlist (rejecting empty lists, `docs/lifecycle/`, `.persistent-mode/`, and ancestor prefixes covering them) and acyclic `- Depends on:` edges per task, serialising tasks that share mutable lockfile, build, migration, or test-port state.
- **Post-wave stray-edit and wave-collision guard:** pre-wave and post-wave snapshots compare dirty/untracked paths and per-path content digests (plus `.persistent-mode/<slug>/*` digests), flagging out-of-allowlist edits (`stray_edit: <path> (wave W)`) or multi-worker overlaps (`wave_collision: <path> (wave W)`) with `abort_reentry: plan_flaw`.
- **Drain-on-abort and stall fallback policy:** on `abort_reentry`, `stray_edit`, or `wave_collision`, in-flight sibling workers drain cleanly before halting later waves, merging every receipt, and re-entering via the highest-upstream priority (`elicit_gap` > `research_gap` > `plan_flaw`); stalled workers fall back sequentially (`fallback=wave-<W>-sequential`).
- **Final sequential Lifecycle wave (`Wave L`):** appends one size-1 sequential lifecycle worker after all code waves pass to author `docs/lifecycle/**` and back-fill permanent IDs into `plan.md` from merged `execution.md` under its own post-wave stray-edit guard; skipped when lifecycle is disabled (`no-lifecycle` / `.disabled`), deferred, or `lifecycle: no change`.
- **Wave execution checkpointing in `state.md`:** adds `execute_dispatch` and `execute_completed_tasks` (defaulting to `none` on older state files) to support clean between-wave compaction/resume while re-running interrupted mid-wave work sequentially after resume reconciliation.
- **Wave fixture and contract test suite (`tests/test_wave_execute_fixtures.py`):** deterministic simulations covering DAG validation, normalised path and prefix overlap splitting, `max-parallel` packing, stray-edit and collision detection, drain-on-abort priority, between-wave vs mid-wave resume coherence, `Wave L` gating, and skill/agent contract assertions.

### Changed
- **Path (b) automatic single-worker fallback (`skills/persistent-mode/SKILL.md`, `skills/persistent-execute/SKILL.md`):** single-task plans, lifecycle-only plans, `inline` mode, and Tier 2 (non-dispatch) hosts automatically take single-worker sequential execution with zero wave overhead; `stage_agents` caches `Execute` only on Path (b) runs, while Path (a) always spawns fresh per-task workers and applies self-edit invalidation across waves.
- **Stage 6 wave cleanliness and dependency audit (`skills/persistent-review/SKILL.md`):** Path (a) reviews check `plan.md` task metadata for forbidden paths or missing `Depends on:` edges that caused integration defects, and verify merged `execution.md` waves for unaddressed `stray_edit`/`wave_collision` lines or open `F-n` findings missing a `triage:` line.
- **Stage subagent mirrors (`agents/pm-plan.md`, `agents/pm-execute.md`, `agents/pm-review.md`):** aligned with the v0.6.0 task-graph, Path (a) worker allowlist and `Wave L` boundaries, and wave cleanliness audit while keeping `pm-execute` strictly dispatch-free.
- **User documentation (`README.md`, `docs/skill-usage.md`, `docs/index.html`):** documented Path (a) wave scheduling, `[max-parallel=N]` (including `max-parallel=1`), Path (b) automatic fallback, and noted that `docs/paper/v-lifecycle-rationale.pdf` currently describes v0.5.0 until refreshed.

## [0.5.0] - 2026-12-28

### Changed
- **Default-on lifecycle documents (supersedes v0.4.0 opt-in):** fresh runs now enable lifecycle documents under `docs/lifecycle/` by default per baselined repository root. Opt out per run by passing `no-lifecycle` (`/persistent-mode no-lifecycle ...`), or persistently per root by placing `docs/lifecycle/.disabled` (empty file or one-line reason). Deleting `docs/lifecycle/index.md` no longer opts a repository out; the next substantive run recreates it. Resuming a pre-v0.5.0 `state.md` without a `lifecycle:` field stays disabled unless `elicit.md` recorded a prior enabling criterion.
- Fresh-repository `no lifecycle change` zero-file rule: a small task in an enabled repository without `docs/lifecycle/` may record `lifecycle: no change (<reason>)` in `plan.md`, creating zero lifecycle files, staging no close-out payload, and closing with `lifecycle_published: none`.
- Read budget expanded to `docs/lifecycle/index.md`, at most 3 master documents, at most 3 stage indexes, and at most 5 topic files per enabled root (`M/3 master, I/3 index, T/5 topic`), banning whole-folder listings and recursive searches under `docs/lifecycle/`.
- `plan.md` lifecycle mapping table gains a `Master Doc(s)` column (`Run-local ID | Permanent ID or topic | Master Doc(s) | Action`), and all seven `pm-*` stage agent mirrors align with the default-on master-document rules.
- Rationale paper (`docs/paper/v-lifecycle-rationale.pdf` / `.tex`, `fig-lifecycle-docs.tex`, `fig-state-machine.tex`), lifecycle diagram (`docs/images/lifecycle-documents-diagram.png` and HTML source under `docs/images/src/`), landing page (`docs/index.html`), and `.ael/system.k` updated for v0.5.0 default-on hybrid lifecycle master documents.

### Added
- Five compact top-level master documents under `docs/lifecycle/` (`prd.md`, `research.md`, `architecture.md`, conditional `ux.md`, and `test-procedure.md`) above the seven indexed stage trees (`1-elicit/` to `7-retro/`), each targeting `<= 200` lines and staying link-only without copying topic entry bodies.
- Four permanent ID namespaces (`L-NFR`, `L-CMP`, `L-INT`, and conditional `L-UX`) bringing the total to 14 namespaces allocated monotonically per stage index without reuse, with legacy `3-plan/architecture/<topic>.md` files remaining valid without forced relocation.
- Conditional UX invariant: Stage 1 records `ux_surface: applicable` or `ux_surface: absent (<reason>)` in `elicit.md`; non-UI repositories record `ux: absent (<reason>)` in `docs/lifecycle/index.md` without creating `ux.md` or `3-plan/ux/`, while existing `ux.md` files stay intact across later backend-only or CLI-only runs.
- Master VCRM in `docs/lifecycle/test-procedure.md` (`Req / UC / NFR ID | V-Level | L-TST ID | Procedure | Coverage | Last Result | Last Run`): Stage 4 authors columns 1 to 4 with `- | pending | -` initial close-out cells, and close-out publish updates only `Coverage`, `Last Result`, and `Last Run` cells on payload-named `L-TST` rows under `gate-copies/test-procedure.md` byte-equality protection (`prd.md`, `research.md`, `architecture.md`, and `ux.md` remain forbidden at publish).
- Stage 6 `lifecycle_read` cap audit verifying `research.md` read counts against `M/3 master, I/3 index, T/5 topic` and flagging unapproved cap breaches or whole-folder scans.
- Fixture simulation tests in `tests/test_lifecycle_fixtures.py` covering new namespaces, master-document and conditional UX invariants, Master VCRM checks, gate-copy publish tampering guards, and skill/agent contract checks.

## [0.4.0] - 2026-12-22
### Added
- Opt-in lifecycle documents under `docs/lifecycle/`: one indexed set per stage (use cases, research facts, requirements, decisions, implementation map, test procedures, known issues, lessons) with permanent `L-` IDs, lazy creation and topic files split at 300 lines or 15 entries. A repository opts in by creating `docs/lifecycle/index.md`, or by asking a run to enable lifecycle documents (recorded as an acceptance criterion); without opt-in, behaviour is unchanged from 0.3.0.
- Read budget at run start (top index, at most 3 stage indexes, at most 5 topic files), a Research drift check quoting the document line and the code evidence per difference, a `plan.md` lifecycle mapping table, a Verify index check, and a staged close-out payload in `retro.md` published after the terminal gate decision under gate manifest and gate copy comparison. The Confirmation Fingerprint Rule gains no exclusion, and DONE is set only after publish verification passes.
- Single lifecycle writer per repository root: a concurrent enabled run defers by default, or takes over by recorded handover when the user picks abandoned.
### Fixed
- `scripts/sync_version.py` stamps the rebuilt landing page again. Its patterns still described the page as it was before 0.3.0, so every version bump was refused. The CI version check in `.github/workflows/validate.yml` had the same stale patterns and failed on `main`.

## [0.3.0] - 2026-12-19

Initial public release of `jgs-persistent-mode` under the Mozilla Public License 2.0 (MPL-2.0).

### Added
- Nine portable agent skills (`persistent-mode`, `persistent-elicit`, `persistent-research`, `persistent-plan`, `persistent-execute`, `persistent-verify`, `persistent-review`, `persistent-retro`, and `persistent-feedback`) implementing the 7-stage `Elicit -> Research -> Plan -> Execute -> Verify -> Review -> Retro` engineering loop.
- Seven optional stage subagents (`pm-elicit` through `pm-retro`) under `agents/`.
- Cross-platform installer (`install.py`, `install.sh`, `install.ps1`) supporting Claude Code, ZCode, OpenClaw, GitHub Copilot CLI, OpenAI Codex CLI, Gemini CLI, and Cursor, with `--dry-run`, `--force`, `--with-agents`, and `--uninstall`.
- Plugin and extension manifests (`.claude-plugin/`, `.cursor-plugin/`, `.agents/plugins/`, `gemini-extension.json`).
- Traceability and loop-hardening rules: `AC-n` to `REQ-n` verification matrix with V levels and pre-declared oracles, fail-first witness checks, finding triage, progress-based stall gating, read-only status lights, resume reconciliation, and blocked-run fingerprint checks.
- Companion documentation, landing page (`docs/`), and ISO 15288 V-lifecycle rationale paper (`docs/paper/`).
- Licensing and governance files: `LICENSE` (MPL-2.0), `TRADEMARKS.md`, `COPYRIGHT`, `NOTICE`, `CONTRIBUTING.md` (with DCO `Signed-off-by:`), `CODE_OF_CONDUCT.md`, `SECURITY.md`, and `CITATION.cff`.
- Automated release checks (`scripts/check_release.py`, `scripts/sync_version.py`, `.github/workflows/validate.yml`, `.ael/` specification, and `tests/`).
