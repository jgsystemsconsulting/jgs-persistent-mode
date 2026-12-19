<!-- Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE. -->
<!-- SPDX-License-Identifier: MPL-2.0 -->

# Changelog

All notable changes to jgs-persistent-mode will be documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project
uses [Semantic Versioning](https://semver.org/).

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
