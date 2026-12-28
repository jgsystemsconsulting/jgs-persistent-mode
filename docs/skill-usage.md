<!-- Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE. -->
<!-- SPDX-License-Identifier: MPL-2.0 -->

# Usage Guide: jgs-persistent-mode

`jgs-persistent-mode` drives non-trivial engineering work through a 7-stage full circle until an independent review round finds zero `CRITICAL` and zero `MAJOR` issues.

## Prerequisites

- An agentskills.io-compatible coding agent (Claude Code, ZCode, Codex CLI, OpenClaw, Copilot CLI, Gemini CLI, or Cursor).
- Python 3.9+ for `install.py` and `scripts/check_release.py`.
- Installed skills under your agent's skill directory (`python install.py`, optionally adding `--with-agents` for Claude Code or `--agent zcode --with-agents` for ZCode stage subagents).

## Startup Mode and Compaction Checkpoints

- **Execution mode (`[subagent | inline]`):** at startup, `persistent-mode` asks whether to run each stage via a dedicated stage subagent (`subagent`, recommended to isolate per-stage work from parent context) or inside the current session (`inline`). Stages 1-5 and 7 reuse active stage handles across rounds (`stage_agents` in `state.md`) with static-first prompts and continuation updates carrying `retro.md`, open `F-n` IDs, and every rewritten round artifact (always `plan.md` when Stage 3 ran, while self-edits to pack skills/agents invalidate affected handles), and apply bounded tier escalation (`escalated_tiers`, max 1 step per stage). Stage 6 (`persistent-review`) always spawns fresh independent reviewers (2+ parallel lenses merged by the parent, or an isolated `pm-review` subagent running all 3 lenses with `review_mode_note: single stage subagent`).
- **Live progress banners:** every stage transition prints `[Round R/M | Stage S/7 (<Name>) | Mode: <subagent|inline> | Open: C crit / M maj | Next: <next>]`.
- **Context-compaction discipline:** `state.md` and stage markdown files flush to `.persistent-mode/<slug>/` before and after every stage, subagents return at most 15 summary lines instead of raw logs, and resumed runs re-read `state.md`, `elicit.md`, `research.md`, `plan.md`, `execution.md`, `verification.md`, `review-log.md`, and `retro.md` strictly as data before acting.
- **Read-only status, echo and resume:** passing `status` as the first argument runs the read-only status rule, printing at most six lines covering stage, done, next, open risks and what waits on the user, and writing nothing. A fresh start prints one capped echo of the parsed arguments and the defaults before the first stage runs. A resumed run applies the resume reconciliation rule: edits that an interrupted stage left unrecorded are listed in execution.md, a fresh confirmation pass is required, and no work is discarded. The final report ends with a closing green, yellow or red light. The closing light word is written in lower case, and red takes precedence over yellow over green.

## Loop Flow (7-Stage Circle)

