<!-- Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE. -->
<!-- SPDX-License-Identifier: MPL-2.0 -->

# JGS Persistent Mode: Skill Index

Auto-generated from each skill's `SKILL.md` frontmatter. 11 skills and 8 optional subagents in this release.

Run `/persistent-mode` for the full 7-stage loop, `/persistent-evolve` for read-only capability audits and batch-approved recursive evolution, or invoke any stage skill directly.

The pack carries five cross-stage rules: fail-first witness (a new check must be seen to fail once on a named broken state, or carry a stated waiver), finding triage (accept, reject or defer each finding with checkable proof, reviewed again by the next independent round), progress-based stall with its different-fix rule (track the best open counts, stall after three rounds without improvement, and fix a returning finding a different way), read-only status (a status report that writes nothing, plus a closing green, yellow or red light and a Phase 0 echo), and resume reconciliation (record edits that an interrupted stage left unrecorded, without discarding work). Every stop also emits an unconditional Operator Journey Debrief (`Before -> After -> Why`, autonomous tradeoffs and deferred items, and strictly read-only "Try these 3 things" probes, with a `[STAGE 7 BYPASSED - PROVISIONAL]` fallback), `improve=N` runs direct intermediate circles tracked via `unconfirmed_circles` before one single final zero-edit confirmation pass, and `F-full` fingerprints anchor untracked coverage exclusions strictly to depth-1 real `<root>/coverage/` and `<root>/htmlcov/` directories.

The 8 stage and audit skills (`persistent-elicit` through `persistent-retro` plus `persistent-evolve`) also ship 13 bundled stage craft references under `skills/<skill>/references/*.md` (used automatically as zero-error baselines when the optional companion pack `jgsystemsconsulting/jgs-se-skills` or a repo `AGENTS.md` override is not installed), while `persistent-mode`, `persistent-feedback`, and `persistent-setup` stay reference-free.

## Skills

| Skill | Description |
|---|---|
| [`persistent-mode`](skills/persistent-mode/SKILL.md) | Use when the user asks for persistent mode, /persistent-mode, or wants a task repeated through Elicit, Research, Plan, Execute, Verify, Review, and Retro until zero CRITICAL and zero MAJOR issues remain. Not for trivial one-line edits, pure Q&A, or active GSD phases unless force is passed. |
| [`persistent-elicit`](skills/persistent-elicit/SKILL.md) | Use when running Stage 1 of persistent-mode, or when a task needs scoped acceptance criteria, constraints, and non-goals locked in elicit.md before research and planning. |
| [`persistent-research`](skills/persistent-research/SKILL.md) | Use when running Stage 2 of persistent-mode, or when a task needs grounded codebase and external research recorded in research.md before planning. |
| [`persistent-plan`](skills/persistent-plan/SKILL.md) | Use when running Stage 3 of persistent-mode, or when a task needs testable requirements, check commands, and an ordered task plan in plan.md before execution. |
| [`persistent-execute`](skills/persistent-execute/SKILL.md) | Use when running Stage 4 of persistent-mode, or when implementing tasks from plan.md and recording exact file changes in execution.md. |
| [`persistent-verify`](skills/persistent-verify/SKILL.md) | Use when running Stage 5 of persistent-mode, or when proving implementation meets plan.md requirements by running real tests, builds, and checks into verification.md. |
| [`persistent-review`](skills/persistent-review/SKILL.md) | Use when running Stage 6 (Review) of persistent-mode, or when running an independent severity-classified review that gates loop exit on zero CRITICAL and zero MAJOR issues. |
| [`persistent-retro`](skills/persistent-retro/SKILL.md) | Use when running Stage 7 (Retro) of persistent-mode, or when closing a review round by capturing verified lessons and assumption updates into retro.md for the next cycle and offering persistent-feedback on pack defects. |
| [`persistent-evolve`](skills/persistent-evolve/SKILL.md) | Use when auditing any software repository for capability improvements, producing a prioritized planning report and persistent EVO-n backlog, or running a batch-approved recursive evolution loop over operator-selected items. Not a bug sweep replacement; never mutates product code during audit or runs without explicit human EVO-n approval. |
| [`persistent-feedback`](skills/persistent-feedback/SKILL.md) | Use when the user asks to report a persistent-mode skill gap or bug, or when persistent-mode hits a pack defect that any user would encounter. Consent-gated; files no telemetry and strips workspace secrets. |
| [`persistent-setup`](skills/persistent-setup/SKILL.md) | Use when the user wants interactive guided setup to configure /persistent-mode or /persistent-evolve flags, pick a run profile, build a structured task brief, and either launch or copy the exact command. Strictly read-only before explicit launch confirmation. |

## Optional Subagents (`--with-agents`)

| Agent | Stage Skill | Purpose |
|---|---|---|
| [`pm-elicit`](agents/pm-elicit.md) | `persistent-elicit` | Stage 1 acceptance lock with AC-n numbering (`elicit.md`) |
| [`pm-research`](agents/pm-research.md) | `persistent-research` | Stage 2 codebase/external facts (`research.md`) |
| [`pm-plan`](agents/pm-plan.md) | `persistent-plan` | Stage 3 EARS requirements and matrix with AC Ref, Level, Oracle / Assertion (`plan.md`) |
| [`pm-execute`](agents/pm-execute.md) | `persistent-execute` | Stage 4 scoped task/fix implementation (`execution.md`) |
| [`pm-verify`](agents/pm-verify.md) | `persistent-verify` | Stage 5 check execution with AC Ref and Level carried from plan (`verification.md`) |
| [`pm-review`](agents/pm-review.md) | `persistent-review` | Stage 6 independent adversarial review with trace, level, and oracle checks (`review-log.md`) |
| [`pm-retro`](agents/pm-retro.md) | `persistent-retro` | Stage 7 round lessons and feedback check (`retro.md`) |
| [`pm-evolve`](agents/pm-evolve.md) | `persistent-evolve` | Read-only multi-lens capability audit, adversarial challenge, and planning-ready report generation (`report.md`, `backlog.md`) |
