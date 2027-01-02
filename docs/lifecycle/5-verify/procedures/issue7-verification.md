<!-- Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE. -->
<!-- SPDX-License-Identifier: MPL-2.0 -->

# Issue 7 Verification Procedures

## L-TST-21: Verify Operator Journey Debrief Retro Budget Provisional Fallback and Read-Only Try-3 Probes
status: active
source: run issue-7-debrief-loop-efficiency, REQ-1 to REQ-4, 2027-01-02
links: L-UC-4, L-UC-5, L-REQ-16, L-REQ-17, L-REQ-18, L-REQ-19, L-INT-12, L-IMP-11, L-IMP-13, L-IMP-14, L-IMP-18

- V-Level: `Unit` (REQ-1, REQ-2, REQ-3) and `Integration` (REQ-4)
- Method: Test (T)
- Preconditions: Clean repo checkout with Python 3.9+ stdlib and `pytest` available; Stage 5/7 skill, craft reference, and agent mirror files present.
- Command: `python -m pytest -q tests/test_issue7_fixtures.py -k test_operator_journey_debrief_retro_budget_provisional_fallback_and_readonly_try3`
- Oracle: Confirms `skills/persistent-mode/SKILL.md`, `skills/persistent-retro/SKILL.md`, `agents/pm-retro.md`, `skills/persistent-retro/references/rca-and-known-issues.md`, `skills/persistent-verify/SKILL.md`, `agents/pm-verify.md`, and `skills/persistent-verify/references/test-procedures-and-vcrm.md` enforce unconditional grouped `Before -> After -> Why` Operator Journey Debrief, autonomous tradeoffs/deferred items, `<= 25`-line `retro.md` round budget, `improve=0`/doc-only streamlined single-entry path, `[STAGE 7 BYPASSED - PROVISIONAL]` fallback, and strictly read-only Try-3 probes re-validated during final confirmation; negative controls reject missing sections, probe count `!= 3`, mutating commands (`rm -rf`, `git reset`, `pip install`, `sed -i`, `>`, `install.py --force`), unlabeled early-stop bypass, and over-budget `retro.md` entries.
- Fail-first witness: Seeded temp-copy mutation removing `Before -> After -> Why`, `[STAGE 7 BYPASSED - PROVISIONAL]`, streamlined path, or Try-3 confirmation clause under `PM_ISSUE7_ROOT` exits 1.
- Teardown: Delete temporary `PM_ISSUE7_ROOT` witness copies under the system temporary directory on exit; zero repository writes.

## L-TST-22: Verify Single Final Confirmation Pass Unconfirmed Circles Cold-Start Resume and Gate Lights
status: active
source: run issue-7-debrief-loop-efficiency, REQ-5 to REQ-7, L-UC-next-1, L-UC-next-2, 2027-01-02
links: L-UC-4, L-UC-5, L-REQ-20, L-REQ-21, L-REQ-22, L-INT-11, L-DEC-7, L-IMP-11, L-IMP-18

- V-Level: `Integration` (REQ-5) and `Acceptance` (REQ-6, REQ-7, L-UC-4, L-UC-5)
- Method: Test (T)
- Preconditions: Clean repo checkout with Python 3.9+ stdlib and `pytest` available; `skills/persistent-mode/SKILL.md`, `tests/test_issue7_fixtures.py`, and `tests/test_lifecycle_fixtures.py` present.
- Command: `python -m pytest -q tests/test_issue7_fixtures.py tests/test_lifecycle_fixtures.py -k "improve_single_final_confirmation or every_finish_done"`
- Oracle: Confirms two-phase Case A runs `improve=2, max_rounds=6` in `improve + 2` (`4`) clean rounds with direct intermediate `Plan` transitions (`unconfirmed_circles` incrementing `1 -> 2`) and one final zero-edit confirmation pass resetting `unconfirmed_circles = 0` on `DONE` (`green`), early saturation at R1 closes in 2 rounds, cap hits and cold-start `BLOCKED` resumes while `needs_confirmation_pass == true` or `unconfirmed_circles > 0` persist `unconfirmed_circles`, withdraw `Finish DONE` (even on matching `blocked_fingerprint`), keep `BLOCKED` (`red`), permit unconfirmed closure only via explicit `Accept known issues` (`yellow`, `accepted_known_issues: true`), reject confirmation fingerprint drift, and preserve all 3 pinned post-confirmation `Finish DONE` terminal gate lines.
- Fail-first witness: Seeded temp-copy mutation allowing `Finish DONE` while `unconfirmed_circles > 0` or deleting a pinned `Finish DONE` line under `PM_ISSUE7_ROOT` exits 1.
- Teardown: Delete temporary `PM_ISSUE7_ROOT` witness copies under the system temporary directory on exit; zero repository writes.

