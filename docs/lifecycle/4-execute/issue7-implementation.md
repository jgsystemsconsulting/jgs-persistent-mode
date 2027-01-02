<!-- Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE. -->
<!-- SPDX-License-Identifier: MPL-2.0 -->

# Issue 7 Implementation Records

## L-IMP-11: Wave 1 Task 1 Orchestrator Headroom Reclamation and Core Issue 7 Invariants
status: active
source: run issue-7-debrief-loop-efficiency, Task 1, 2027-01-02
links: L-REQ-16, L-REQ-18, L-REQ-20, L-REQ-21, L-REQ-22, L-REQ-24, L-REQ-25, L-REQ-26, L-REQ-27, L-REQ-28, L-NFR-5, L-CMP-6, L-INT-11, L-INT-12, L-INT-13, L-INT-14, L-DEC-6, L-DEC-7

Updated `skills/persistent-mode/SKILL.md` (pure LF, zero BOM, zero U+2014, zero joint ISO prefixes), reclaiming `19,893` B LF (`~19.4 KiB`; `56,834` B LF `<= 66,000` B; `265` newlines; worst-case CRLF `57,099` B `<= 76,800` B; `19,701` B / `~19.2 KiB` buffer below `76,800` B) via redundancy subtraction and sibling delegation while embedding all four issue #7 capabilities inline and polarity-complete (`unconfirmed_circles` schema + two-phase Case A single final confirmation pass + `BLOCKED`/`red` vs `yellow` guards, depth-1 real-directory `<root>/coverage/` and `<root>/htmlcov/` `F-full` exclusions banning mid-run agent self-exemption, Path (a) 3-step flush-snapshot-dispatch ordering, `Wave L` flat depth-1 supersession record + Stage 6 untouched `6-review/` / `7-retro/` link tolerance, and unconditional `## Completion Report` Operator Journey Debrief with `[STAGE 7 BYPASSED - PROVISIONAL]` fallback). Round 2 `Task R2-1` remediated `F-1` (restored live `ls-files -o -i --exclude-standard -z` and reconciled pre-run human `fingerprint_opt_out`), `F-2` (gate-preserving `BLOCKED` resume wording), and `F-7` (pre-confirmation `Continue +3 rounds` state-transition parentheticals). Parent performed self-edit invalidation and re-read `skills/persistent-mode/SKILL.md` after each edit wave.

## L-IMP-12: Wave 1 Task 2 Execute Skill Lifecycle Authoring Reference and Execute Agent Mirror
status: active
source: run issue-7-debrief-loop-efficiency, Task 2, 2027-01-02
links: L-REQ-25, L-REQ-26, L-NFR-5, L-CMP-7, L-INT-13

Updated `skills/persistent-execute/SKILL.md` (CRLF preserved, `+641` B), `skills/persistent-execute/references/lifecycle-authoring.md` (LF preserved, `57/85` lines, 4 required headings intact), and `agents/pm-execute.md` (LF preserved, `22` lines, strict 3-key frontmatter) to enforce the Path (a) 3-step pre-wave parent sequence (flush `execution.md` and `state.md` first, capture pre-wave snapshot second, dispatch wave workers third), require flat depth-1 `<old-ID> -> <new-ID>` supersession records in `execution.md`, defer untouched close-out (`6-review/`, `7-retro/`) link updates to terminal publish, and require explicit human authorization before any supersession narrowing an `elicit.md` obligation.

## L-IMP-13: Wave 1 Task 3 Verify and Review Skills Craft References and Agent Mirrors
status: active
source: run issue-7-debrief-loop-efficiency, Task 3, 2027-01-02
links: L-REQ-19, L-REQ-27, L-NFR-5, L-CMP-7, L-INT-12, L-INT-13

