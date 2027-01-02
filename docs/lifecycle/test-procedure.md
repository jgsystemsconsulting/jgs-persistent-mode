<!-- Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE. -->
<!-- SPDX-License-Identifier: MPL-2.0 -->

# Test Procedure and Master VCRM

Index reference: [Stage 5 Verify](5-verify/index.md)

## Test Strategy and V-Levels

Verification follows an ISO 15288 V-model progression across four levels mapped directly to requirements, non-functional constraints, and use cases:
- **Unit:** Frontmatter, hygiene, archetype/capability inventory, five-lens/challenger/market contracts, elevate-first scoring, and Operator Journey Debrief / `retro.md` budget / provisional fallback / read-only Try-3 probe contracts.
- **Integration:** Thin `persistent-mode` dispatch hook compatibility, `.persistent-mode/evolve/` artifact emission and `--out` protected-path guard, two-phase Case A intermediate transitions, `improve + 2` / `improve + 4` setup headroom, depth-1 root-anchored `<root>/coverage/` and `<root>/htmlcov/` `F-full` exclusions, Path (a) 3-step ordering, Stage 6 `Wave L` untouched close-out link tolerance, and real 7-host `install.py` native + Gemini `.toml` / Cursor `.mdc` invariant survival checks in temporary directories.
- **System:** Full pytest suite across all 9 test modules, orchestrator LF (`<= 66,000` B) / worst-case CRLF (`<= 76,800` B) / cumulative 11-skill (`<= 185,000` B) budgets, stdlib-only AST import audit, 10-point lifecycle/VCRM inspection, pinned test preservation, exact LF/CRLF preservation, license headers, and prose hygiene.
- **Acceptance:** Report-only vs batch-approved recursive state machine, single final zero-edit confirmation pass with `unconfirmed_circles` and `red`/`yellow`/`green` gates, `scripts/check_release.py` `v0.11.0` release parity across all version targets, and operator-approved `ael --no-daemon check --strict --allow-spec-edit` pre-commit contract verification (`36` entities, `27/27` symbols, `14/14` anchors; unflagged `ael --no-daemon check --strict` post-commit).

## Test Environment, Fixtures and Prerequisites

- Python 3.9+ standard library plus `pytest`, `git`, and the `ael` CLI (`ael --no-daemon check --strict --allow-spec-edit` pre-commit after operator approval; unflagged `ael --no-daemon check --strict` post-commit).
- All installer, transform, and fail-first witness mutations run strictly inside temporary directories (`tmp_path`, `PM_EVOLVE_ROOT=<tmp>`, or `PM_ISSUE7_ROOT=<tmp>`); live host directories and `.ael/ael.pins` are never mutated during test runs.
- Existing pinned test methods in `tests/test_install.py` and `tests/test_sync_version.py` remain byte-identical; v0.11.0 issue #7 checks reside in `tests/test_issue7_fixtures.py` and updated `tests/test_setup_fixtures.py`.

## Master VCRM

