<!-- Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE. -->
<!-- SPDX-License-Identifier: MPL-2.0 -->

# Evolve Functional Requirements

## L-REQ-1: Isolated Persistent Evolve Skill Packaging and Hygiene
status: active
source: run persistent-evolve-v080, REQ-1, 2026-12-29
links: L-SCP-1, L-UC-1, L-CMP-1, L-INT-1, L-DEC-1, L-IMP-1, L-TST-1

`skills/persistent-evolve/SKILL.md` must ship with valid kebab-case YAML frontmatter (`name: persistent-evolve`, non-empty `description`, `argument-hint`), MPL-2.0 copyright and SPDX headers within the first 1024 bytes, `## When to use` and `## Prerequisites` sections, UTF-8 without BOM, LF line endings, zero literal U+2014 em dashes, zero banned internal tool names or machine-local paths, and complete normative contracts for capability audit, planning report, persistent backlog, and batch-approved recursive evolution.

## L-REQ-2: Thin Pre-Phase-0 Dispatch Hook in Persistent Mode
status: superseded
superseded-by: L-REQ-12
source: run persistent-evolve-v080, REQ-2, 2026-12-29
links: L-SCP-1, L-UC-1, L-UC-2, L-CMP-2, L-INT-2, L-DEC-1, L-IMP-2, L-TST-2

`skills/persistent-mode/SKILL.md` must route `/persistent-mode evolve [flags]` and `/persistent-mode recursive [flags]` directly to `persistent-evolve` through an opt-in pre-Phase-0 branch of at most 5 body lines immediately after `**Read-only status (before Phase 0):**` and before `1. **Trivial skip:**`, plus `evolve [flags] | recursive [flags] | ` in `argument-hint`, keeping LF line endings, total size strictly below 76,800 bytes (75 KiB), and zero behavioral change to default runs or Stage 1 to 7 contracts.

## L-REQ-3: Repository-Agnostic Archetype Detection and Capability Inventory
status: active
source: run persistent-evolve-v080, REQ-3, 2026-12-29
links: L-UC-1, L-CMP-1, L-INT-8, L-IMP-1, L-TST-3

Before dispatching specialist lenses, `persistent-evolve` must detect one or more repository archetypes (`web/mobile app`, `CLI`, `API/service`, `library/SDK`, `MCP server`, `skill pack`, or `hybrid`) from repository manifests and directory layout, and construct a grounded Capability Inventory (`CAP-1`, `CAP-2`, ...) where every capability has a non-empty summary and at least one verified repository-relative `file:line` or `file:start-end` anchor on disk.

## L-REQ-4: Five Specialist Lenses Adversarial Challenger and Bounded Market Pass
status: active
source: run persistent-evolve-v080, REQ-4, 2026-12-29
links: L-UC-1, L-RES-1, L-CMP-1, L-CMP-3, L-INT-8, L-DEC-2, L-IMP-1, L-TST-4

`persistent-evolve` must audit the `CAP-n` inventory via five read-only specialist lenses (`outcome`, `depth`, `leverage`, `experience`, `enabler`) dispatched concurrently on dispatch-capable hosts (Path (a), isolated `lens-<name>.md` files with structured JSON payload and honest-zero empty array support) or sequentially on single-subagent or inline hosts (Path (b), recording `audit_mode`), followed by an independent adversarial `challenger` pass that merges duplicates by `(capability, scope_signature)`, verifies every `file:line` citation on disk, checks upgrade-vs-new justification, and kills speculative bloat or outcome-free churn. Optional `--with-market` defaults strictly OFF and, when enabled, enforces bounds of at most 6 queries, 4 fetched sources, and 3 URL-cited proposals subject to the same challenger gate.

## L-REQ-5: Elevate-First Track Tags Deterministic Scoring and Priority Tiers
status: superseded
superseded-by: L-REQ-13
source: run persistent-evolve-v080, REQ-5, 2026-12-29
links: L-UC-1, L-RES-2, L-CMP-1, L-INT-3, L-DEC-3, L-IMP-1, L-TST-5

Every proposal surviving the challenger must carry exactly one track tag (`[ENHANCE]`, `[CONNECT]`, or `[NEW]` explicitly flagged as scope expansion), compute `score = round((I * L * C * T) / E, 2)` from challenger-verified integers (`I` in 1..5, `L` in 1..3, `C` in 1..3, `E` in 1..5) and elevate-first track multiplier `T` (`1.20`, `1.15`, `1.00`), break ties deterministically by track order (`[ENHANCE] > [CONNECT] > [NEW]`), higher `I`, lower `E`, higher `C`, and lower numeric `EVO-n`, and assign exactly one priority tier (`Now`, `Next`, `Later`, or `Deferred/Killed`).

