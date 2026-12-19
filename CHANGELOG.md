<!-- Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE. -->
<!-- SPDX-License-Identifier: MIT -->

# Changelog

All notable changes to jgs-persistent-mode will be documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project
uses [Semantic Versioning](https://semver.org/).

## [0.2.5] - 2026-12-18

### Added
- Fail-first witness: a check that is added during a run must name the broken state that makes it fail at plan time, and Stage 5 counts a pass only after one observed fail on that state, or a stated waiver. Stage 6 files a missing witness as an oracle-honor finding.
- Finding triage: Stage 4 records one triage line per open finding (accept, reject or defer) with checkable proof. A CRITICAL or MAJOR finding cannot be deferred, a rejected finding stays open and counted until the next independent review round drops it, and a round in which more than half of the open CRITICAL and MAJOR findings are rejected gets a second look at the root causes.
- Progress-based stall: state.md records the best open pair seen so far and the rounds since that pair last improved, and the stall gate fires after three rounds without an improvement. The different-fix rule makes Stage 4 reproduce the reviewer evidence for a regressed or repeated finding and then fix it a different way.
- Read-only status: a status report that writes nothing and starts no run, a closing green, yellow or red light on the final report (covering DONE, BLOCKED and aborted exits), and one capped echo of the parsed arguments and defaults at startup.
- Resume reconciliation: a resumed run compares the worktree with the recorded baseline and execution log, lists unrecorded edits, requires a fresh confirmation pass, and discards nothing.
- Resume reconciliation also runs after a context compaction or session resume and after a continued BLOCKED run.
- Status and light refinements: a request that starts with the word status but continues with other text is an ordinary task, a bare status reports the most recent run, the closing light word is always lower case, and red takes precedence over yellow over green.
- Stall counter: a clean round always resets the stall counter, and Continue +3 rounds resets it in Case A as well as Case B.
- Upgrade note: the README explains that an existing install needs `--force` to replace installed agent files.
- Blocked resume: every gate that sets BLOCKED records a `blocked_by:` line, and a resumed BLOCKED run re-presents that gate, with the baseline capture skipped only for an IN_PROGRESS or BLOCKED run whose task matches.
- Blocked resume: the resume reconciliation runs before any gate option is honoured, and `Finish DONE` is withdrawn when it finds unrecorded edits.
- State schema: `state.md` gains `blocked_fingerprint`, recorded by every gate that sets BLOCKED, and a BLOCKED resume compares the workspace fingerprint with it at any `needs_confirmation_pass` value, falling back to `confirmation_fingerprint`, and withdrawing `Finish DONE`, `Accept known issues` and `Accept self-reviewed result as DONE` when drift or no reference exists.
- Fail-first witness: the broken state is produced in a temporary copy under the system temporary directory on every round, checked with `git grep --no-index` or plain file tools, and the real worktree is never edited, reverted or stashed.

## [0.2.4] - 2026-12-17

### Added
- AC-n numbering: Stage 1 acceptance criteria now carry stable AC-1, AC-2, ... IDs, never renumbered.
- AC Ref, Level, and Oracle / Assertion columns in the Stage 3 Verification Matrix (Req ID, AC Ref, Level, Oracle / Assertion, Check), declared before any test exists.
- Cross-boundary level rule: cross-boundary plans require at least one real Integration or Acceptance row.
- Boundary contract rule: boundary-touching plans require an explicit contract check naming the expected shape in its Oracle / Assertion cell.
- Expanded Stage 5 verification table (Req ID, AC Ref, Level, Check, Status, Evidence) with oracle-matched PASS.
- Stage 6 trace checks: bidirectional AC-n to REQ-n trace, level coverage, and oracle honor, reusing existing root causes.

## [0.2.3] - 2026-12-17

### Added
- Native `--agent zcode` install/uninstall support in `install.py` (`~/.zcode/skills/<skill>/`, `$ZCODE_CONFIG_DIR`, `--agent all` inclusion, and pin-preserving `--with-agents` sync into `~/.zcode/agents/`), plus ZCode target documentation across `README.md`, `docs/other-agents.md`, `docs/skill-usage.md`, and `.github/ISSUE_TEMPLATE/improvement.yml`.
- Deterministic dark-theme PNG visuals matching `docs/site.css` (`docs/title-card.png` refreshed for 9 skills / 7 stages / 7 hosts, `docs/images/persistent-loop-diagram.png`, and `docs/images/multi-host-adapters.png`), embedded in `README.md` and `docs/index.html`.

### Changed
- Synced `docs/site.css` with `jgs-site-template` (fixing `.btn-primary:hover` contrast, `--mute` contrast, nav link contrast, `.nav-actions` alignment, and single-ring CTA scoping) and updated `docs/index.html` (`CLASSIFICATION: PUBLIC`, `REV 0.2.3`, top-nav GitHub action, embedded workflow/host figures) for public GitHub Pages hosting.
- Updated `SECURITY.md` and `docs/DISTRIBUTION.md` for `release-repo-standard` (`RR-B` + `RR-S`) public-repository compliance via a clean single-commit `v0.2.3` repository.

## [0.2.2] - 2026-12-16

### Fixed
- `install.py` `uninstall_for_agent` now exits 1 on all three per-file link refusals (native skill dir, gemini `.toml`, Cursor `.mdc`); before this, all three per-file link refusals returned 0 while the base-link guard already returned 1 (F-76).
- `persistent-mode/SKILL.md`: parent must re-read self-edited `SKILL.md` before later gates (F-94); confirmation rows must cite the round's own `verify-round-<N>.log` (F-103); root-combining as `<canonical_root><TAB><root_hash>` records, `/` normalization, Windows casefold, `.vscode/`/`.idea/`-only opt-out (F-93).
- `persistent-review/SKILL.md` `review_dispatch` pinned to `round=<N>; mode=path-a|path-b; agents=<handle_id/name,...>` (F-84).
- `persistent-retro/SKILL.md` and `agents/pm-retro.md` require a bare-token `- improvement_status: active|saturated` line (F-92).
- `check_release.py` and `validate.yml` reject `tools: []` agent frontmatter (F-95).
- Docs: rewritten-artifact continuation wording (F-90); bounded `escalated_tiers` and accurate `install.py` link-refusal note (F-91).

## [0.2.1] - 2026-12-16

### Added
- Default `plan-circle` re-entry routing failing rounds back through `Plan` with current output plus `retro.md` (routing upstream only on `elicit_gap` or `research_gap`), plus `improve=N` and Stage 7 `Retro` clean-round improvement gate (`improvement_status: active | saturated`).
- Prompt-cache continuity and subagent reuse (`stage_agents` in `state.md`, static-first prompts, rewritten-artifact continuation `SendMessage` updates on Stages 1-5 and 7, fresh Stage 6 reviewers, and bounded automatic tier escalation (1 tier step per stage per run) on stalls or repeats).
- Authorized single isolated `pm-review` Stage 6 path (`review_mode_note: single stage subagent`) alongside 2+ parallel reviewer dispatch, plus parent `review_dispatch` verification in `state.md`.

### Changed
- Narrowed the `confirmation_fingerprint` untracked exclusion set so `.claude/{settings.json,agents,skills,rules,commands}`, `.zcode/{skills,agents,hooks}`, `.venv/`, `node_modules/`, `.idea/`, `.vscode/`, `dist/`, and `build/` are hashed.
- Expanded `scripts/check_release.py` and `.github/workflows/validate.yml` with non-Users drive path regexes, split-literal secret token scanning, exact `EXPECTED_AGENTS` equality, YAML-frontmatter-only agent schema checks, and zero literal `U+2014` enforcement across `skills/*/SKILL.md`.

### Fixed
- Multi-root baseline patch naming (`baseline-<8-char sha256>.patch`), expanded root discovery (`plan.md`, `elicit.md`, `execution.md`, `git status`), host inline fallback, Round 1 resume guard, and `pm-elicit` `## Open Questions` relay.
- `install.py` 4096-byte marker reads, fail-closed `_is_link` + `_has_link_ancestor` checks, and automatic marker-guarded agent cleanup on `--uninstall`.
- `persistent-feedback` pre-display secret/path regex check, random POSIX heredoc delimiter, and accurate PowerShell `@'...'@` column-0 guard.
- Replaced the host-specific token limit with host-neutral `context compaction`, standardized stage names (`Review`, `Retro`), removed literal `U+2014` em dashes in `persistent-mode/SKILL.md`, aligned `persistent-verify` 3-section layout, and updated `CONTRIBUTING.md` to 9 skills (`F-52`, `F-54`, `F-57` through `F-74`).
- Reconciled `plan-circle` continuation reads (`retro.md`, open `F-n`, and any rewritten round artifacts including `plan.md`), fresh full-matrix `Verify` confirmation passes, self-edit `stage_agents` invalidation, bounded `escalated_tiers`, current-round `Retro`/`abort_reentry` scoping, fail-closed `improvement_status` + cap-before-circle gate, pinned TAB-hash fingerprint format, non-zero `install.py` base-link-guard refusals (per-file skill-dir/`.toml`/`.mdc` link skips still returned 0 before F-76), lookbehind secret/path gates, and line-anchored `agents/` frontmatter checks (`F-75` through `F-89`).

## [0.2.0] - 2026-12-16

### Added
- Two new stage skills completing the 7-stage engineering circle (`9` skills total): `persistent-elicit` (Stage 1: scope/acceptance lock in `elicit.md`) and `persistent-retro` (Stage 7: round lessons and assumption carry-forward into `retro.md`).
- Startup execution mode choice (`[subagent | inline]`) in `persistent-mode` (`execution_mode` in `state.md`) so operators can run dedicated stage subagents or inline execution.
- Seven portable stage subagent definitions under `agents/pm-{elicit,research,plan,execute,verify,review,retro}.md` with `--with-agents` / `--agents-target` install and uninstall support in `install.py`.
- Mandatory live stage progress banners (`[Round R/M | Stage S/7 (<Name>) | ...]`) and host-neutral context-compaction flush/reload discipline in `persistent-mode`.

### Fixed
- Tracked vs untracked/gitignored separation in `persistent-mode` `confirmation_fingerprint` so tracked files under `.claude/`, `.zcode/`, `build/`, or `dist/` are never exempted, plus symmetric exclusion rules across compute and recompute.
- Multi-root baseline and confirmation fingerprinting across `cwd` plus all external repository/file paths recorded in `execution.md`.
- Non-shell `argv` + stdin handling (and PowerShell `@'...'@` / unique delimiter guidance) in `persistent-feedback`.
- Release gate and CI mode checks now reject all non-regular git index modes outside `100644` and `100755` (catching `120000` symlinks and `160000` gitlinks).

## [0.1.0] - 2026-12-16

Initial release of the 7-skill persistent-mode workflow pack and multi-agent installer.

### Added
- `persistent-mode` orchestrator driving `Research -> Plan -> Execute -> Verify -> Validate/Review` with `.persistent-mode/<slug>/` state tracking, triage-routed or `strict-full` re-entry, zero-edit confirmation pass, and cap/stall gates.
- Five standalone stage skills: `persistent-research`, `persistent-plan`, `persistent-execute`, `persistent-verify`, and `persistent-review`.
- `persistent-feedback` consent-gated issue skill matching `.github/ISSUE_TEMPLATE/improvement.yml`.
- Cross-platform multi-agent installers (`install.py`, `install.sh`, `install.ps1`) and host plugin manifests for Claude Code, Cursor, Codex CLI, and Gemini CLI.
- Release quality gate (`scripts/check_release.py`), CI workflow (`.github/workflows/validate.yml`), and usage documentation (`docs/skill-usage.md`, `docs/other-agents.md`).

### Notes
- Verified locally and in CI with `scripts/check_release.py`, `.github/workflows/validate.yml`, and `install.py --dry-run`.