## L-TST-23: Verify Improve Plus Two and Improve Plus Four Headroom Across Setup Skill Guide and Fixtures
status: active
source: run issue-7-debrief-loop-efficiency, REQ-8, 2027-01-02
links: L-UC-4, L-REQ-23, L-IMP-14, L-IMP-15, L-IMP-18

- V-Level: `Integration`
- Method: Test (T)
- Preconditions: Clean repo checkout with Python 3.9+ stdlib and `pytest` available; `skills/persistent-setup/SKILL.md`, `docs/guide.md`, `tests/test_setup_fixtures.py`, and `tests/test_issue7_fixtures.py` present.
- Command: `python -m pytest -q tests/test_setup_fixtures.py tests/test_issue7_fixtures.py -k "headroom or setup_skill_contract or improve_single_final_confirmation"`
- Oracle: Confirms `compute_recommended_max_rounds` returns `(5, 2)`, `(5, 3)`, `(6, 4)`, `(7, 5)` for `improve=0..3`, `Iterative polish` preset uses `subagent improve=2 max-rounds=6` across `skills/persistent-setup/SKILL.md`, `docs/guide.md`, and `tests/test_setup_fixtures.py`, warning fires whenever `max-rounds < improve + 2`, and zero stale `2 * (1 + improve)` or `improve=2 max-rounds=8` strings remain.
- Fail-first witness: Seeded temp-copy mutation restoring `2 * (1 + improve) + 2` or `max-rounds=8` in `skills/persistent-setup/SKILL.md` exits 1.
- Teardown: Delete temporary witness copies under the system temporary directory on exit; zero repository writes.

## L-TST-24: Verify Depth-1 Real-Directory Root-Anchored Coverage and Htmlcov F-Full Exclusions
status: active
source: run issue-7-debrief-loop-efficiency, REQ-9, 2027-01-02
links: L-UC-4, L-REQ-24, L-INT-13, L-IMP-11, L-IMP-18

- V-Level: `Integration`
- Method: Test (T)
- Preconditions: Clean repo checkout with `git`, Python 3.9+ stdlib, and `pytest` available; `skills/persistent-mode/SKILL.md` and `tests/test_issue7_fixtures.py` present.
- Command: `git -C . -c core.quotePath=false ls-files -o -i --exclude-standard -z` and `python -m pytest -q tests/test_issue7_fixtures.py -k test_ffull_root_anchored_coverage_and_htmlcov_exclusions`
- Oracle: Confirms live `git -C . -c core.quotePath=false ls-files -o -i --exclude-standard -z` exits 0 and depth-1 exact lowercase real directories `<root>/coverage/` and `<root>/htmlcov/` are excluded from untracked/ignored `F-full` fingerprints while `docs/lifecycle/5-verify/coverage/*`, `packages/*/coverage/*`, `services/*/htmlcov/*`, uppercase `<root>/Coverage/*` and `<root>/HTMLCOV/*`, symlinks/junctions at `<root>/coverage` or `<root>/htmlcov`, and tracked `coverage/*` remain hashed (tracked excludes `.persistent-mode/` only), pre-run human opt-out is permitted for specific `.vscode/`/`.idea/` IDE files or nested coverage paths (excluding `dist/`, `build/`, `.claude/`, `.zcode/`, `.venv/`, `node_modules/`, and traversal paths), and mid-run agent self-exemption raises a violation; asserts matching contract clauses in `skills/persistent-mode/SKILL.md`.
- Fail-first witness: Running `git ls-files -o -i` without `--exclude-standard -z` exits 128, and seeded temp-copy mutation stripping the non-dereferencing symlink guard or exact lowercase anchor from `skills/persistent-mode/SKILL.md` under `PM_ISSUE7_ROOT` exits 1.
- Teardown: Delete temporary `PM_ISSUE7_ROOT` witness copies under the system temporary directory on exit; zero repository writes.

## L-TST-25: Verify Stage 4 Path A Three-Step Ordering and Stage 6 Wave L Untouched Close-Out Link Tolerance
status: active
source: run issue-7-debrief-loop-efficiency, REQ-10 to REQ-12, 2027-01-02
links: L-REQ-25, L-REQ-26, L-REQ-27, L-INT-13, L-IMP-11, L-IMP-12, L-IMP-13, L-IMP-18