1. **Elicit (`persistent-elicit`)** locks goal, acceptance criteria numbered AC-1, AC-2, ..., constraints, and non-goals into `.persistent-mode/<slug>/elicit.md` (fast-skips user prompts on Round > 1 unless `elicit_gap` or scope drift occurred).
2. **Research (`persistent-research`)** writes verified codebase facts, exact file references, external doc findings, and `retro.md` carry-forward constraints into `.persistent-mode/<slug>/research.md`.
3. **Plan (`persistent-plan`)** writes objective, numbered requirements (EARS form 3), ordered tasks, and a verification matrix with AC Ref (AC-n or Constraint), Level (Unit, Integration, System, Acceptance), and a pre-declared Oracle / Assertion per requirement into `.persistent-mode/<slug>/plan.md`. Cross-boundary plans require at least one real Integration or Acceptance row plus an explicit boundary contract check. Under the fail-first witness rule, a row whose check is added during the run also names the broken state that makes the check fail.
4. **Execute (`persistent-execute`)** implements planned tasks and routed `CRITICAL`/`MAJOR` fixes within scope, adds runnable checks, and logs all touched files (including external paths) in `.persistent-mode/<slug>/execution.md`. Under the finding triage rule, each open finding gets one triage line (accept, reject or defer) with checkable proof, and a CRITICAL or MAJOR finding is never deferred. Under the different-fix rule inside the progress-based stall rule, a regressed or repeated finding is reproduced from the reviewer evidence and then fixed a different way, with the approach recorded in execution.md.
5. **Verify (`persistent-verify`)** runs every declared check in the verification matrix freshly on the current worktree (never skipped by delta continuation, including on confirmation passes) and records exit codes and raw evidence in `.persistent-mode/<slug>/verification.md`. The verification table carries AC Ref and Level copied verbatim from the plan (Req ID, AC Ref, Level, Check, Status, Evidence), and PASS requires the observed result to match the Stage 3 Oracle / Assertion. A check that was added during the run must also show one observed fail on the broken state named in the plan, recorded as a witness entry in the evidence column, or a stated waiver.
6. **Review (`persistent-review`)** dispatches independent lenses on the worktree and `verification.md`, tags every `CRITICAL` or `MAJOR` finding with its root cause (`elicit_gap`, `research_gap`, `plan_flaw`, `impl_bug`, or `verify_gap`), and updates `.persistent-mode/<slug>/review-log.md`. Review also runs bidirectional AC-n to REQ-n trace checks, level coverage checks, and oracle honor checks, flagging orphans and mocked-only cross-boundary verification with the existing root causes. A new check with no witness entry and no waiver is an oracle-honor finding, and a finding that Stage 4 rejected stays open and counted until the next independent round drops it.
7. **Retro (`persistent-retro`)** captures verified lessons and updated assumptions into `.persistent-mode/<slug>/retro.md` feeding Stage 1/2 on the next round, and flags pack defects for optional `/persistent-feedback`.

## Re-entry, Confirmation Pass, and Caps

- **Plan-circle re-entry (default):** when `CRITICAL` or `MAJOR` issues exist, the next round re-enters at `Plan` feeding current output plus `retro.md` back into `persistent-plan` (`elicit_gap -> Elicit`, `research_gap -> Research`, everything else -> `Plan`; legacy `triage-routed` accepted as an alias).
- **Strict full mode (`strict-full`):** restarts every failing round at Stage 1 (`Elicit`).
- **Confirmation pass & Retro improvement gate:** once a round reports zero `CRITICAL` and zero `MAJOR` findings from an independent review (verified via both parent `review_dispatch` in `state.md` and `review-log.md`), the orchestrator computes a multi-root content-hashed `confirmation_fingerprint` and runs one read-only confirmation round (`Verify -> Review -> Retro`) with zero edits allowed. On clean confirmation, `improve=N` reads `improvement_status` from the current `## Round <N> Retro` block (failing closed to `BLOCKED` if missing or malformed) and checks the `round >= max_rounds` cap gate first before starting another `Plan -> Retro` improvement circle (`active`), asking to finish `DONE` vs continue, or marking `status: DONE` (`saturated`).
- **Cap and stall gate:** default `max_rounds = 5` (override with `max-rounds=N`). If the cap is reached or the same blocking finding signature repeats twice after initial detection, status flips to `BLOCKED` and the user decides whether to extend, accept known issues, or abort. The progress-based stall rule adds a second trigger: state.md tracks the best open pair seen so far and the rounds since that pair last improved, and the gate fires when three rounds pass without an improvement, even where the finding signature kept changing. A round with zero open CRITICAL and zero open MAJOR findings resets that counter.

## Lifecycle documents

