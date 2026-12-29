<!-- Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE. -->
<!-- SPDX-License-Identifier: MPL-2.0 -->

# Evolve Use Cases

## L-UC-1: Run Report-Only Repository Capability Audit
status: active
source: run persistent-evolve-v080, L-UC, 2026-12-29
links: L-ACT-1, L-ACT-2, L-SCP-1, L-REQ-1, L-REQ-3, L-REQ-4, L-REQ-7, L-REQ-12, L-REQ-13, L-REQ-14, L-REQ-15, L-TST-17

The operator invokes `/persistent-evolve [flags]` or `/persistent-mode evolve [flags]` against any target repository. The host detects repository archetypes, builds a grounded `CAP-n` inventory with verified relative `file:line` anchors, runs the five read-only specialist lenses (plus optional bounded `--with-market` when explicitly enabled), filters candidates through an independent adversarial challenger, scores surviving `EVO-n` proposals with the elevate-first rubric, writes `.persistent-mode/evolve/<slug>/` (`state.md`, `report.md`, archive copy, `backlog.md`, and `lens-<name>.md`), exports an optional validated `--out <path>` copy, makes zero edits to product files, and stops cleanly at `REPORT_READY`.

## L-UC-2: Execute Batch-Approved Recursive Evolution Loop
status: active
source: run persistent-evolve-v080, L-UC, 2026-12-29
links: L-ACT-1, L-ACT-2, L-SCP-1, L-REQ-7, L-REQ-12, L-REQ-14, L-REQ-15, L-TST-17

The operator invokes `/persistent-evolve recursive [flags]` or `/persistent-mode recursive [flags]`. After completing the read-only audit, execution halts at a hard human approval gate requiring exact `EVO-n` IDs. For each validated, prerequisite-clear item, the orchestrator runs an inner `/persistent-mode` loop sequentially in dependency-wave order, updates `backlog.md` and `state.md` after every item, halts cleanly on `BLOCKED` or operator stop without starting remaining items, and requires explicit operator confirmation before starting a follow-up re-audit round.

## L-UC-3: Install and Verify Ten-Skill Eight-Agent Pack Across Seven Hosts
status: active
source: run persistent-evolve-v080, L-UC, 2026-12-29
links: L-ACT-1, L-ACT-2, L-SCP-1, L-REQ-9, L-REQ-10, L-REQ-11, L-NFR-3, L-NFR-4, L-TST-9, L-TST-11

The maintainer installs, force-upgrades, or uninstalls the v0.8.0 pack (10 skills and 8 optional agents) across all 7 supported hosts (`claude`, `zcode`, `openclaw`, `copilot`, `codex`, `gemini`, `cursor`) using `install.py` while preserving link refusal, `PACK_MARKER` ownership checks, and custom agent pin preservation, then verifies full parity through `scripts/check_release.py`, read-only CI (`.github/workflows/validate.yml`), `pytest`, and operator-approved `.ael/` validation.
