<!-- Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE. -->
<!-- SPDX-License-Identifier: MPL-2.0 -->

# Prompting Guide: jgs-persistent-mode

Copy a template below, replace the `<angle-bracket>` placeholders, and send it to your coding agent. Prefer interactive setup in chat? Run `/persistent-mode` with no arguments, `/persistent-mode setup`, or `/persistent-setup` to pick flags and build a prompt before launching. For full stage contracts and internal safety rules, read [docs/skill-usage.md](skill-usage.md). For install paths across all seven hosts, read [docs/other-agents.md](other-agents.md).

## Pick Your Command

| Goal | Command |
|---|---|
| Configure flags and build a prompt interactively | `/persistent-mode` (no args), `/persistent-mode setup`, or `/persistent-setup` |
| Build a feature or fix a bug until review is clean | `/persistent-mode subagent <task>` |
| Build a task and run extra polish passes after a clean review | `/persistent-mode subagent improve=2 max-rounds=6 <task>` |
| Audit a repo for capability upgrades without editing code | `/persistent-mode evolve --focus <area>` |
| Audit a repo, pick exact `EVO-n` items, and build them in order | `/persistent-mode recursive --focus <area>` |
| Check progress of running or blocked tasks without writing files | `/persistent-mode status [slug\|all]` |
| Run one stage on its own | `/persistent-elicit`, `/persistent-research`, `/persistent-plan`, `/persistent-execute`, `/persistent-verify`, `/persistent-review`, `/persistent-retro` |

## Copy-Paste Prompt Templates

### 1. Standard feature or bugfix

Give Stage 1 the goal, in-scope files, acceptance criteria, non-goals, and check command upfront. That cuts Q&A rounds and gives Stage 4 cleaner parallel `Files:` waves.

```text
/persistent-mode subagent <Short task title>

Goal: <One sentence describing the outcome>
Scope: <Exact directories, modules, or files in scope>
Acceptance criteria:
- <Observable behaviour or contract 1>
- <Observable behaviour or contract 2>
Constraints and non-goals:
- <Hard constraint, compatibility rule, or what to leave untouched>
Checks:
- <Exact test, lint, or build command that must pass>
```

### 2. Iterative polish on one task (`improve=N`)

Use `improve=N` when you want automatic direct intermediate `Plan -> Retro` refinement circles after a clean independent review, followed by one single final zero-edit confirmation pass before `DONE`. Size `max-rounds` to at least `improve + 2` minimum clean rounds (`improve + 4` recommended when `improve > 0`) to cover the initial build, each polish circle, and the final confirmation pass.

```text
/persistent-mode subagent improve=2 max-rounds=6 <Short task title>

Goal: <What to build and what quality bar to raise on polish passes>
Scope: <Directories or files in scope>
Acceptance criteria:
- <Core requirement 1>
- <Core requirement 2>
Polish focus for improve passes:
- <Specific edge cases, ergonomics, or test depth to improve if still active>
Checks:
- <Test and build command>
```

### 3. High-risk refactor or migration (`strict-full`, sequential workers)

Force Stage 1 re-entry on any failing round (`strict-full`), disable parallel Stage 4 workers (`max-parallel=1`), and give yourself extra round headroom (`max-rounds=7`).

```text
/persistent-mode subagent strict-full max-parallel=1 max-rounds=7 <Migration or refactor title>

Goal: <Exact migration target and compatibility boundary>
Scope: <Affected modules, schemas, or configs>
Constraints:
- <Zero data loss, rollback requirement, or wire-format lock>
Non-goals:
- <Out-of-scope refactors to skip>
Checks:
- <Unit, integration, and migration test commands>
```

### 4. Parallel multi-module build (`max-parallel=N`)

Raise `max-parallel` (up to `6`, default `3`) when a feature touches several independent files or modules with disjoint edits.

```text
/persistent-mode subagent max-parallel=4 max-rounds=6 <Multi-module feature title>

Goal: <Feature summary>
Modules in scope:
- <path/to/module-a>: <responsibility>
- <path/to/module-b>: <responsibility>
- <path/to/tests>: <integration and unit tests>
Acceptance criteria:
- <End-to-end behaviour across modules>
Checks:
- <Full test suite command>
```

### 5. Quick task without lifecycle docs (`no-lifecycle`)

Skip `docs/lifecycle/` reads, writes, and close-out publish for a one-off task or throwaway branch. Use `inline` if your host has no subagent dispatch or you want Stages 1 to 5 and 7 in the main session.

```text
/persistent-mode subagent no-lifecycle max-rounds=4 <Small task title>

Goal: <Concrete fix or small feature>
Scope: <Exact file paths>
Checks:
- <Targeted test command>
```

### 6. Read-only capability audit (`evolve`)

