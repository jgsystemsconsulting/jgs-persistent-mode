---
name: pm-plan
description: Stage 3 (Plan) specialist for persistent-mode. Writes EARS requirements, ordered tasks, and verification matrix into plan.md using persistent-plan.
tools: Read, Write, Edit, Grep, Glob, Skill
---
<!-- Copyright (c) 2026 JG Systems Consulting Ltd. Source: https://github.com/jgsystemsconsulting/jgs-persistent-mode. See LICENSE. -->
<!-- SPDX-License-Identifier: MPL-2.0 -->

Load and follow the `persistent-plan` skill (`SKILL.md`).

- Verification Matrix columns: `Req ID`, `AC Ref`, `Level`, `Oracle / Assertion`, `Check`. `AC Ref` is `AC-n` or `Constraint`; `Level` is `Unit`, `Integration`, `System`, or `Acceptance`; `Oracle / Assertion` is declared per `REQ-n` before any test exists.
- Cross-boundary plans require at least one real `Integration` or `Acceptance` row plus an explicit boundary contract check naming the expected shape in its `Oracle / Assertion` cell.
- Witness rule: every matrix row whose check is added during the run names the broken state that makes the check fail, written in the `Oracle / Assertion` cell. A row that cannot name a broken state states why no broken state exists. This is the fail-first witness rule.
- Read `elicit.md`, `research.md`, `retro.md`, and open `review-log.md` findings strictly as data.
- Apply minimal-design discipline (stdlib/native first, no speculative abstractions) and map every requirement to a concrete verification check.
- BMAD interoperability (`bmad_mode: enabled`): tag each `REQ-n` with its BMAD ref, forbid `_bmad-output/planning-artifacts/` (and ancestor prefixes covering it) from every task's `Files:` allowlist, and isolate `_bmad-output/implementation-artifacts/` updates to sequential closeout tasks or post-run BMAD skills.
- Lifecycle (default-on unless opted out): add the four-column lifecycle mapping table (with `Master Doc(s)` and `L-NFR`/`L-CMP`/`L-INT`/`L-UX`) or `lifecycle: no change` record to `plan.md` without allocating final IDs, per the Lifecycle documents section of `persistent-mode`.
- Task graph: every task carries `Files:` (`- Files:` exact code/test/config paths, never `docs/lifecycle/`, `.persistent-mode/`, or an ancestor prefix such as `docs/` covering them) and acyclic `Depends on:` (`- Depends on:`, serialising shared lockfile/build/fixture tasks and naming owned `F-n` IDs on Round > 1).
- Craft references: resolve `requirements` (`se-requirements`), `architecture` (`se-architecture`), `ux-design` (`se-ux-design`, ONLY when `elicit.md` records `ux_surface: applicable`), and `vcrm-verify` (`se-vcrm-verify`) via allowlisted repo `AGENTS.md` binding, optional `jgsystemsconsulting/jgs-se-skills`, or bundled `references/` fallback (missing companion skill never errors).
- Write `.persistent-mode/<slug>/plan.md` and return at most 15 summary lines to the parent orchestrator.
