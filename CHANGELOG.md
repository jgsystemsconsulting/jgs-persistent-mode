<!-- Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE. -->
<!-- SPDX-License-Identifier: MPL-2.0 -->

# Changelog

All notable changes to jgs-persistent-mode will be documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project
uses [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Changed

- Rationale paper describes v0.4.0. It adds a section and figure on lifecycle documents, covers their cost and limits, and names the MPL-2.0 licence.
- Landing page and README explain lifecycle documents with a new diagram. The loop diagram shows the three-round stall rule, and both diagrams now have HTML sources under `docs/images/src/`.

## [0.4.0] - 2026-12-22
### Added
- Opt-in lifecycle documents under `docs/lifecycle/`: one indexed set per stage (use cases, research facts, requirements, decisions, implementation map, test procedures, known issues, lessons) with permanent `L-` IDs, lazy creation and topic files split at 300 lines or 15 entries. A repository opts in by creating `docs/lifecycle/index.md`, or by asking a run to enable lifecycle documents (recorded as an acceptance criterion); without opt-in, behaviour is unchanged from 0.3.0.
- Read budget at run start (top index, at most 3 stage indexes, at most 5 topic files), a Research drift check quoting the document line and the code evidence per difference, a `plan.md` lifecycle mapping table, a Verify index check, and a staged close-out payload in `retro.md` published after the terminal gate decision under gate manifest and gate copy comparison. The Confirmation Fingerprint Rule gains no exclusion, and DONE is set only after publish verification passes.
- Single lifecycle writer per repository root: a concurrent enabled run defers by default, or takes over by recorded handover when the user picks abandoned.
### Fixed
- `scripts/sync_version.py` stamps the rebuilt landing page again. Its patterns still described the page as it was before 0.3.0, so every version bump was refused. The CI version check in `.github/workflows/validate.yml` had the same stale patterns and failed on `main`.

## [0.3.0] - 2026-12-19

Initial public release of `jgs-persistent-mode` under the Mozilla Public License 2.0 (MPL-2.0).

### Added
- Nine portable agent skills (`persistent-mode`, `persistent-elicit`, `persistent-research`, `persistent-plan`, `persistent-execute`, `persistent-verify`, `persistent-review`, `persistent-retro`, and `persistent-feedback`) implementing the 7-stage `Elicit -> Research -> Plan -> Execute -> Verify -> Review -> Retro` engineering loop.
- Seven optional stage subagents (`pm-elicit` through `pm-retro`) under `agents/`.
- Cross-platform installer (`install.py`, `install.sh`, `install.ps1`) supporting Claude Code, ZCode, OpenClaw, GitHub Copilot CLI, OpenAI Codex CLI, Gemini CLI, and Cursor, with `--dry-run`, `--force`, `--with-agents`, and `--uninstall`.
- Plugin and extension manifests (`.claude-plugin/`, `.cursor-plugin/`, `.agents/plugins/`, `gemini-extension.json`).
- Traceability and loop-hardening rules: `AC-n` to `REQ-n` verification matrix with V levels and pre-declared oracles, fail-first witness checks, finding triage, progress-based stall gating, read-only status lights, resume reconciliation, and blocked-run fingerprint checks.
- Companion documentation, landing page (`docs/`), and ISO 15288 V-lifecycle rationale paper (`docs/paper/`).
- Licensing and governance files: `LICENSE` (MPL-2.0), `TRADEMARKS.md`, `COPYRIGHT`, `NOTICE`, `CONTRIBUTING.md` (with DCO `Signed-off-by:`), `CODE_OF_CONDUCT.md`, `SECURITY.md`, and `CITATION.cff`.
- Automated release checks (`scripts/check_release.py`, `scripts/sync_version.py`, `.github/workflows/validate.yml`, `.ael/` specification, and `tests/`).