- V-Level: `Integration`
- Method: Test (T)
- Preconditions: Clean repo checkout with Python 3.9+ stdlib and `pytest` available; all 7 Stage 4 and Stage 6 skill, reference, and agent files plus `tests/test_issue7_fixtures.py` present.
- Command: `python -m pytest -q tests/test_issue7_fixtures.py -k test_stage4_path_a_ordering_and_stage6_wave_l_supersession_tolerance`
- Oracle: Confirms Path (a) ordering `("flush_run_artifacts", "capture_snapshot", "dispatch_workers")` produces zero false-positive `stray_edit` while out-of-order snapshot-before-flush triggers `stray_edit` on `execution.md` and `state.md`; confirms flat depth-1 `<old-ID> -> <new-ID>` records in `execution.md` tolerate active-to-superseded links inside untouched `docs/lifecycle/6-review/` and `docs/lifecycle/7-retro/` pending Close-Out Publish while flagging unrecorded supersessions, chained/nested records, stale active-file links (`3-plan/`, `prd.md`), normalized traversal spoofing (`docs/lifecycle/6-review/../3-plan/*`), and unauthorized `elicit.md` narrowing (`elicit_gap`) as `MAJOR`; asserts exact clauses across all 7 Stage 4 / Stage 6 skill, reference, and agent files.
- Fail-first witness: Seeded temp-copy mutation dropping the 3-step ordering clause from `skills/persistent-execute/SKILL.md` or close-out tolerance clause from `artifact-craft-qa.md` under `PM_ISSUE7_ROOT` exits 1.
- Teardown: Delete temporary `PM_ISSUE7_ROOT` witness copies under the system temporary directory on exit; zero repository writes.

## L-TST-26: Verify Orchestrator LF Byte Cap Worst-Case CRLF Envelope and Cross-Skill Reload Budget
status: active
source: run issue-7-debrief-loop-efficiency, REQ-13, 2027-01-02
links: L-NFR-5, L-CMP-6, L-CMP-8, L-DEC-6, L-IMP-11, L-IMP-12, L-IMP-13, L-IMP-14, L-IMP-18

- V-Level: `System`
- Method: Analysis (A) + Test (T)
- Preconditions: Clean repo checkout with Python 3.9+ stdlib and `pytest` available; all 11 `skills/*/SKILL.md` and 13 `skills/*/references/*.md` files present.
- Command: `python -m pytest -q tests/test_issue7_fixtures.py -k test_orchestrator_size_crlf_envelope_and_cross_skill_budget`
- Oracle: Confirms `skills/persistent-mode/SKILL.md` is `<= 66,000` B LF, worst-case CRLF `lf_bytes + newline_count <= 76,800` B, pure LF, zero BOM, zero U+2014, zero `skills/persistent-mode/references/`, cumulative 11-skill LF sum `<= 185,000` B, and all 13 `skills/*/references/*.md` files are `<= 85` lines, pure LF, zero BOM, zero U+2014, with all 4 required headings; paired negative controls prove each budget and hygiene guard rejects violations.
- Fail-first witness: Seeded temp-copy mutation padding `skills/persistent-mode/SKILL.md` past `66,000` B LF or inserting `\r\n` under `PM_ISSUE7_ROOT` exits 1.
- Teardown: Delete temporary `PM_ISSUE7_ROOT` witness copies under the system temporary directory on exit; zero repository writes.

## L-TST-27: Verify Full Nine-Module Pytest Suite and Seven-Host Gemini TOML Cursor MDC Invariant Survival
status: active
source: run issue-7-debrief-loop-efficiency, REQ-14, REQ-15, 2027-01-02
links: L-REQ-28, L-REQ-29, L-CMP-8, L-INT-14, L-IMP-11, L-IMP-18

- V-Level: `Integration` (REQ-14) and `System` (REQ-15)
- Method: Test (T)
- Preconditions: Clean repo checkout with Python 3.9+ stdlib, `pytest`, and `install.py` available; all 9 pytest modules present; writable `tmp_path` outside the repository.
- Command: `python -m pytest -q tests/test_issue7_fixtures.py -k test_seven_host_install_and_transform_invariant_survival` and `python -m pytest -q`
- Oracle: Confirms real `install.py` installs and uninstalls cleanly across all 5 native hosts (`claude`, `zcode`, `openclaw`, `copilot`, `codex`) and both transform hosts (`gemini` `.toml` parsed by stdlib `tomllib.loads` and `cursor` `.mdc`) in `tmp_path` preserving every `CORE_ISSUE7_INVARIANTS` token verbatim with zero `## Appendix: references/` in `persistent-mode`; confirms full pytest suite across all 9 test modules exits 0 with zero regressions and stdlib-only imports in `tests/test_issue7_fixtures.py`.
- Fail-first witness: Seeded temp-copy mutation removing `<root>/htmlcov/` from `skills/persistent-mode/SKILL.md` under `PM_ISSUE7_ROOT` causes transform invariant survival check to exit 1.
- Teardown: `pytest` removes `tmp_path` install targets on exit; delete any temporary `PM_ISSUE7_ROOT` witness copies; zero repository or host directory writes.

