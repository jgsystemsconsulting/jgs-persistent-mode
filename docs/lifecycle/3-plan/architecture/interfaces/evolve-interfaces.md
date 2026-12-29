<!-- Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE. -->
<!-- SPDX-License-Identifier: MPL-2.0 -->

# Evolve Interfaces and Data Contracts

## L-INT-1: Skill and Agent Frontmatter Metadata Contract
status: active
source: run persistent-evolve-v080, Architecture Interfaces, 2026-12-29
links: L-REQ-1, L-REQ-9, L-CMP-1, L-CMP-3, L-IMP-1

Defines strict YAML frontmatter schemas checked by `scripts/check_release.py` and CI: `skills/persistent-evolve/SKILL.md` declares kebab-case `name: persistent-evolve`, non-empty `description`, and `argument-hint`; `agents/pm-evolve.md` declares line-anchored frontmatter restricted strictly to `name`, `description`, and `tools` (`Read, Write, Grep, Glob, Bash, WebFetch, WebSearch, Skill`) with zero banned keys (`model:`, `mcp:`, `hooks:`, `permissionMode:`, `mcp__`).

## L-INT-2: Pre-Phase-0 Evolution Invocation Dispatch Interface
status: superseded
superseded-by: L-INT-7
source: run persistent-evolve-v080, Architecture Interfaces, 2026-12-29
links: L-REQ-2, L-CMP-2, L-DEC-1, L-IMP-2

Defines CLI token precedence at the entry of `skills/persistent-mode/SKILL.md`: when the first argument token is `evolve` or `recursive` (without `force` treating the prompt as a regular task), control hands off immediately to `persistent-evolve` before Phase 0 guardrails, preserving exact parity between `/persistent-evolve [recursive] [flags]` and `/persistent-mode evolve|recursive [flags]`.

## L-INT-3: Per-Lens JSON Payload Challenger and Rubric Contract
status: superseded
superseded-by: L-INT-8
source: run persistent-evolve-v080, Architecture Interfaces, 2026-12-29
links: L-RES-2, L-REQ-3, L-REQ-4, L-REQ-5, L-CMP-1, L-DEC-3, L-IMP-1

Defines the structured interchange between specialist lenses (`lens-<name>.md`) and the adversarial challenger: one fenced JSON object with `lens` in `{outcome, depth, leverage, experience, enabler}`, `honest_zero_reason`, and `proposals` array (`id_hint`, `capability`, `scope_signature`, `track`, `title`, `why`, `citations`, `impact`, `confidence`, `effort`, `blast_radius`, `depends_on`, `bmad_prereq`). Challenger verifies disk `file:line` anchors, merges `(capability, scope_signature)` duplicates, applies `score = round((I * L * C * T) / E, 2)` (`T`: `1.20 / 1.15 / 1.00`), resolves 5-level ties, and emits priority tiers (`Now`, `Next`, `Later`, `Deferred/Killed`).

## L-INT-4: Persistent Evolve Workspace Storage and Output Export Guard
status: superseded
superseded-by: L-INT-9
source: run persistent-evolve-v080, Architecture Interfaces, 2026-12-29
links: L-RES-3, L-REQ-6, L-REQ-7, L-CMP-1, L-DEC-4, L-IMP-1

Defines the file layout under `.persistent-mode/evolve/<slug>/` (`state.md`, `report.md`, `report-<YYYY-MM-DD>-r<N>.md`, `backlog.md`, `lens-<name>.md`), the 7-value `EVO-n` backlog state vocabulary (`PROPOSED`, `APPROVED`, `IN_PROGRESS`, `DONE`, `BLOCKED`, `DEFERRED`, `KILLED`), the acyclic wave DAG contract, and the `--out <path>` path-guard boundary normalizing separators and Windows casefold to refuse `docs/lifecycle`, `_bmad-output/planning-artifacts`, `.ael`, symlinks, repo root, and ancestor/descendant prefixes.

## L-INT-5: Seven-Host Installer Release Gate and CI Parity Interface
status: active
source: run persistent-evolve-v080, Architecture Interfaces, 2026-12-29
links: L-REQ-9, L-REQ-11, L-CMP-4, L-IMP-3, L-IMP-4, L-IMP-9

Defines the cross-tool inventory contract shared across `install.py` (`KIT_SKILLS` length 10, `KIT_AGENTS` length 8), `scripts/check_release.py` (`EXPECTED_SKILLS`, `EXPECTED_AGENTS`), `.github/workflows/validate.yml` (`expected_skills`, `expected_agents`), `SKILLS.md`, and version manifests (`RELEASE-INFO.txt`, `.claude-plugin/plugin.json`, `.cursor-plugin/plugin.json`, `gemini-extension.json`, `CITATION.cff`, `README.md`, `CHANGELOG.md`, `docs/index.html`).

## L-INT-6: Lifecycle Read Cap and BMAD Prerequisite Interop Boundary
status: superseded
superseded-by: L-INT-10
source: run persistent-evolve-v080, Architecture Interfaces, 2026-12-29
links: L-REQ-8, L-CMP-1, L-IMP-1

