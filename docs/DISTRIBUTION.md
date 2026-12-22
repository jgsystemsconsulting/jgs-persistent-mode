<!-- Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE. -->
<!-- SPDX-License-Identifier: MPL-2.0 -->

# Distribution ledger: jgs-persistent-mode

One row per place the product is, or could be, distributed and discovered (`RR-B-36`). Statuses: `submitted`, `in progress`, `deferred`, `deliberate N/A`, `planned`. Initial public release at `v0.3.0` via a clean single-commit repository (`jgsystemsconsulting/jgs-persistent-mode`) under MPL-2.0 with `TRADEMARKS.md`.

Last reviewed: 0.4.0 / 2026-12-22

## Clean-history public release record

Public release starts from a single-commit orphan `main` at `v0.3.0` under MPL-2.0 after verifying `git log --all --reflog -p --text` and `git for-each-ref --format='%(contents)' refs/tags` are clean.

## In-host marketplaces (manifests shipped, RR-B-29a / RR-S-08)

| Channel | Manifest | Status | Decision / reason | Date |
|---|---|---|---|---|
| Claude Code: anthropics/claude-plugins-official | `.claude-plugin/` | planned | Manifest and public release `v0.4.0` ready; awaiting maintainer submission. | 2026-12-22 |
| Cursor: cursor.com/marketplace/publish, cursor.directory | `.cursor-plugin/` | planned | MPL-2.0 OSS posture and manifest ready; requires human web-form submission. | 2026-12-19 |
| OpenAI Codex CLI: Plugin Directory | `.agents/plugins/` | planned | Public repo and `.agents/plugins/marketplace.json` ready; awaiting maintainer submission. | 2026-12-19 |
| Gemini CLI: geminicli.com/extensions gallery | `gemini-extension.json` | planned | Public repo and `gemini-extension.json` ready; awaiting maintainer gallery submission. | 2026-12-19 |

## Web directories & catalogues

| Channel | Artifact | Status | Decision / reason | Date |
|---|---|---|---|---|
| Org catalogue (https://labs.jgsystemsconsulting.com) | site entry | planned | Public repo live at `v0.4.0`; add catalogue entry in `labs.jgsystemsconsulting.com` repo next. | 2026-12-22 |
| GitHub Pages landing page (`docs/`) | `docs/index.html` | in progress | Configured for `main` `/docs` at `https://jgsystemsconsulting.github.io/jgs-persistent-mode/` since the `v0.3.0` public release; page updated for `v0.4.0`. | 2026-12-22 |
| GitHub About + topics + Release | GitHub CLI (`gh repo edit` / `gh release`) | in progress | Configured via `gh` CLI at `v0.3.0` public release (public visibility, description, homepage URL, topics including `zcode`, and `v0.3.0` Release notes); `v0.4.0` Release added. | 2026-12-22 |
| Community directories / awesome-lists | PR or form entry | planned | Revisit after initial public release feedback stabilizes. | 2026-12-19 |