## L-TST-28: Verify Wave L Lifecycle Drift Closure Index Anchors and Master VCRM Completeness
status: active
source: run issue-7-debrief-loop-efficiency, REQ-16, 2027-01-02
links: L-REQ-30, L-NFR-6, L-IMP-19

- V-Level: `System`
- Method: Inspection (I)
- Preconditions: Stage 4 `Wave L` lifecycle updates written under `docs/lifecycle/`; Python 3.9+ stdlib and `git` available.
- Command: Stage 5 10-point lifecycle index, master-doc, and Master VCRM verification check plus `git diff -- docs/project/`
- Oracle: Confirms every master document (`prd.md`, `research.md`, `architecture.md`, `test-procedure.md`) is `<= 200` lines, link-only, and updated to `v0.11.0`, every new topic file is `<= 300` lines and `<= 15` entries, every stage index row link and GitHub heading anchor slug resolves cleanly, every active `L-UC`/`L-REQ`/`L-NFR` has a 7-column Master VCRM row (with `- | pending | -` initial close-out cells on new rows and unchanged columns 5 to 7 on existing rows), `ux.md` is absent, `ux: absent` is preserved in `docs/lifecycle/index.md`, all lifecycle files are pure LF with zero BOM / U+2014 / joint ISO / local paths, and `git diff -- docs/project/` is empty.
- Fail-first witness: Removing one active `L-REQ` row from a temp copy of `docs/lifecycle/test-procedure.md` Master VCRM fails VCRM completeness inspection (exit 1).
- Teardown: Delete temporary inspection copies under the system temporary directory on exit; read-only inspection leaves repository untouched.

## L-TST-29: Verify Operator-Approved AEL System Contract Pre-Commit Strict Check and Pin Integrity
status: active
source: run issue-7-debrief-loop-efficiency, REQ-17, 2027-01-02
links: L-REQ-31, L-NFR-4, L-IMP-17

- V-Level: `Acceptance`
- Method: Test (T)
- Preconditions: Explicit operator approval recorded for `.ael/system.k` diff; `ael` CLI and `git` available on PATH; `.ael/ael.pins`, `tests/test_install.py`, and `tests/test_sync_version.py` unmodified.
- Command: `ael --no-daemon check --strict --allow-spec-edit` and `git diff -- .ael/ael.pins tests/test_install.py tests/test_sync_version.py`
- Oracle: Confirms `.ael/system.k` contains the operator-approved `v0.11.0` contract updates (`improve + 2`, `improve + 4`, `unconfirmed_circles`, `Operator Journey Debrief`, `<root>/coverage/`, `<= 66,000 bytes LF`), `.ael/ael.pins`, `tests/test_install.py`, and `tests/test_sync_version.py` have empty `git diff`, and `ael --no-daemon check --strict --allow-spec-edit` exits 0 (`36 entities`, `0 errors, 0 warnings`, `27/27` symbols, `14/14` anchors; unflagged `ael --no-daemon check --strict` exits 0 post-commit).
- Fail-first witness: Running unflagged `ael --no-daemon check --strict` on uncommitted `.ael/system.k` exits non-zero.
- Teardown: Delete any temporary witness copies under the system temporary directory on exit; read-only `ael` check leaves repository untouched.

## L-TST-30: Verify Release Gate Parity Per-File EOL Hygiene and Installer Dry-Run
status: active
source: run issue-7-debrief-loop-efficiency, REQ-18, 2027-01-02
links: L-NFR-6, L-IMP-15, L-IMP-16, L-IMP-17, L-IMP-18

- V-Level: `Acceptance`
- Method: Test (T) + Demonstration (D)
- Preconditions: Clean repo checkout with Python 3.9+ stdlib and `pytest` available; `0.11.0` version metadata synchronized across manifests, `CHANGELOG.md`, `CITATION.cff`, `README.md`, and `docs/index.html`.
- Command: `python scripts/check_release.py` and `python install.py --agent all --with-agents --dry-run` and `python -m pytest -q`
- Oracle: Confirms `python scripts/check_release.py` exits 0 (`release gate: PASS`) verifying `0.11.0` parity across `RELEASE-INFO.txt`, plugin manifests, `CHANGELOG.md`, `CITATION.cff`, `README.md`, and `docs/index.html`, exact 11 skills / 8 agents / 13 references, zero U+2014 / BOM / joint ISO / secrets / local paths, exact per-file LF/CRLF preservation, `python install.py --agent all --with-agents --dry-run` exits 0, and full `pytest` exits 0 with zero regressions.
- Fail-first witness: Bumping `gemini-extension.json` to `0.10.0` in a temp copy and running `scripts/check_release.py` exits 1 (`version mismatch`).
- Teardown: Delete temporary witness copies under the system temporary directory on exit; dry-run installer and release gate leave repository and host directories untouched.