Lifecycle documents under `docs/lifecycle/` are enabled by default per baselined repository root. To opt out for one run, pass `no-lifecycle` (`/persistent-mode no-lifecycle ...`); to opt a repository root out persistently, place `docs/lifecycle/.disabled` (an empty file or a one-line reason). Deleting `docs/lifecycle/index.md` no longer opts a repository out, because the next substantive run recreates it. A small task in an enabled repository may also record one line in `plan.md` (for example `lifecycle: no change (typo fix, no behaviour change)`); on a fresh repository where `docs/lifecycle/` does not exist yet, that record creates zero files (no folder, no `index.md`, and no master document), stages no close-out payload, and publishes nothing.

Enabled roots use a hybrid layout: five compact top-level master documents (`prd.md`, `research.md`, `architecture.md`, conditional `ux.md`, and `test-procedure.md` carrying a 7-column Master VCRM) above seven indexed stage trees (`1-elicit/` to `7-retro/`) of small topic files split at 300 lines or 15 entries. Each master document targets `<= 200` lines and stays link-only without copying topic entry bodies. Entries carry permanent IDs across 14 namespaces (`L-UC`, `L-ACT`, `L-SCP`, `L-RES`, `L-REQ`, `L-NFR`, `L-CMP`, `L-INT`, `L-DEC`, `L-UX`, `L-IMP`, `L-TST`, `L-KI`, `L-LES`), allocated per namespace from the stage index and never reused; a meaning change supersedes the old entry, and a closed entry is retired with a one-line reason. Stage 1 records `ux_surface: applicable` or `ux_surface: absent (<reason>)` in `elicit.md`: when absent and `ux.md` does not exist, Stage 4 creates neither `ux.md` nor `3-plan/ux/` and `docs/lifecycle/index.md` records `ux: absent (<reason>)`; when applicable, Stage 4 lazily creates `ux.md` and `3-plan/ux/` topics and replaces any `ux: absent` line with the link to `ux.md`; once `ux.md` exists, later backend-only or CLI-only runs leave it untouched and preserve its link.

Before planning, Stage 1 and Stage 2 read `docs/lifecycle/index.md`, at most 3 master documents, at most 3 stage indexes, and at most 5 topic files per enabled root, recording `lifecycle_read` in `research.md` with explicit budget counts (`M/3 master, I/3 index, T/5 topic`) and listing unread docs as `not read`. Whole-folder listings and recursive searches under `docs/lifecycle/` are forbidden; widening beyond the cap requires named extra paths in `research.md` and approval in Stage 1 or Stage 3. Research checks affected entries for drift against the code, and Stage 6 audits `lifecycle_read` counts against the budget and flags unapproved breaches or whole-folder scans.

Stage 4 is the sole writer of working lifecycle content (top index, master documents, Master VCRM columns 1 to 4 with `- | pending | -` initial close-out cells, and stage 1 to 5 strategy and procedure topic files). Coverage (`5-verify/coverage/`), known issues (`6-review/`), lessons (`7-retro/`), and payload-named Master VCRM `Coverage`, `Last Result`, and `Last Run` cell updates in existing `test-procedure.md` are staged in `retro.md` and published only after the final gate decision, verified by gate manifests and gate copies (leaving `prd.md`, `research.md`, `architecture.md`, `ux.md`, and VCRM columns 1 to 4 byte-equal at publish) so unreviewed text cannot slip into committed docs. Only one writer operates per repository root: a concurrent enabled run defers by default, or takes over by recorded handover when the user picks abandoned. Where `docs/project/` exists, lifecycle entries cite its IDs without copying or writing there.

## Running Stages Standalone

Each stage skill works on its own when you only need one step:

- `/persistent-elicit <task>`
- `/persistent-research <topic>`
- `/persistent-plan <topic>`
- `/persistent-execute <plan path>`
- `/persistent-verify <plan path>`
- `/persistent-review <target>`
- `/persistent-retro <slug>`

## Reporting Pack Gaps

If a `persistent-*` skill itself blocks an outcome across repositories, run `/persistent-feedback` to draft a sanitized issue with an explicit user confirmation step before anything is posted.