Inspect a repository for prioritized `[ENHANCE]`, `[CONNECT]`, and `[NEW]` improvements without modifying product code. Omit `--focus` to audit the whole repository, omit `--with-market` to stay offline, and omit `--out` if `.persistent-mode/evolve/<slug>/report.md` is enough.

```text
/persistent-mode evolve --focus <subsystem-or-folder> --with-market --out reports/evolve-<area>.md
```

Standalone equivalent:

```text
/persistent-evolve --focus <subsystem-or-folder> --with-market --out reports/evolve-<area>.md
```

### 7. Batch-approved recursive evolution (`recursive`)

Runs the same read-only audit, pauses at a human approval gate for exact `EVO-n` IDs, runs inner `/persistent-mode` sequentially in dependency-wave order, and stops again before any re-audit round.

Start the audit and approval flow:

```text
/persistent-mode recursive --focus <subsystem-or-folder>
```

When the approval gate prints the `EVO-n` table, reply with exact IDs (never a vague "run all"):

```text
Approve EVO-1, EVO-3
```

When all approved items reach `DONE` and the re-audit gate prompts you, reply with one explicit choice:

```text
Start re-audit round 2
```

or:

```text
Stop and mark DONE
```

### 8. BMAD-governed repository

On repositories containing both `_bmad/` and `_bmad-output/planning-artifacts/`, BMAD mode enables automatically and disables shadow `docs/lifecycle/` writes. Run normally to stay inside BMAD planning boundaries:

```text
/persistent-mode subagent <Scoped story or task inside existing BMAD PRD and architecture>

Story or reference: <Story ID or artifact section under _bmad-output/planning-artifacts/>
Scope: <Code and test files only; do not edit planning artifacts>
Checks:
- <Verification command>
```

Pass `no-bmad` only if you want to opt out of BMAD detection for a single run, or add `with-lifecycle` if you intentionally want `docs/lifecycle/` alongside BMAD:

```text
/persistent-mode subagent no-bmad <Task title>
```

### 9. Status check, resume, and standalone stages

Check active or blocked runs without writing any files:

```text
/persistent-mode status
/persistent-mode status <slug>
/persistent-mode status all
```