| Req / UC / NFR ID | V-Level | L-TST ID | Procedure | Coverage | Last Result | Last Run |
| --- | --- | --- | --- | --- | --- | --- |
| L-UC-1 | Acceptance | L-TST-17 | [evolve-verification-r2](5-verify/procedures/evolve-verification-r2.md#l-tst-17-verify-report-only-and-recursive-state-machine-with-direct-skill-clauses) | [evolve-coverage.md](5-verify/coverage/evolve-coverage.md) | PASS | 2026-12-29 |
| L-UC-2 | Acceptance | L-TST-17 | [evolve-verification-r2](5-verify/procedures/evolve-verification-r2.md#l-tst-17-verify-report-only-and-recursive-state-machine-with-direct-skill-clauses) | [evolve-coverage.md](5-verify/coverage/evolve-coverage.md) | PASS | 2026-12-29 |
| L-UC-3 | Integration | L-TST-9 | [evolve-verification](5-verify/procedures/evolve-verification.md#l-tst-9-verify-agent-mirror-seven-host-installer-and-ci-parity) | [evolve-coverage.md](5-verify/coverage/evolve-coverage.md) | PASS | 2026-12-29 |
| L-UC-3 | Acceptance | L-TST-11 | [evolve-verification](5-verify/procedures/evolve-verification.md#l-tst-11-verify-release-metadata-documentation-and-gate-parity) | [evolve-coverage.md](5-verify/coverage/evolve-coverage.md) | PASS | 2026-12-29 |
| L-REQ-1 | Unit | L-TST-1 | [evolve-verification](5-verify/procedures/evolve-verification.md#l-tst-1-verify-evolve-skill-frontmatter-and-hygiene-contract) | [evolve-coverage.md](5-verify/coverage/evolve-coverage.md) | PASS | 2026-12-29 |
| L-REQ-3 | Unit | L-TST-3 | [evolve-verification](5-verify/procedures/evolve-verification.md#l-tst-3-verify-archetype-detection-and-capability-inventory-contract) | [evolve-coverage.md](5-verify/coverage/evolve-coverage.md) | PASS | 2026-12-29 |
| L-REQ-4 | Unit | L-TST-4 | [evolve-verification](5-verify/procedures/evolve-verification.md#l-tst-4-verify-five-lenses-challenger-and-bounded-market-contract) | [evolve-coverage.md](5-verify/coverage/evolve-coverage.md) | PASS | 2026-12-29 |
| L-REQ-7 | Acceptance | L-TST-17 | [evolve-verification-r2](5-verify/procedures/evolve-verification-r2.md#l-tst-17-verify-report-only-and-recursive-state-machine-with-direct-skill-clauses) | [evolve-coverage.md](5-verify/coverage/evolve-coverage.md) | PASS | 2026-12-29 |
| L-REQ-9 | Integration | L-TST-9 | [evolve-verification](5-verify/procedures/evolve-verification.md#l-tst-9-verify-agent-mirror-seven-host-installer-and-ci-parity) | [evolve-coverage.md](5-verify/coverage/evolve-coverage.md) | PASS | 2026-12-29 |
| L-REQ-10 | System | L-TST-10 | [evolve-verification](5-verify/procedures/evolve-verification.md#l-tst-10-verify-full-pytest-suite-and-pinned-test-preservation) | [evolve-coverage.md](5-verify/coverage/evolve-coverage.md) | PASS | 2026-12-29 |
| L-REQ-11 | Acceptance | L-TST-11 | [evolve-verification](5-verify/procedures/evolve-verification.md#l-tst-11-verify-release-metadata-documentation-and-gate-parity) | [evolve-coverage.md](5-verify/coverage/evolve-coverage.md) | PASS | 2026-12-29 |
| L-REQ-12 | Integration | L-TST-14 | [evolve-verification-r2](5-verify/procedures/evolve-verification-r2.md#l-tst-14-verify-persistent-mode-thin-dispatch-hook-and-non-flag-fallthrough-contract) | [evolve-coverage.md](5-verify/coverage/evolve-coverage.md) | PASS | 2026-12-29 |
| L-REQ-13 | Unit | L-TST-15 | [evolve-verification-r2](5-verify/procedures/evolve-verification-r2.md#l-tst-15-verify-track-tags-tier-first-ranking-elevate-first-scoring-and-priority-tiers) | [evolve-coverage.md](5-verify/coverage/evolve-coverage.md) | PASS | 2026-12-29 |
| L-REQ-14 | Integration | L-TST-16 | [evolve-verification-r2](5-verify/procedures/evolve-verification-r2.md#l-tst-16-verify-evolve-artifacts-reconciliation-hardened-output-guard-and-direct-skill-clauses) | [evolve-coverage.md](5-verify/coverage/evolve-coverage.md) | PASS | 2026-12-29 |
| L-REQ-15 | Integration | L-TST-18 | [evolve-verification-r2](5-verify/procedures/evolve-verification-r2.md#l-tst-18-verify-lifecycle-read-cap-cleared-bmad-prerequisite-and-direct-skill-clauses) | [evolve-coverage.md](5-verify/coverage/evolve-coverage.md) | PASS | 2026-12-29 |
| L-NFR-3 | System | L-TST-19 | [evolve-verification-r2](5-verify/procedures/evolve-verification-r2.md#l-tst-19-verify-line-endings-license-headers-stdlib-only-imports-and-filtered-prose-hygiene) | [evolve-coverage.md](5-verify/coverage/evolve-coverage.md) | PASS | 2026-12-29 |
| L-NFR-4 | Acceptance | L-TST-20 | [evolve-verification-r2](5-verify/procedures/evolve-verification-r2.md#l-tst-20-verify-pre-commit-allow-spec-edit-ael-contract-and-verifier-pin-integrity) | [evolve-coverage.md](5-verify/coverage/evolve-coverage.md) | PASS | 2026-12-29 |
| L-UC-4 | Acceptance | L-TST-22 | [issue7-verification](5-verify/procedures/issue7-verification.md#l-tst-22-verify-single-final-confirmation-pass-unconfirmed-circles-cold-start-resume-and-gate-lights) | [issue7-coverage.md](5-verify/coverage/issue7-coverage.md) | PASS | 2027-01-02 |
| L-UC-5 | Acceptance | L-TST-22 | [issue7-verification](5-verify/procedures/issue7-verification.md#l-tst-22-verify-single-final-confirmation-pass-unconfirmed-circles-cold-start-resume-and-gate-lights) | [issue7-coverage.md](5-verify/coverage/issue7-coverage.md) | PASS | 2027-01-02 |
| L-REQ-16 | Unit | L-TST-21 | [issue7-verification](5-verify/procedures/issue7-verification.md#l-tst-21-verify-operator-journey-debrief-retro-budget-provisional-fallback-and-read-only-try-3-probes) | [issue7-coverage.md](5-verify/coverage/issue7-coverage.md) | PASS | 2027-01-02 |
| L-REQ-17 | Unit | L-TST-21 | [issue7-verification](5-verify/procedures/issue7-verification.md#l-tst-21-verify-operator-journey-debrief-retro-budget-provisional-fallback-and-read-only-try-3-probes) | [issue7-coverage.md](5-verify/coverage/issue7-coverage.md) | PASS | 2027-01-02 |
| L-REQ-18 | Unit | L-TST-21 | [issue7-verification](5-verify/procedures/issue7-verification.md#l-tst-21-verify-operator-journey-debrief-retro-budget-provisional-fallback-and-read-only-try-3-probes) | [issue7-coverage.md](5-verify/coverage/issue7-coverage.md) | PASS | 2027-01-02 |
| L-REQ-19 | Integration | L-TST-21 | [issue7-verification](5-verify/procedures/issue7-verification.md#l-tst-21-verify-operator-journey-debrief-retro-budget-provisional-fallback-and-read-only-try-3-probes) | [issue7-coverage.md](5-verify/coverage/issue7-coverage.md) | PASS | 2027-01-02 |
| L-REQ-20 | Integration | L-TST-22 | [issue7-verification](5-verify/procedures/issue7-verification.md#l-tst-22-verify-single-final-confirmation-pass-unconfirmed-circles-cold-start-resume-and-gate-lights) | [issue7-coverage.md](5-verify/coverage/issue7-coverage.md) | PASS | 2027-01-02 |
| L-REQ-21 | Acceptance | L-TST-22 | [issue7-verification](5-verify/procedures/issue7-verification.md#l-tst-22-verify-single-final-confirmation-pass-unconfirmed-circles-cold-start-resume-and-gate-lights) | [issue7-coverage.md](5-verify/coverage/issue7-coverage.md) | PASS | 2027-01-02 |
| L-REQ-22 | Acceptance | L-TST-22 | [issue7-verification](5-verify/procedures/issue7-verification.md#l-tst-22-verify-single-final-confirmation-pass-unconfirmed-circles-cold-start-resume-and-gate-lights) | [issue7-coverage.md](5-verify/coverage/issue7-coverage.md) | PASS | 2027-01-02 |
| L-REQ-23 | Integration | L-TST-23 | [issue7-verification](5-verify/procedures/issue7-verification.md#l-tst-23-verify-improve-plus-two-and-improve-plus-four-headroom-across-setup-skill-guide-and-fixtures) | [issue7-coverage.md](5-verify/coverage/issue7-coverage.md) | PASS | 2027-01-02 |
| L-REQ-24 | Integration | L-TST-24 | [issue7-verification](5-verify/procedures/issue7-verification.md#l-tst-24-verify-depth-1-real-directory-root-anchored-coverage-and-htmlcov-f-full-exclusions) | [issue7-coverage.md](5-verify/coverage/issue7-coverage.md) | PASS | 2027-01-02 |
| L-REQ-25 | Integration | L-TST-25 | [issue7-verification](5-verify/procedures/issue7-verification.md#l-tst-25-verify-stage-4-path-a-three-step-ordering-and-stage-6-wave-l-untouched-close-out-link-tolerance) | [issue7-coverage.md](5-verify/coverage/issue7-coverage.md) | PASS | 2027-01-02 |
| L-REQ-26 | Integration | L-TST-25 | [issue7-verification](5-verify/procedures/issue7-verification.md#l-tst-25-verify-stage-4-path-a-three-step-ordering-and-stage-6-wave-l-untouched-close-out-link-tolerance) | [issue7-coverage.md](5-verify/coverage/issue7-coverage.md) | PASS | 2027-01-02 |
| L-REQ-27 | Integration | L-TST-25 | [issue7-verification](5-verify/procedures/issue7-verification.md#l-tst-25-verify-stage-4-path-a-three-step-ordering-and-stage-6-wave-l-untouched-close-out-link-tolerance) | [issue7-coverage.md](5-verify/coverage/issue7-coverage.md) | PASS | 2027-01-02 |
| L-REQ-28 | Integration | L-TST-27 | [issue7-verification](5-verify/procedures/issue7-verification.md#l-tst-27-verify-full-nine-module-pytest-suite-and-seven-host-gemini-toml-cursor-mdc-invariant-survival) | [issue7-coverage.md](5-verify/coverage/issue7-coverage.md) | PASS | 2027-01-02 |
| L-REQ-29 | System | L-TST-27 | [issue7-verification](5-verify/procedures/issue7-verification.md#l-tst-27-verify-full-nine-module-pytest-suite-and-seven-host-gemini-toml-cursor-mdc-invariant-survival) | [issue7-coverage.md](5-verify/coverage/issue7-coverage.md) | PASS | 2027-01-02 |
| L-REQ-30 | System | L-TST-28 | [issue7-verification](5-verify/procedures/issue7-verification.md#l-tst-28-verify-wave-l-lifecycle-drift-closure-index-anchors-and-master-vcrm-completeness) | [issue7-coverage.md](5-verify/coverage/issue7-coverage.md) | PASS | 2027-01-02 |
| L-REQ-31 | Acceptance | L-TST-29 | [issue7-verification](5-verify/procedures/issue7-verification.md#l-tst-29-verify-operator-approved-ael-system-contract-pre-commit-strict-check-and-pin-integrity) | [issue7-coverage.md](5-verify/coverage/issue7-coverage.md) | PASS | 2027-01-02 |
| L-NFR-5 | System | L-TST-26 | [issue7-verification](5-verify/procedures/issue7-verification.md#l-tst-26-verify-orchestrator-lf-byte-cap-worst-case-crlf-envelope-and-cross-skill-reload-budget) | [issue7-coverage.md](5-verify/coverage/issue7-coverage.md) | PASS | 2027-01-02 |
| L-NFR-6 | Acceptance | L-TST-30 | [issue7-verification](5-verify/procedures/issue7-verification.md#l-tst-30-verify-release-gate-parity-per-file-eol-hygiene-and-installer-dry-run) | [issue7-coverage.md](5-verify/coverage/issue7-coverage.md) | PASS | 2027-01-02 |

## Release and Regression Runbook

1. Run `python -m pytest -v` and confirm all 9 test suites pass with exit code 0.
2. Confirm `git diff -- tests/test_install.py tests/test_sync_version.py .ael/ael.pins docs/project/` is empty.
3. Run `python scripts/check_release.py` and `python install.py --agent all --with-agents --dry-run` and verify `release gate: PASS` and exit code 0.
4. Run `ael --no-daemon check --strict --allow-spec-edit` pre-commit after operator approval (or unflagged `ael --no-daemon check --strict` post-commit once `.ael/system.k` is committed) and verify `36 entities`, `0 errors, 0 warnings`, full Python symbol coverage (`27/27`), and all 14 verifier pins resolved.
5. Verify lifecycle master docs (`<= 200` lines each), topic files (`<= 300` lines and `<= 15` entries each), stage index anchors, Master VCRM completeness, `ux: absent` in `docs/lifecycle/index.md`, pure LF, zero BOM, zero U+2014 em dashes, and zero joint ISO prefixes.