Updated Stage 5 artifacts `skills/persistent-verify/SKILL.md` (CRLF preserved, `+451` B), `skills/persistent-verify/references/test-procedures-and-vcrm.md` (LF preserved, `51/85` lines), and `agents/pm-verify.md` (LF preserved, `19` lines) to require re-validating strictly read-only "Try these 3 things" probes during final zero-edit confirmation with zero workspace mutations and zero self-exemption of nested coverage paths. Updated Stage 6 artifacts `skills/persistent-review/SKILL.md` (LF preserved, `+597` B), `skills/persistent-review/references/artifact-craft-qa.md` (LF preserved, `52/85` lines), and `agents/pm-review.md` (CRLF preserved, `23` lines) to tolerate expected active-to-superseded links inside untouched `docs/lifecycle/6-review/` and `docs/lifecycle/7-retro/` close-out files matching `execution.md`'s flat depth-1 supersession table while flagging unrecorded supersessions, unauthorized `elicit.md` narrowing, stale active-file links, or mutating Try-3 probes as findings.

## L-IMP-14: Wave 2 Task 4 Retro Skill RCA Reference Retro Agent and Setup Headroom Rules
status: active
source: run issue-7-debrief-loop-efficiency, Task 4, 2027-01-02
links: L-REQ-17, L-REQ-23, L-NFR-5, L-CMP-7, L-INT-12, L-DEC-7

Updated `skills/persistent-retro/SKILL.md` (LF, `8,129` B), `skills/persistent-retro/references/rca-and-known-issues.md` (LF, `56/85` lines), and `agents/pm-retro.md` (LF, `18` lines) to mandate fixed-budget (`<= 25` lines/round) per-circle Operator Journey Debrief entries in `retro.md` with strictly read-only Try-3 probes, streamlined single-entry path for `improve=0` or doc-only runs, and `[STAGE 7 BYPASSED - PROVISIONAL]` awareness. Updated `skills/persistent-setup/SKILL.md` (LF, `8,686` B) to change `Iterative polish` to `subagent improve=2 max-rounds=6` and enforce minimum `improve + 2` / recommended `5` (`improve == 0`) or `improve + 4` (`improve > 0`) headroom with warning on `< improve + 2`. Final cumulative 11-skill LF size measured `170,080` B (`<= 185,000` B).

## L-IMP-15: Wave 2 Task 5 User Guides and Skill Index Documentation Alignment
status: active
source: run issue-7-debrief-loop-efficiency, Task 5, 2027-01-02
links: L-REQ-23, L-NFR-6

Updated `docs/guide.md` (LF), `docs/skill-usage.md` (CRLF preserved), `docs/other-agents.md` (LF), and `SKILLS.md` (CRLF preserved) to align `improve + 2` minimum / `improve + 4` recommended headroom and `improve=2 max-rounds=6` templates, document Operator Journey Debrief, single final confirmation with `unconfirmed_circles`, depth-1 root-anchored `<root>/coverage/` and `<root>/htmlcov/` `F-full` exclusions, Path (a) 3-step ordering, Wave L flat supersession / Stage 6 untouched close-out tolerance, and Gemini `.toml` / Cursor `.mdc` inline invariant survival with zero U+2014 em dashes or BOM.

## L-IMP-16: Wave 3 Task 6 Release Metadata Manifests Changelog and Companion Page Sync
status: active
source: run issue-7-debrief-loop-efficiency, Task 6, 2027-01-02
links: L-NFR-6, L-INT-14, L-TST-30

Synchronized version `0.11.0` (`Tag: v0.11.0`, date `2027-01-02`) across `RELEASE-INFO.txt`, `.claude-plugin/plugin.json`, `.cursor-plugin/plugin.json`, `gemini-extension.json`, `CITATION.cff`, `CHANGELOG.md`, `README.md`, and `docs/index.html` (all pure LF, zero BOM, zero U+2014), preserving `It describes v0.6.0.` paper scope notes and exact `scripts/sync_version.py` match counts, passing `python scripts/check_release.py` (`release gate: PASS`).

## L-IMP-17: Wave 3 Task 7 Operator-Approved AEL System Contract Update
status: active
source: run issue-7-debrief-loop-efficiency, Task 7, 2027-01-02
links: L-REQ-31, L-NFR-4, L-NFR-6, L-TST-29

Following explicit operator pre-approval of the exact 3-block diff in `plan.md`, updated `cross_stage_rules`, `wave_parallel_execute`, and `guided_prompt_setup` in `.ael/system.k` (pure LF, zero U+2014) while keeping `.ael/ael.pins`, `tests/test_install.py`, and `tests/test_sync_version.py` byte-identical, passing `ael --no-daemon check --strict --allow-spec-edit` (`36 entities`, `0 errors, 0 warnings`, `27/27` public Python symbols covered, `14/14` anchors resolved).

