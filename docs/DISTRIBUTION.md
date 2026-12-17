<!-- Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE. -->
<!-- SPDX-License-Identifier: MIT -->

# Distribution ledger: jgs-persistent-mode

One row per place the product is, or could be, distributed and discovered (`RR-B-36`). Statuses: `submitted`, `in progress`, `deferred`, `deliberate N/A`, `planned`. Target public launch at `v0.2.3` via a clean single-commit repository (`jgsystemsconsulting/jgs-persistent-mode`).

Last reviewed: 0.2.3 / 2026-12-17

## Clean-history public release record

Before publishing `v0.2.3` publicly, the prior private development repository (`d6c42f0..95fa407`, plus `refs/pull/1/head` and superseded objects noted during earlier internal audits) is retained privately under `jgsystemsconsulting/jgs-persistent-mode-private-archive`. Public release starts from a single-commit orphan `main` at `v0.2.3` after verifying `git log --all --reflog -p --text` and `git for-each-ref --format='%(contents)' refs/tags` are clean.

## In-host marketplaces (manifests shipped, RR-B-29a / RR-S-08)

| Channel | Manifest | Status | Decision / reason | Date |
|---|---|---|---|---|
| Claude Code: anthropics/claude-plugins-official | `.claude-plugin/` | planned | Manifest and public release `v0.2.3` ready; awaiting maintainer submission. | 2026-12-17 |
| Cursor: cursor.com/marketplace/publish, cursor.directory | `.cursor-plugin/` | planned | MIT OSS posture and manifest ready; requires human web-form submission. | 2026-12-17 |
| OpenAI Codex CLI: Plugin Directory | `.agents/plugins/` | planned | Public repo and `.agents/plugins/marketplace.json` ready; awaiting maintainer submission. | 2026-12-17 |
| Gemini CLI: geminicli.com/extensions gallery | `gemini-extension.json` | planned | Public repo and `gemini-extension.json` ready; awaiting maintainer gallery submission. | 2026-12-17 |

## Web directories & catalogues

| Channel | Artifact | Status | Decision / reason | Date |
|---|---|---|---|---|
| Org catalogue (https://labs.jgsystemsconsulting.com) | site entry | planned | Public `v0.2.3` repo targeted; add catalogue entry in `labs.jgsystemsconsulting.com` repo next. | 2026-12-17 |
| GitHub Pages landing page (`docs/`) | `docs/index.html` | in progress | Configured for `main` `/docs` at `https://jgsystemsconsulting.github.io/jgs-persistent-mode/` as part of `v0.2.3` public release. | 2026-12-17 |
| GitHub About + topics + Release | GitHub CLI (`gh repo edit` / `gh release`) | in progress | Configured via `gh` CLI at `v0.2.3` public release (public visibility, description, homepage URL, topics including `zcode`, branch protection, and `v0.2.3` Release notes). | 2026-12-17 |
| Community directories / awesome-lists | PR or form entry | planned | Revisit after initial public release feedback stabilizes. | 2026-12-17 |
