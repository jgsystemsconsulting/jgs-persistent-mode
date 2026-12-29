<!-- Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE. -->
<!-- SPDX-License-Identifier: MPL-2.0 -->

# Test Procedure and Master VCRM

Index reference: [Stage 5 Verify](5-verify/index.md)

## Test Strategy and V-Levels

Verification follows an ISO 15288 V-model progression across four levels mapped directly to requirements, non-functional constraints, and use cases:
- **Unit:** Frontmatter, hygiene, archetype/capability inventory, five-lens/challenger/market contracts, and elevate-first deterministic scoring and priority tiers.
- **Integration:** Thin `persistent-mode` dispatch hook compatibility, `.persistent-mode/evolve/` artifact emission and `--out` protected-path guard, lifecycle/BMAD interop boundaries, and real 7-host `install.py` + CI parity checks in temporary directories.
- **System:** Full pytest suite across all 6 test modules, stdlib-only AST import audit, pinned test preservation, exact LF/CRLF preservation, license headers, and prose hygiene.
- **Acceptance:** Report-only vs batch-approved recursive state machine, `scripts/check_release.py` release parity across all 11 version targets, and operator-approved `ael --no-daemon check --strict --allow-spec-edit` pre-commit contract verification (unflagged `ael --no-daemon check --strict` post-commit).

## Test Environment, Fixtures and Prerequisites

- Python 3.9+ standard library plus `pytest`, `git`, and the `ael` CLI (`ael --no-daemon check --strict --allow-spec-edit` pre-commit after operator approval; unflagged `ael --no-daemon check --strict` post-commit).
- All installer, transform, and fail-first witness mutations run strictly inside temporary directories (`tmp_path` or `PM_EVOLVE_ROOT=<tmp>`); live host directories and `.ael/ael.pins` are never mutated during test runs.
- Existing pinned test methods in `tests/test_install.py` and `tests/test_sync_version.py` remain byte-identical; v0.8.0 checks reside in `tests/test_evolve_fixtures.py`.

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

## Release and Regression Runbook

1. Run `python -m pytest -v` and confirm all 6 test suites pass with exit code 0.
2. Confirm `git diff -- tests/test_install.py tests/test_sync_version.py .ael/ael.pins` is empty.
3. Run `python scripts/check_release.py` (with new files staged or in a staged temp copy) and verify `release gate: PASS`.
4. Run `ael --no-daemon check --strict --allow-spec-edit` pre-commit after operator approval (or unflagged `ael --no-daemon check --strict` post-commit once `.ael/system.k` is committed) and verify 0 errors, 0 warnings, full Python symbol coverage (27/27), and all 14 verifier pins resolved.
5. Run the filtered `prose_check.py` check across the 6 modified Markdown prose files (`skills/persistent-evolve/SKILL.md`, `agents/pm-evolve.md`, `docs/skill-usage.md`, `docs/other-agents.md`, `README.md`, `CHANGELOG.md`) and verify 0 unwaived real prose defects (excluding HTML `<!-- ... -->` comments, CLI `--[a-z][a-z0-9-]*` flags, shields.io `MPL--2.0` badge URLs, and normative AC-4/AC-5 `leverage` identifiers).
