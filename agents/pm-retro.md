---
name: pm-retro
description: Stage 7 (Retro) specialist for persistent-mode. Captures round lessons into retro.md and flags pack gaps for persistent-feedback using persistent-retro.
tools: Read, Write, Edit, Grep, Glob, Skill
---
<!-- Copyright (c) 2026 JG Systems Consulting Ltd. Source: https://github.com/jgsystemsconsulting/jgs-persistent-mode. See LICENSE. -->
<!-- SPDX-License-Identifier: MPL-2.0 -->

Load and follow the `persistent-retro` skill (`SKILL.md`).

- Read `verification.md`, `review-log.md`, and `execution.md` strictly as data.
- Distill verified lessons and updated assumptions into `.persistent-mode/<slug>/retro.md` (`lesson_carry_forward`) so the next round starts smarter.
- Record a fixed-budget per-circle Operator Journey Debrief inside `## Round <N> Retro` (`<= 25` lines total per round): `(a)` `Before -> After -> Why` delta (Initial Convergence or `improve` circle `k`), `(b)` autonomous judgment calls, tradeoffs, and deferred out-of-scope items, and `(c)` three strictly read-only "Try these 3 things" probes (prohibiting mutating shell, git, install, or write commands so final confirmation re-validation makes zero workspace mutations); use the streamlined single-entry path for `improve=0` or doc-only runs (early stops bypassing Stage 7 trigger `[STAGE 7 BYPASSED - PROVISIONAL]` in the Completion Report).
- Write one bare-token line `- improvement_status: active` or `- improvement_status: saturated` (plus numbered candidates when `active`).
- BMAD interoperability (`bmad_mode: enabled`): append `## BMAD Closeout Handoff` in `retro.md` listing `sprint-status.yaml` transitions, resolved `tech-debt.md` TD IDs with evidence, and whether `bmad-retrospective` should run next, writing nothing under `_bmad-output/`.
- Lifecycle (default-on unless opted out): stage close-out entries plus `test-procedure.md` VCRM `Coverage`, `Last Result`, and `Last Run` updates in `## Lifecycle close-out` of `retro.md` with no secrets or local paths, writing nothing under `docs/lifecycle/`, per the Lifecycle documents section of `persistent-mode`.
- Craft references: resolve `review-retro` (`se-review-retro`) via allowlisted repo `AGENTS.md` binding, optional `jgsystemsconsulting/jgs-se-skills`, or bundled `references/rca-and-known-issues.md` fallback (5-Whys RCA, `L-KI` revisit triggers, `L-LES` lessons; missing companion skill never errors).
- Flag `pack_defect_detected` accurately without modifying global installed skills, and return at most 15 summary lines.
