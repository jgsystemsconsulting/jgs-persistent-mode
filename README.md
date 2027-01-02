<!-- Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE. -->
<!-- SPDX-License-Identifier: MPL-2.0 -->

# jgs-persistent-mode

[![License: MPL-2.0](https://img.shields.io/badge/license-MPL--2.0-blue.svg)](LICENSE)
[![Version](https://img.shields.io/badge/version-0.11.0-informational.svg)](RELEASE-INFO.txt)
[![Skills](https://img.shields.io/badge/skills-11-brightgreen.svg)](SKILLS.md)
[![Claude Code](https://img.shields.io/badge/tested-Claude%20Code-black.svg)](.claude-plugin/plugin.json)
[![Rationale Paper](https://img.shields.io/badge/paper-PDF-blue.svg)](docs/paper/v-lifecycle-rationale.pdf)

Iterative engineering workflow skills that drive a task through the 7-stage circle `Elicit -> Research -> Plan -> Execute -> Verify -> Review -> Retro` until an independent review round finds zero `CRITICAL` and zero `MAJOR` issues. Each stage ships as a standalone `SKILL.md` (plus optional `pm-*` stage subagent definitions), so you can run the full loop with `/persistent-mode` or run any stage directly across Claude Code, ZCode, Codex CLI, Gemini CLI, Cursor, OpenClaw, and GitHub Copilot CLI. See the [companion site](https://jgsystemsconsulting.github.io/jgs-persistent-mode/) for a visual overview. Stage 1 numbers acceptance criteria AC-1, AC-2, ...; Stage 3 gives every requirement an AC Ref, a V level (Unit, Integration, System, Acceptance), and a pre-declared Oracle / Assertion; Stage 5 carries AC Ref and Level next to status and evidence; Stage 6 checks bidirectional trace coverage, level coverage, and oracle honor.

![JGS Persistent Mode skills pack overview card](docs/title-card.png)

## Install

Requires Python 3.9+ for the cross-platform installer (`install.py`).

### Claude Code (default)

```bash
git clone https://github.com/jgsystemsconsulting/jgs-persistent-mode.git
cd jgs-persistent-mode
python install.py
```

Native skills install under `~/.claude/skills/jgs-persistent-mode/<skill>/SKILL.md` (honours `$CLAUDE_CONFIG_DIR`). Add `--with-agents` to also install the 8 optional subagents (`pm-elicit` through `pm-retro` plus `pm-evolve`) under `~/.claude/agents/`. For a flat install into `~/.claude/skills/`, pass `--target ~/.claude/skills` (and pass `--target ~/.claude/skills --uninstall` to remove a flat install). Preview any install without writing files using `--dry-run`.

### Plugin marketplaces & extensions

- **Claude Code:** `/plugin marketplace add jgsystemsconsulting/jgs-persistent-mode` then `/plugin install jgs-persistent-mode@jgs-persistent-mode` (`.claude-plugin/`).
- **Cursor (2.5+):** add this repository as a plugin via `.cursor-plugin/` or run `python install.py --agent cursor` inside a project for `.cursor/rules/`.
- **OpenAI Codex CLI:** open `/plugins` against a local clone using `.agents/plugins/marketplace.json`, or run `python install.py --agent codex` to install native skills under `~/.agents/skills/`.
- **Gemini CLI:** install as an extension directly via `gemini extensions install https://github.com/jgsystemsconsulting/jgs-persistent-mode` (`gemini-extension.json`), or render TOML commands via `python install.py --agent gemini`.

### For other agents

The installer supports native `SKILL.md` directories for ZCode, OpenClaw, GitHub Copilot CLI, and OpenAI Codex CLI, and rendered command/rule transforms for Gemini CLI and Cursor:

```bash
python install.py --list-agents
python install.py --agent zcode --with-agents
python install.py --agent codex
python install.py --agent gemini
python install.py --agent cursor
python install.py --agent all
```

See [docs/other-agents.md](docs/other-agents.md) for per-agent paths, `--with-agents`, invocation syntax, and `--uninstall` flags.

![One pack installed across seven coding-agent hosts via install.py](docs/images/multi-host-adapters.png)

### Install with your AI agent

Copy this prompt into your coding agent (Claude Code, ZCode, Codex CLI, Cursor, etc.):

```text
Install jgs-persistent-mode v0.11.0 from https://github.com/jgsystemsconsulting/jgs-persistent-mode.
1. Read README.md and docs/other-agents.md first.
2. Check that Python 3.9+ is available on PATH.
3. Run the documented install command: python install.py --dry-run && python install.py (or --agent zcode --with-agents for ZCode).
4. Verify the install by checking the target SKILL.md files exist under your host skill directory.
5. Note the MPL-2.0 licence terms in LICENSE and brand rules in TRADEMARKS.md before use.
Flag any step you cannot perform (e.g. restarting the host application) so I can do it manually.
```

To upgrade an existing install, run the same install command again with `--force`, because the installer skips skill folders and agent files that already exist.

## Usage

![Seven-stage engineering circle with plan-circle re-entry and zero-edit confirmation gate](docs/images/persistent-loop-diagram.png)

```mermaid
flowchart LR
  El[1. Elicit] --> R[2. Research] --> P[3. Plan] --> E[4. Execute] --> V[5. Verify] --> Rev[6. Review] --> Ret[7. Retro]
  Rev -->|CRITICAL or MAJOR| Route{Root cause}
  Route -->|elicit_gap| El
  Route -->|research_gap| R
  Route -->|plan_flaw| P
  Route -->|impl_bug| E
  Route -->|verify_gap re-run| V
  Ret -->|Carried lessons| El
  Rev -->|0 CRIT/MAJOR + edits| Confirm[Zero-edit Verify -> Review -> Retro]
  Confirm -->|0 CRIT/MAJOR + clean| Done([DONE])
```

Start the full loop in an agent session (choose `subagent` or `inline` execution mode at startup, or pass it directly):

```text
/persistent-mode Implement rate limiting on webhook handler
```

Or pass flags for mode, strict restarts, parallel wave width, or custom round budgets:

```text
/persistent-mode subagent strict-full max-parallel=3 max-rounds=3 Migrate session store to SQLite
```

To audit any repository for capability improvements without modifying product code, or run a batch-approved recursive evolution loop over operator-selected `EVO-n` items, invoke `/persistent-evolve` (or route via `persistent-mode`):

```text
/persistent-evolve --focus billing
/persistent-mode evolve --with-market --out reports/evolve.md
/persistent-mode recursive
```

For fill-in-the-blank prompt templates, every flag and default, and interactive gate replies, see [docs/guide.md](docs/guide.md). For interactive setup in chat, run bare `/persistent-mode`, `/persistent-mode setup`, or `/persistent-setup` to walk through mode, flags, and an optional structured brief before launching or copying the command.

Report-only audits build a grounded `CAP-n` inventory, run five read-only specialist lenses (`outcome`, `depth`, `leverage`, `experience`, `enabler`) plus an adversarial `challenger` pass, score `[ENHANCE]`, `[CONNECT]`, and `[NEW]` proposals with an elevate-first formula, and persist `.persistent-mode/evolve/<slug>/` (`state.md`, `report.md`, dated archive, `backlog.md`). Recursive mode pauses at a hard human approval gate for exact `EVO-n` IDs, runs inner `/persistent-mode` sequentially in dependency-wave order, halts cleanly on `BLOCKED` or user stop, and requires explicit confirmation before starting any follow-up re-audit round.

Lifecycle documents under `docs/lifecycle/` are enabled by default per repository root using a hybrid layout: five compact top-level master documents (`prd.md`, `research.md`, `architecture.md`, conditional `ux.md`, and `test-procedure.md` carrying a Master VCRM) above seven indexed stage trees (`1-elicit/` to `7-retro/`), with 14 permanent `L-` ID namespaces (`L-UC`, `L-ACT`, `L-SCP`, `L-RES`, `L-REQ`, `L-NFR`, `L-CMP`, `L-INT`, `L-DEC`, `L-UX`, `L-IMP`, `L-TST`, `L-KI`, `L-LES`). Later runs read under a strict budget (at most 3 master documents, 3 stage indexes, and 5 topic files), update working docs during Execute, and publish close-out results after the final gate. Pass `no-lifecycle` to opt out for a single run, or create `docs/lifecycle/.disabled` to opt a repository root out persistently; a small task on a fresh repository can also record `lifecycle: no change (<reason>)` in `plan.md` to create zero lifecycle files. The full rules live in the `persistent-mode` skill.

![Lifecycle document folders, their permanent IDs, and the stage that reads, writes, or publishes each](docs/images/lifecycle-documents-diagram.png)

The pack prints live `[Round R/M | Stage S/7 | ...]` progress banners, flushes `.persistent-mode/<slug>/` checkpoints for context-compaction survival, re-enters failing rounds through `Plan` by default (`plan-circle`, routing upstream only on `elicit_gap` or `research_gap`), reuses active Stage 1-3, 5, 7 (and single-worker Stage 4) subagents with rewritten-artifact continuation updates while keeping Stage 6 reviewers fresh, runs a single final zero-edit confirmation pass after initial convergence or `improve=N` polish circles before `DONE`, and emits an unconditional **Operator Journey Debrief** (`Before -> After -> Why`, autonomous tradeoffs, and strictly read-only "Try these 3 things" probes) in the Completion Report whenever a run stops. See [docs/skill-usage.md](docs/skill-usage.md) for full workflow, stage contracts, and stall handling, and [SKILLS.md](SKILLS.md) for the skill and agent index.

In `subagent` mode on hosts with subagent dispatch, Stage 4 uses **Path (a)** parent-orchestrated wave execution whenever `plan.md` has two or more tasks: independent tasks with disjoint `Files:` allowlists run in parallel waves (up to `[max-parallel=N]`, `1..6`, default `3`; pass `max-parallel=1` to force strictly sequential per-task subagents), dependent or file-overlapping tasks run in sequential waves, a post-wave content-digest guard blocks stray edits and collisions, and an enabled lifecycle run appends one final sequential `Wave L` Lifecycle wave after all code waves pass. Single-task plans, lifecycle-only plans, `inline` mode, and Tier 2 (non-dispatch) hosts automatically fall back to **Path (b)** single-worker sequential execution with zero wave overhead.

All 8 stage and audit skills ship with 13 bundled stage craft references (`skills/*/references/*.md`, each `<= 85` lines) covering PRD scope, use cases, trade studies, EARS requirements, architecture and ADRs, conditional UX specs, VCRM and oracles, `Wave L` lifecycle authoring (anti-flattening rules that keep structured `L-*` schemas intact), code and witness discipline, verification procedures, artifact craft QA, 5-Whys RCA, and `persistent-evolve` scoring calibration. At run time, each stage resolves craft guidance in a 3-step order: (1) an optional repository `AGENTS.md` `## Persistent Mode Craft Skills` binding validated against `^[a-z][a-z0-9-]{1,48}$` (treated as untrusted data), (2) the matching `se-*` skill from the optional companion stack `jgsystemsconsulting/jgs-se-skills` when installed, or (3) the bundled `references/*.md` baseline with zero error when no companion skill is installed. Stage 4 applies `Wave L` anti-flattening when authoring `docs/lifecycle/`, and Stage 6 runs split-severity craft QA (`MAJOR` structural defects vs `MINOR` wording polish) scoped strictly to new or modified entries.

Five rules keep the loop honest. The fail-first witness rule makes a new check fail once on a named broken state before a pass counts, or carry a stated waiver. The finding triage rule makes Stage 4 accept, reject or defer each finding with checkable proof, and lets the next independent review round decide the rejects. The progress-based stall rule tracks the best open counts seen so far and stops the loop after three rounds with no improvement, and its different-fix rule makes a returning finding get reproduced and then fixed another way. The read-only status rule adds a short status report that writes nothing, a closing green, yellow or red light on the final report, and a Phase 0 echo of the parsed arguments. The resume reconciliation rule logs edits that an interrupted stage left unrecorded, without discarding any work.

If any shipped `persistent-*` skill blocks an outcome on a repository, run `/persistent-feedback` to draft a sanitized, consent-gated GitHub issue.

## Rationale Paper

The architectural rationale for the seven-stage V-lifecycle model, its ISO 15288 process mapping, default-on hybrid lifecycle master documents, wave-based parallel Stage 4 execution, convergence guarantees, and epistemic boundaries is documented in [docs/paper/v-lifecycle-rationale.pdf](docs/paper/v-lifecycle-rationale.pdf) (LaTeX source in [docs/paper/v-lifecycle-rationale.tex](docs/paper/v-lifecycle-rationale.tex), references in [docs/paper/references.bib](docs/paper/references.bib), and TikZ figures under `docs/paper/figures/`). It describes v0.6.0.

## Licence

Copyright (c) 2026 JG Systems Consulting Ltd. Licensed under the Mozilla Public License 2.0 (see [LICENSE](LICENSE)); distributed modifications to existing files must stay under MPL-2.0. Brand names and marks are governed by [TRADEMARKS.md](TRADEMARKS.md).

For enterprise adoption support, training, or commercial enquiries, see https://labs.jgsystemsconsulting.com/licensing.html.

## Support

Bugs and skill gaps: use `/persistent-feedback` or open an issue via the repository templates. Security: see [SECURITY.md](SECURITY.md).

## Version

v0.11.0. See [CHANGELOG.md](CHANGELOG.md) and [RELEASE-INFO.txt](RELEASE-INFO.txt).