Resume an interrupted `IN_PROGRESS` or `BLOCKED` run by passing the same task text (or the matching slug's task objective) so Phase 0 reconciles disk edits and resumes at the right stage.

Run a single stage on its own when you do not need the full 7-stage loop:

```text
/persistent-plan <Feature or refactor topic>
/persistent-verify .persistent-mode/<slug>/plan.md
/persistent-review <Target files, branch diff, or PR scope>
/persistent-feedback <Short note on a persistent-* skill bug or gap>
```

## Parameter and Flag Reference

### `/persistent-mode` flags

| Token | Default | Allowed values | Effect |
|---|---|---|---|
| `subagent` \| `inline` | Prompt once at startup | `subagent`, `inline` | Runs stages in isolated subagents (recommended) or inline in the main session (Stage 6 still uses independent review). |
| `plan-circle` \| `strict-full` | `plan-circle` | `plan-circle`, `strict-full` (`triage-routed` alias) | Failing rounds re-enter at `Plan` (or upstream on `elicit_gap` / `research_gap`). `strict-full` restarts at Stage 1 every failing round. |
| `no-lifecycle` \| `with-lifecycle` | Enabled per root (disabled on BMAD repos) | `no-lifecycle`, `with-lifecycle` | Turns `docs/lifecycle/` reads, writes, and publish off for one run, or forces lifecycle on inside a BMAD repo. |
| `no-bmad` | Auto-detect `_bmad/` + `_bmad-output/planning-artifacts/` | `no-bmad` | Disables BMAD detection and write-boundary rules for this run. |
| `max-parallel=N` | `3` | Integer `1..6` | Caps concurrent disjoint-file Stage 4 workers per wave in `subagent` mode. `1` forces strictly sequential per-task subagents. |
| `improve=N` | `0` | Integer `>= 0` | Runs up to `N` direct intermediate `Plan -> Retro` polish circles after a clean independent review while Stage 7 reports `improvement_status: active`, followed by one single final zero-edit confirmation pass (`improve + 2` minimum clean rounds; `improve + 4` recommended when `improve > 0`). |
| `max-rounds=N` | `5` | Integer `>= 1` | Caps total rounds before the cap gate pauses (`BLOCKED`). Includes improvement circles and the single final zero-edit confirmation pass. |
| `force` | Off | `force` | Bypasses an open GSD `.planning/ROADMAP.md` guard and forces tasks starting with `setup`, `status`, `evolve`, or `recursive` to run as ordinary tasks. |

### `/persistent-evolve` (`evolve` / `recursive`) flags

| Token | Default | Effect |
|---|---|---|
| `recursive` | Off (report-only) | Pauses at a human approval gate for exact `EVO-n` IDs, runs inner `/persistent-mode` sequentially per approved item, and pauses again before round `R+1`. |
| `--focus <area>` | Whole repo (`slug: default`) | Scopes the audit to one subsystem, domain, or folder and names the state folder `.persistent-mode/evolve/<slug>/`. |
| `--with-market` | Off | Adds one bounded web benchmark pass (at most 6 searches, 4 fetched sources, and 3 URL-cited proposals). |
| `--out <path>` | None | Copies `report.md` to a validated repo-relative path (refuses absolute paths, symlinks, `..`, `.git/`, `docs/lifecycle/`, `_bmad-output/planning-artifacts/`, and `.ael/`). |
| `no-lifecycle` \| `with-lifecycle` | Inherit repo default | Overrides lifecycle detection for bounded audit reads and inner `/persistent-mode` runs. |
| `no-bmad` | Auto-detect | Disables BMAD detection and `bmad_prereq` gates for this audit and its inner runs. |

### Repo-level persistent knobs

- `docs/lifecycle/.disabled`: create this empty file (or write a one-line reason inside it) to opt a repository root out of `docs/lifecycle/` until the file is deleted.
- `AGENTS.md` `## Persistent Mode Craft Skills`: bind any of the 8 craft slots (`prd-scope`, `use-cases`, `trade-study`, `requirements`, `architecture`, `ux-design`, `vcrm-verify`, `review-retro`) to a skill identifier matching `^[a-z][a-z0-9-]{1,48}$`. Unmapped slots resolve to installed `jgsystemsconsulting/jgs-se-skills` (`se-*`) first, then fall back to each stage's bundled `references/*.md`.

## Rules That Bite

1. **`improve=N` and `recursive` do different jobs.** `improve=N` runs extra polish circles on one task inside a single `/persistent-mode` loop. `recursive` audits the whole repository into an `EVO-n` backlog and runs separate inner `/persistent-mode` loops for each `EVO-n` you approve.
2. **Leave headroom in `max-rounds` when using `improve=N`.** Intermediate `improve` circles run directly (`Plan -> Retro`) and increment `unconfirmed_circles` without re-confirming each step, followed by one single final zero-edit confirmation pass that counts as a round. Minimum clean rounds is `improve + 2`; use recommended `max-rounds` of `5` when `improve == 0` and `improve + 4` when `improve > 0` (for example, `improve=1 max-rounds=5` or `improve=2 max-rounds=6`). Stopping early while unconfirmed (`unconfirmed_circles > 0` or `needs_confirmation_pass == true`) stays `BLOCKED` (`red`) rather than marking `DONE` (`green`) unless resumed and confirmed or closed via explicit `Accept known issues` (`yellow`), and every stop (`DONE`, `BLOCKED`, or abort) still prints the unconditional Operator Journey Debrief.
3. **Put `setup`, `status`, `evolve`, or `recursive` first, with no extra task words.** `/persistent-mode setup` routes to `persistent-setup` only when `setup` is the sole argument and `force` is absent, and `/persistent-mode evolve` and `/persistent-mode recursive` only route to `persistent-evolve` when that word is the first token, `force` is absent, and every remaining token is a recognized `persistent-evolve` flag. Putting `subagent` or `max-rounds=5` before `recursive` treats the whole line as a normal task. Conversely, if your real task starts with the word `setup`, `status`, `evolve`, or `recursive` (for example, `recursive descent parser` or `setup OAuth middleware`), either pass `force` or write a clearer verb first (`Implement recursive descent parser`).
4. **Know the exact answers for human gates.**
   - Cap or stall gate (round cap hit, same blocking finding repeated twice, or three rounds with no improvement): pick `Continue +3 rounds`, `Accept known issues`, or `Abort loop`.
   - Recursive approval gate: list exact `EVO-n` IDs (`EVO-1, EVO-3`) including any unmet `depends_on` prerequisites. Vague replies like "run all" are refused.
   - Concurrent lifecycle writer prompt: pick `defer` (keeps the active run as lifecycle writer while this run finishes code work) or `abandoned` (takes over the lifecycle writer slot).
   - BMAD prerequisite pause (`bmad_prereq`): run the named canonical BMAD skill in a fresh context and commit its planning-artifact update, or re-enter Stage 1 to narrow scope.

## Invocation by Host

Replace `/persistent-mode` in any template above with your host's trigger syntax (see [docs/other-agents.md](other-agents.md) for install and reload commands):

| Host | Trigger prefix |
|---|---|
| Claude Code | `/persistent-mode` (or `/jgs-persistent-mode:persistent-mode` via plugin) |
| ZCode | `/persistent-mode` |
| OpenClaw | `/persistent-mode` |
| GitHub Copilot CLI | Reference `/persistent-mode` in prompt (run `/skills reload`) |
| OpenAI Codex CLI | `$persistent-mode` |
| Gemini CLI | `/jgs-persistent-mode:persistent-mode` (run `/commands reload` first) |
| Cursor | `@persistent-mode` (or auto-applied from `.cursor/rules/`) |