## L-IMP-18: Wave 4 Task 8 Setup Fixture Updates and Deterministic Issue 7 Hardening Suite
status: active
source: run issue-7-debrief-loop-efficiency, Task 8, 2027-01-02
links: L-REQ-23, L-REQ-28, L-REQ-29, L-NFR-5, L-NFR-6, L-CMP-8, L-INT-14, L-TST-21, L-TST-22, L-TST-23, L-TST-24, L-TST-25, L-TST-26, L-TST-27

Updated `tests/test_setup_fixtures.py` (LF) to `improve + 2` minimum / `5` or `improve + 4` recommended headroom and `improve=2 max-rounds=6`, and created `tests/test_issue7_fixtures.py` (LF, Python 3.9+ stdlib plus `pytest` only, honoring `PM_ISSUE7_ROOT`) implementing 6 paired positive/negative contract and evaluator suites plus 7-host `install.py` Gemini `.toml` (`tomllib.loads`) and Cursor `.mdc` invariant survival tests. Verified 7/7 fail-first temp-copy seeded mutations exited 1 (cleaned), targeted 15 passed, and full pytest suite 96 passed in 6.06s. Round 2 `Task R2-2` hardened `tests/test_issue7_fixtures.py` for `F-3` (pre-mutation `unconfirmed_circles == 2` snapshot, `Finish DONE` refusal + `yellow` `Accept known issues`, `blocked_cap_unconfirmed`, and `F-1`/`F-2`/`F-7` contract locks) and `F-6` (`posixpath.normpath` and opt-out validation hardening), with 6/6 fail-first temp-copy witnesses exiting 1 (cleaned) and full pytest 96 passed.

## L-IMP-19: Wave L Lifecycle Drift Closure and Master VCRM Authoring
status: active
source: run issue-7-debrief-loop-efficiency, Wave L, 2027-01-02
links: L-REQ-30, L-NFR-6, L-TST-28

Executed sequential Stage 4 `Wave L` lifecycle updates across 20 working files under `docs/lifecycle/` (`docs/lifecycle/1-elicit/index.md`, `docs/lifecycle/1-elicit/scope/issue7-scope.md`, `docs/lifecycle/1-elicit/use-cases/issue7-use-cases.md`, `docs/lifecycle/2-research/index.md`, `docs/lifecycle/2-research/issue7-trade-studies.md`, `docs/lifecycle/3-plan/architecture/components/issue7-components.md`, `docs/lifecycle/3-plan/architecture/decisions/issue7-decisions.md`, `docs/lifecycle/3-plan/architecture/interfaces/issue7-interfaces.md`, `docs/lifecycle/3-plan/index.md`, `docs/lifecycle/3-plan/nfr/issue7-budgets-and-hygiene.md`, `docs/lifecycle/3-plan/requirements/issue7-debrief-and-loop.md`, `docs/lifecycle/3-plan/requirements/issue7-fingerprint-and-release.md`, `docs/lifecycle/4-execute/index.md`, `docs/lifecycle/4-execute/issue7-implementation.md`, `docs/lifecycle/5-verify/index.md`, `docs/lifecycle/5-verify/procedures/issue7-verification.md`, `docs/lifecycle/architecture.md`, `docs/lifecycle/prd.md`, `docs/lifecycle/research.md`, and `docs/lifecycle/test-procedure.md`), closing the four `research.md` `intentional deviation` rows, authoring `v0.11.0` master-doc maps (`<= 200` lines each) and Master VCRM columns 1 to 4 (`- | pending | -` on new rows while preserving columns 5 to 7 on existing rows), maintaining `ux: absent` in `docs/lifecycle/index.md` with zero `ux.md` or `docs/project/` edits, and completing Round 2 Wave L remediation (`F-4` verification methods/preconditions/teardown on `L-TST-21` to `L-TST-30`, `F-5` `L-IMP-19` bidirectional trace, `F-8` in-place EARS phrasing polish on `L-REQ-17` and `L-REQ-31`, and `F-9` core 7-stage loop runtime flow topology item in `docs/lifecycle/architecture.md`).
