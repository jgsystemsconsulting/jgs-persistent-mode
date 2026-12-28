<!-- Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE. -->
<!-- SPDX-License-Identifier: MPL-2.0 -->

# Changelog

All notable changes to jgs-persistent-mode will be documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project
uses [Semantic Versioning](https://semver.org/).

## [Unreleased]

## [0.5.0] - 2026-12-28

### Changed
- **Default-on lifecycle documents (supersedes v0.4.0 opt-in):** fresh runs now enable lifecycle documents under `docs/lifecycle/` by default per baselined repository root. Opt out per run by passing `no-lifecycle` (`/persistent-mode no-lifecycle ...`), or persistently per root by placing `docs/lifecycle/.disabled` (empty file or one-line reason). Deleting `docs/lifecycle/index.md` no longer opts a repository out; the next substantive run recreates it. Resuming a pre-v0.5.0 `state.md` without a `lifecycle:` field stays disabled unless `elicit.md` recorded a prior enabling criterion.
- Fresh-repository `no lifecycle change` zero-file rule: a small task in an enabled repository without `docs/lifecycle/` may record `lifecycle: no change (<reason>)` in `plan.md`, creating zero lifecycle files, staging no close-out payload, and closing with `lifecycle_published: none`.
- Read budget expanded to `docs/lifecycle/index.md`, at most 3 master documents, at most 3 stage indexes, and at most 5 topic files per enabled root (`M/3 master, I/3 index, T/5 topic`), banning whole-folder listings and recursive searches under `docs/lifecycle/`.
- `plan.md` lifecycle mapping table gains a `Master Doc(s)` column (`Run-local ID | Permanent ID or topic | Master Doc(s) | Action`), and all seven `pm-*` stage agent mirrors align with the default-on master-document rules.
- Rationale paper (`docs/paper/v-lifecycle-rationale.pdf` / `.tex`, `fig-lifecycle-docs.tex`, `fig-state-machine.tex`), lifecycle diagram (`docs/images/lifecycle-documents-diagram.png` and HTML source under `docs/images/src/`), landing page (`docs/index.html`), and `.ael/system.k` updated for v0.5.0 default-on hybrid lifecycle master documents.

### Added
- Five compact top-level master documents under `docs/lifecycle/` (`prd.md`, `research.md`, `architecture.md`, conditional `ux.md`, and `test-procedure.md`) above the seven indexed stage trees (`1-elicit/` to `7-retro/`), each targeting `<= 200` lines and staying link-only without copying topic entry bodies.
- Four permanent ID namespaces (`L-NFR`, `L-CMP`, `L-INT`, and conditional `L-UX`) bringing the total to 14 namespaces allocated monotonically per stage index without reuse, with legacy `3-plan/architecture/<topic>.md` files remaining valid without forced relocation.
- Conditional UX invariant: Stage 1 records `ux_surface: applicable` or `ux_surface: absent (<reason>)` in `elicit.md`; non-UI repositories record `ux: absent (<reason>)` in `docs/lifecycle/index.md` without creating `ux.md` or `3-plan/ux/`, while existing `ux.md` files stay intact across later backend-only or CLI-only runs.
- Master VCRM in `docs/lifecycle/test-procedure.md` (`Req / UC / NFR ID | V-Level | L-TST ID | Procedure | Coverage | Last Result | Last Run`): Stage 4 authors columns 1 to 4 with `- | pending | -` initial close-out cells, and close-out publish updates only `Coverage`, `Last Result`, and `Last Run` cells on payload-named `L-TST` rows under `gate-copies/test-procedure.md` byte-equality protection (`prd.md`, `research.md`, `architecture.md`, and `ux.md` remain forbidden at publish).
- Stage 6 `lifecycle_read` cap audit verifying `research.md` read counts against `M/3 master, I/3 index, T/5 topic` and flagging unapproved cap breaches or whole-folder scans.
- Fixture simulation tests in `tests/test_lifecycle_fixtures.py` covering new namespaces, master-document and conditional UX invariants, Master VCRM checks, gate-copy publish tampering guards, and skill/agent contract checks.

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