## L-REQ-6: Persistent Evolve Artifacts Dependency Waves and Protected Output Guard
status: superseded
superseded-by: L-REQ-14
source: run persistent-evolve-v080, REQ-6, 2026-12-29
links: L-UC-1, L-UC-2, L-RES-3, L-CMP-1, L-INT-4, L-DEC-4, L-IMP-1, L-TST-6

Audits must persist `.persistent-mode/evolve/<slug>/` outputs (`state.md`, `report.md`, archive `report-<YYYY-MM-DD>-r<N>.md`, `backlog.md`, and `lens-<name>.md`). `report.md` must provide the `CAP-n` inventory, scored `EVO-n` table, killed/merged ledger, rationale and expected outcome, verified `file:line` citations, effort and blast radius, acyclic dependency DAG with ordered waves, and planning cards for `/persistent-mode`, BMAD, `/goal-formatter`, or plain planning. `backlog.md` must preserve non-renumbered `EVO-n` IDs across rounds with statuses strictly in `{PROPOSED, APPROVED, IN_PROGRESS, DONE, BLOCKED, DEFERRED, KILLED}`. Optional `--out <path>` exports must refuse protected targets (`docs/lifecycle/`, `_bmad-output/planning-artifacts/`, `.ael/`, ancestor/descendant prefixes, symlinks, and Windows case or separator variants).

## L-REQ-7: Report-Only Stop and Batch-Approved Recursive State Machine
status: active
source: run persistent-evolve-v080, REQ-7, 2026-12-29
links: L-UC-1, L-UC-2, L-RES-3, L-CMP-1, L-INT-9, L-DEC-5, L-IMP-1, L-IMP-10, L-TST-17

Report-only mode (`/persistent-evolve` or `/persistent-mode evolve`) must stop cleanly after writing `.persistent-mode/evolve/<slug>/` with zero edits to product code, tests, or configs. Recursive mode (`/persistent-evolve recursive` or `/persistent-mode recursive`) must halt at a hard human approval gate requiring exact operator-selected `EVO-n` IDs, run inner `/persistent-mode` sequentially in dependency-wave order, update `backlog.md` and `state.md` after every item, halt cleanly on `BLOCKED` or user stop without advancing remaining items, and require explicit human confirmation before starting a follow-up re-audit round.

## L-REQ-8: Lifecycle Read Cap and BMAD Interoperability Boundaries
status: superseded
superseded-by: L-REQ-15
source: run persistent-evolve-v080, REQ-8, 2026-12-29
links: L-UC-1, L-UC-2, L-RES-3, L-CMP-1, L-INT-6, L-IMP-1, L-TST-8

Audit reads of `docs/lifecycle/` must stay strictly read-only within bounded caps (at most 3 master documents, 3 stage indexes, and 5 topic files), while inner `/persistent-mode` runs inherit normal lifecycle defaults or opt-out without shadow trees. Where both `_bmad/` and `_bmad-output/planning-artifacts/` exist (unless `no-bmad` is passed), `bmad_mode: enabled` treats BMAD artifacts strictly as read-only data, forbids edits under `_bmad-output/planning-artifacts/` during audit and inner code waves, and blocks `[NEW]` or policy-changing `EVO-n` items with `bmad_prereq` until the named BMAD skill completes.

## L-REQ-9: Optional Evolve Agent Mirror Seven-Host Installer and Read-Only CI Parity
status: active
source: run persistent-evolve-v080, REQ-9, 2026-12-29
links: L-UC-3, L-RES-1, L-CMP-3, L-CMP-4, L-INT-1, L-INT-5, L-DEC-2, L-IMP-1, L-IMP-3, L-TST-9

