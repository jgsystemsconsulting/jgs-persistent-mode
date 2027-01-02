<!-- Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE. -->
<!-- SPDX-License-Identifier: MPL-2.0 -->

# Issue 7 Fingerprint Lifecycle and Release Requirements

## L-REQ-24: Depth-1 Real-Directory Root-Anchored Coverage and Htmlcov F-Full Exclusions
status: active
source: run issue-7-debrief-loop-efficiency, REQ-9, 2027-01-02
links: L-SCP-2, L-UC-4, L-CMP-6, L-INT-13, L-IMP-11, L-TST-24

When computing `F-full` confirmation fingerprints or close-out gate manifests, `skills/persistent-mode/SKILL.md` shall anchor untracked/gitignored coverage exclusions strictly to depth-1 real directories `<root>/coverage/` and `<root>/htmlcov/` (exact lowercase directory name, non-dereferencing so symlinks or junctions are never excluded), keep nested paths (`docs/lifecycle/5-verify/coverage/`, `packages/*/coverage/`, `services/*/htmlcov/`) hashed unless explicitly opted out pre-run by a human, forbid mid-run agent self-exemption, and exclude only `.persistent-mode/` from tracked files.

## L-REQ-25: Stage 4 Path A Explicit Three-Step Flush Snapshot Dispatch Ordering
status: active
source: run issue-7-debrief-loop-efficiency, REQ-10, 2027-01-02
links: L-SCP-2, L-CMP-6, L-CMP-7, L-INT-13, L-IMP-11, L-IMP-12, L-TST-25

When dispatching any Stage 4 Path (a) parallel wave, `skills/persistent-mode/SKILL.md`, `skills/persistent-execute/SKILL.md`, and `agents/pm-execute.md` shall mandate the exact 3-step pre-wave sequence: (1) parent flushes `execution.md` and `state.md` first, (2) parent captures the pre-wave workspace and `.persistent-mode/<slug>/*` snapshot second, and (3) parent dispatches wave workers third.

## L-REQ-26: Wave L Flat Depth-1 Supersession Record and Human-Authorized Elicit Narrowing
status: active
source: run issue-7-debrief-loop-efficiency, REQ-11, 2027-01-02
links: L-SCP-2, L-CMP-6, L-CMP-7, L-INT-13, L-IMP-11, L-IMP-12, L-TST-25

When `Wave L` supersedes active lifecycle entries, `skills/persistent-mode/SKILL.md`, `skills/persistent-execute/SKILL.md`, `skills/persistent-execute/references/lifecycle-authoring.md`, and `agents/pm-execute.md` shall require writing a flat depth-1 supersession record (`<old-ID> -> <new-ID>`) in `execution.md` and obtaining explicit human authorization before any supersession that narrows an `elicit.md` obligation.

## L-REQ-27: Stage 6 Untouched Close-Out Link Tolerance Pending Terminal Publish
status: active
source: run issue-7-debrief-loop-efficiency, REQ-12, 2027-01-02
links: L-SCP-2, L-CMP-6, L-CMP-7, L-INT-13, L-IMP-11, L-IMP-13, L-TST-25

When Stage 6 audits a lifecycle-enabled diff, `skills/persistent-mode/SKILL.md`, `skills/persistent-review/SKILL.md`, `agents/pm-review.md`, and `skills/persistent-review/references/artifact-craft-qa.md` (kept `<= 85` lines) shall tolerate expected active-to-superseded link references inside untouched close-out files (`docs/lifecycle/6-review/`, `docs/lifecycle/7-retro/`) recorded in the `execution.md` flat depth-1 supersession table pending terminal Close-Out Publish, while flagging unrecorded supersessions, unauthorized `elicit.md` narrowing, or stale superseded links outside untouched close-out files as Stage 6 findings.

## L-REQ-28: Inline Polarity-Complete Invariants and Gemini TOML Cursor MDC Transform Survival
status: active
source: run issue-7-debrief-loop-efficiency, REQ-14, 2027-01-02
links: L-SCP-2, L-RES-4, L-CMP-6, L-INT-14, L-DEC-6, L-IMP-11, L-IMP-18, L-TST-27

While meeting the `<= 66,000`-byte LF ceiling, `skills/persistent-mode/SKILL.md` shall preserve all pinned existing regression test tokens and retain all four core issue #7 invariants inline and polarity-complete so that `install.py` preserves every invariant verbatim inside generated Gemini `.toml` and Cursor `.mdc` transforms.

## L-REQ-29: Stdlib-Only Deterministic Issue 7 Contract and Hardening Fixture Suite
status: active
source: run issue-7-debrief-loop-efficiency, REQ-15, 2027-01-02
links: L-SCP-2, L-CMP-8, L-INT-14, L-NFR-5, L-NFR-6, L-IMP-18, L-TST-27

The stdlib-only pytest suite (`tests/test_issue7_fixtures.py` plus updated `tests/test_setup_fixtures.py`) shall verify `skills/persistent-mode/SKILL.md` byte/CRLF/EOL/BOM and cumulative 11-skill size budgets, paired positive and seeded-violation negative controls covering all four issue #7 capabilities plus `max-rounds` headroom, and 7-host `install.py` install/uninstall parity with Gemini `.toml` and Cursor `.mdc` invariant survival.

## L-REQ-30: Wave L Lifecycle Drift Closure and Master VCRM Registration
status: active
source: run issue-7-debrief-loop-efficiency, REQ-16, 2027-01-02
links: L-SCP-2, L-NFR-6, L-IMP-19, L-TST-28

When Stage 4 `Wave L` executes on this repository, `Wave L` shall update committed `docs/lifecycle/` master documents (`prd.md`, `research.md`, `architecture.md`, and `test-procedure.md` with Master VCRM columns 1 to 4 and `- | pending | -` initial close-out cells on new rows, each `<= 200` lines), stage indexes, and topic files closing the four `research.md` `intentional deviation` rows and recording `v0.11.0` / issue #7 entries while preserving `ux: absent` in `docs/lifecycle/index.md` and zero edits to `docs/project/`.

## L-REQ-31: Operator-Approved AEL System Contract Sync with Byte-Identical Pins and Pinned Tests
status: active
source: run issue-7-debrief-loop-efficiency, REQ-17, 2027-01-02
links: L-SCP-2, L-NFR-4, L-NFR-6, L-IMP-17, L-TST-29

When explicit operator approval of the verbatim diff in `plan.md` is granted, `.ael/system.k` shall be updated to reflect the `v0.11.0` headroom formula (`improve + 2` / `improve + 4`), Operator Journey Debrief, single final confirmation pass with `unconfirmed_circles`, root-anchored `<root>/coverage/` and `<root>/htmlcov/` `F-full` rules, Path (a) 3-step ordering, and Wave L supersession record while keeping `.ael/ael.pins`, `tests/test_install.py`, and `tests/test_sync_version.py` byte-identical and passing `ael --no-daemon check --strict --allow-spec-edit` pre-commit.