Defines read-only governance boundaries when `persistent-evolve` runs inside lifecycle-enabled or BMAD-governed repositories: `docs/lifecycle/` is read-only within `3/3/5` caps during audit and delegated to inner `persistent-mode` defaults during recursive runs; `_bmad/` plus `_bmad-output/planning-artifacts/` activates `bmad_mode: enabled` (unless `no-bmad`), blocks all planning-artifact writes, and gates `[NEW]` or policy-changing `EVO-n` items behind `bmad_prereq`.

## L-INT-7: Pre-Phase-0 Evolution Invocation Dispatch Interface with Non-Flag Fallthrough
status: active
source: run persistent-evolve-v080, Architecture Interfaces (Round 2), 2026-12-29
links: L-REQ-12, L-CMP-2, L-DEC-1, L-IMP-2, L-IMP-8

Defines strict CLI token precedence at the entry of `skills/persistent-mode/SKILL.md`: control hands off directly to `persistent-evolve` before Phase 0 only when token 1 is `evolve` or `recursive`, `force` is absent, and every remaining token is empty or a recognized `persistent-evolve` flag (`recursive`, `--focus <area>`, `--with-market`, `--out <path>`, `no-lifecycle`, `with-lifecycle`, `no-bmad`). Any non-flag remaining text after `evolve` or `recursive` falls through to Phase 0 as an ordinary task matching `status` precedence rules.

## L-INT-8: Per-Lens JSON Payload Challenger Tier-First Ranking and Market Schema Contract
status: active
source: run persistent-evolve-v080, Architecture Interfaces (Round 2), 2026-12-29
links: L-RES-2, L-REQ-3, L-REQ-4, L-REQ-13, L-CMP-1, L-DEC-3, L-IMP-1, L-IMP-10

Defines structured interchange between specialist lenses (`lens-<name>.md` with `lens` in `{outcome, depth, leverage, experience, enabler}` plus optional `lens-market.md` with `"lens": "market"` and non-empty `"urls"`) and the adversarial challenger. Challenger verifies disk `file:line` anchors, merges `(capability, scope_signature)` duplicates, applies `score = round((I * L * C * T) / E, 2)` (`T`: `1.20 / 1.15 / 1.00`), assigns priority tiers (`Now`, `Next`, `Later`, `Deferred/Killed`), and ranks proposals strictly by `(TIER_ORDER[tier], -score, TRACK_ORDER[track], -I, E, -C, evo_num)` so tier order always precedes score.

## L-INT-9: Persistent Evolve Workspace Reconciliation Scan Exclusion and Hardened Output Guard
status: active
source: run persistent-evolve-v080, Architecture Interfaces (Round 2), 2026-12-29
links: L-RES-3, L-REQ-7, L-REQ-14, L-CMP-1, L-CMP-3, L-DEC-4, L-IMP-1, L-IMP-7, L-IMP-10

Defines `.persistent-mode/evolve/<slug>/` layout (`state.md`, `report.md`, `report-<YYYY-MM-DD>-r<N>.md`, `backlog.md`, `lens-<name>.md`, optional `lens-market.md`) explicitly excluded as non-lifecycle-writing state from `persistent-mode` single-writer and `/persistent-mode status all` scans. Round-1 challenger kills stay ledger-only without consuming `EVO-n` IDs; re-audit round `R > 1` reconciles surviving candidates against existing `PROPOSED`/`APPROVED` rows by normalized `(capability, scope_signature)` and transitions previously registered killed rows to `KILLED`. The `--out <path>` guard accepts repository-relative paths only, refuses empty, POSIX absolute `/`, Windows drive-letter, UNC `\\`/`//`, `..` root escape, `.git/`, protected boundaries (`docs/lifecycle`, `_bmad-output/planning-artifacts`, `.ael`, ancestors, repo root, Windows casefold variants), and raw-segment symlinks or Windows junctions before normalizing, writing exclusively to the normalized path.

## L-INT-10: Lifecycle Read Cap Cleared BMAD Prerequisite and Canonical Lookup Boundary
status: active
source: run persistent-evolve-v080, Architecture Interfaces (Round 2), 2026-12-29
links: L-REQ-15, L-CMP-1, L-IMP-1, L-IMP-7, L-IMP-10

Defines read-only governance boundaries when `persistent-evolve` runs inside lifecycle-enabled or BMAD-governed repositories: `docs/lifecycle/` stays read-only within `3/3/5` caps during audit and delegates to inner `persistent-mode` defaults during recursive runs; `_bmad/` plus `_bmad-output/planning-artifacts/` activates `bmad_mode: enabled` (unless `no-bmad`), reads `_bmad/_config/bmad-help.csv` preferring canonical skills (`bmad-prd`, `bmad-correct-course`, `bmad-architecture`, `bmad-create-epics-and-stories`) over deprecated shims, forbids planning-artifact writes, blocks missing (`MISSING:bmad_prereq`) or uncleared (`BLOCKED:bmad_prereq`) prerequisites on `[NEW]` or policy-changing `EVO-n` items, and returns `PROCEED` once `backlog.md` records `bmad_prereq: cleared (<skill>, <commit-or-ref>)`.