Ship `agents/pm-evolve.md` with line-anchored frontmatter restricted strictly to `name: pm-evolve`, non-empty `description`, and `tools: Read, Write, Grep, Glob, Bash, WebFetch, WebSearch, Skill` (MPL-2.0 header, zero banned keys, dispatch-free read-only contract). Expand `install.py` to 10 `KIT_SKILLS` and 8 `KIT_AGENTS` across all 7 hosts (`claude`, `zcode`, `openclaw`, `copilot`, `codex`, `gemini`, `cursor`) preserving link refusal, `PACK_MARKER` checks, and `_preserve_agent_pins`, and mirror alphabetically sorted 10-skill and 8-agent expected sets verbatim in `scripts/check_release.py` and read-only `.github/workflows/validate.yml` (`permissions: read-all`, inline `python3 -I` only).

## L-REQ-10: Stdlib-Only Deterministic Evolve Fixture and Contract Test Suite
status: active
source: run persistent-evolve-v080, REQ-10, 2026-12-29
links: L-UC-3, L-CMP-5, L-NFR-3, L-IMP-5, L-IMP-10, L-TST-10

Provide `tests/test_evolve_fixtures.py` (LF endings, MPL-2.0 header, Python 3.9+ stdlib plus pytest only, honoring optional `PM_EVOLVE_ROOT` for isolated temp-copy witnesses) covering skill/hook contracts, archetype/inventory validation, lenses/challenger/market bounds, elevate-first rubric/tiers, DAG/artifacts/`--out` guards, report-only/recursive state machine, lifecycle/BMAD boundaries, 7-host installer/CI parity, release metadata parity, and EOL/hygiene checks while leaving pinned methods in `tests/test_install.py` and `tests/test_sync_version.py` byte-identical.

## L-REQ-11: Release Manifests Documentation and Gate Parity
status: active
source: run persistent-evolve-v080, REQ-11, 2026-12-29
links: L-UC-3, L-CMP-4, L-INT-5, L-IMP-4, L-IMP-9, L-TST-11

Synchronize version `0.8.0` (`Tag: v0.8.0`) and 10-skill / 8-agent documentation across `RELEASE-INFO.txt`, `.claude-plugin/plugin.json`, `.cursor-plugin/plugin.json`, `gemini-extension.json`, `CITATION.cff`, `SKILLS.md`, `README.md`, `CHANGELOG.md`, `docs/skill-usage.md`, `docs/other-agents.md`, and `docs/index.html`, preserving exact `scripts/sync_version.py` regex match counts and the accurate `It describes v0.6.0.` paper note in `README.md` and `docs/index.html`, with `scripts/check_release.py` and the full pytest suite exiting 0.

## L-REQ-12: Thin Pre-Phase-0 Dispatch Hook with Non-Flag Fallthrough Guard
status: active
source: run persistent-evolve-v080, REQ-2 (Round 2), 2026-12-29
links: L-SCP-1, L-UC-1, L-UC-2, L-CMP-2, L-INT-7, L-DEC-1, L-IMP-2, L-IMP-8, L-IMP-10, L-TST-14

`skills/persistent-mode/SKILL.md` must route `/persistent-mode evolve [flags]` and `/persistent-mode recursive [flags]` directly to `persistent-evolve` through an opt-in pre-Phase-0 branch of at most 5 body lines immediately after `**Read-only status (before Phase 0):**` and before `1. **Trivial skip:**` (plus `evolve [flags] | recursive [flags] | ` in `argument-hint`) only when `force` is absent and every remaining token is empty or a recognized `persistent-evolve` flag (`recursive`, `--focus <area>`, `--with-market`, `--out <path>`, `no-lifecycle`, `with-lifecycle`, `no-bmad`). Any non-flag remaining text after `evolve` or `recursive` (such as `/persistent-mode recursive descent parser` or `/persistent-mode evolve auth schema`) must fall through to Phase 0 as an ordinary task matching `status` precedence rules, keeping LF line endings, total size strictly below 76,800 bytes (75 KiB), and default Stage 1 to 7 contracts unchanged.

## L-REQ-13: Elevate-First Track Tags Tier-First Ranking Deterministic Scoring and Priority Tiers
status: active
source: run persistent-evolve-v080, REQ-5 (Round 2), 2026-12-29
links: L-UC-1, L-RES-2, L-CMP-1, L-INT-8, L-DEC-3, L-IMP-1, L-IMP-10, L-TST-15

