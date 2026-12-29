<!-- Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE. -->
<!-- SPDX-License-Identifier: MPL-2.0 -->

# Evolve Actors

## L-ACT-1: Operator and Repository Maintainer
status: active
source: run persistent-evolve-v080, L-ACT, 2026-12-29
links: L-SCP-1, L-UC-1, L-UC-2, L-UC-3

Human developer, maintainer, or release operator who invokes `/persistent-evolve` or `/persistent-mode evolve|recursive`, reviews the generated planning report and persistent `EVO-n` backlog, selects exact `EVO-n` IDs for recursive execution, approves follow-up re-audit rounds, reviews `.ael/` contract proposals, and installs or uninstalls the skill pack across supported hosts.

## L-ACT-2: Coding Agent Host Runtime
status: active
source: run persistent-evolve-v080, L-ACT, 2026-12-29
links: L-SCP-1, L-UC-1, L-UC-2, L-UC-3, L-CMP-1, L-CMP-3

Supported coding-agent host (`claude`, `zcode`, `openclaw`, `copilot`, `codex`, `gemini`, or `cursor`) executing `persistent-evolve`, optional `pm-evolve`, and inner `persistent-mode` runs. Tier 1 dispatch-capable hosts run the five specialist lenses and adversarial challenger as fresh read-only subagents (Path (a)); single-subagent and inline hosts execute the same checklists sequentially (Path (b)).