Every proposal surviving the challenger must carry exactly one track tag (`[ENHANCE]`, `[CONNECT]`, or `[NEW]` explicitly flagged as scope expansion), compute `score = round((I * L * C * T) / E, 2)` from challenger-verified integers (`I` in 1..5, `L` in 1..3, `C` in 1..3, `E` in 1..5) and elevate-first track multiplier `T` (`[ENHANCE]=1.20`, `[CONNECT]=1.15`, `[NEW]=1.00`), classify into exactly one priority tier (`Now`, `Next`, `Later`, or `Deferred/Killed`), and sort deterministically by `TIER_ORDER` (`Now` < `Next` < `Later` < `Deferred/Killed`) before `-score` and the 5-step tie-breakers (track `[ENHANCE] > [CONNECT] > [NEW]`, higher `I`, lower `E`, higher `C`, lower numeric `EVO-n`), guaranteeing a higher-score `Next`-tier item (`score = 9.0`, `C == 1`) sorts behind a `Now`-tier item (`score = 8.0`, `I=4, C=2`).

## L-REQ-14: Persistent Evolve Artifacts Reconciliation Scan Exclusion and Hardened Output Guard
status: active
source: run persistent-evolve-v080, REQ-6 (Round 2), 2026-12-29
links: L-UC-1, L-UC-2, L-RES-3, L-CMP-1, L-CMP-3, L-INT-9, L-DEC-4, L-IMP-1, L-IMP-7, L-IMP-10, L-TST-16

Audits must persist `.persistent-mode/evolve/<slug>/` outputs (`state.md`, `report.md`, archive `report-<YYYY-MM-DD>-r<N>.md`, `backlog.md`, per-lens `lens-<name>.md`, and `lens-market.md` using `"lens": "market"` plus non-empty `"urls"` when `--with-market` is passed), explicitly treating `.persistent-mode/evolve/` as non-lifecycle-writing audit state excluded from `persistent-mode` single-writer and `/persistent-mode status all` scans. `report.md` must contain the `CAP-n` inventory, scored `EVO-n` table, killed/merged ledger (where Round-1 challenger kills stay ledger-only without consuming `EVO-n` IDs), rationale and expected outcome, verified `file:line` citations, effort and blast radius, acyclic wave DAG, and planning cards. `backlog.md` must preserve non-renumbered `EVO-n` IDs with statuses in `{PROPOSED, APPROVED, IN_PROGRESS, DONE, BLOCKED, DEFERRED, KILLED}` (reserving `KILLED` for previously registered `EVO-n` rows killed on re-audit round `R > 1`, and reconciling surviving candidates on `R > 1` against existing `PROPOSED`/`APPROVED` rows by normalized `(capability, scope_signature)`). Optional `--out <path>` exports must accept repository-relative paths only, refuse empty paths, POSIX absolute paths (`/`), Windows drive-letter paths (`C:\`, `C:/`), UNC paths (`\\server\share\`, `//server/share/`), `..` parent traversal escaping root, `.git/`, protected boundaries (`docs/lifecycle/`, `_bmad-output/planning-artifacts/`, `.ael/`, ancestor prefixes covering them, repo root `.`, and Windows case/separator variants), and any symlink or Windows junction on any raw path segment before normalizing, and write exclusively to the normalized repository-relative path.

## L-REQ-15: Lifecycle Read Cap Cleared BMAD Prerequisites and Canonical Skill Lookup
status: active
source: run persistent-evolve-v080, REQ-8 (Round 2), 2026-12-29
links: L-UC-1, L-UC-2, L-RES-3, L-CMP-1, L-INT-10, L-IMP-1, L-IMP-7, L-IMP-10, L-TST-18

Audit reads of `docs/lifecycle/` must stay strictly read-only within bounded caps (at most 3 master documents, 3 stage indexes, and 5 topic files), while inner `/persistent-mode` runs inherit normal lifecycle defaults or opt-out without shadow trees. Where both `_bmad/` and `_bmad-output/planning-artifacts/` exist (unless `no-bmad` is passed), `bmad_mode: enabled` reads BMAD artifacts and `_bmad/_config/bmad-help.csv` (preferring canonical skills such as `bmad-prd` over deprecated shims) strictly as data, forbids edits under `_bmad-output/planning-artifacts/` during audit and inner code waves, requires a non-empty `bmad_prereq` on every `[NEW]` or policy/PRD/roadmap/ADR-changing `EVO-n` item (blocking empty/`none` as `MISSING:bmad_prereq` and uncleared `<bmad-skill> (<exact delta>)` as `BLOCKED:bmad_prereq`), and allows execution (`PROCEED`) under `bmad_mode: enabled` once `backlog.md` records `bmad_prereq: cleared (<skill>, <commit-or-ref>)`.
