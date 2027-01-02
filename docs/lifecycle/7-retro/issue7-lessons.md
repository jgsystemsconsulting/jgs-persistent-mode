<!-- Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE. -->
<!-- SPDX-License-Identifier: MPL-2.0 -->

# Issue 7 Lessons Learned

## L-LES-4: Live-Verify Shortened CLI Commands and Cross-Sentence Trust-Boundary Clauses
status: active
source: run issue-7-debrief-loop-efficiency, F-1/F-2/F-7, 2027-01-02
links: L-REQ-22, L-REQ-24, L-INT-11, L-INT-13, L-IMP-11, L-TST-22, L-TST-24

- Trigger -> Rule -> Check: When compacting or rewriting a normative skill specification that embeds CLI invocations, exclusion opt-outs, or multi-branch resume gates -> execute every altered CLI invocation live with its exact flags, verify adjacent sentences share one reconciled allowlist/denylist, and preserve every gate-specific option transition when withdrawing a single option such as `Finish DONE` -> Stage 5 executes the exact quoted command live (confirming `git -C . -c core.quotePath=false ls-files -o -i --exclude-standard -z` exits `0` vs exit `128` without `--exclude-standard`) and fixture assertions lock reconciled `fingerprint_opt_out` and gate-preserving `BLOCKED` resume wording across `SKILL.md` and host transforms.

## L-LES-5: Snapshot Pre-Mutation State Before Running Mutating State-Machine Tests
status: active
source: run issue-7-debrief-loop-efficiency, F-3/F-6, 2027-01-02
links: L-REQ-20, L-REQ-22, L-REQ-24, L-REQ-27, L-REQ-29, L-CMP-8, L-IMP-18, L-TST-22, L-TST-24, L-TST-25

- Trigger -> Rule -> Check: When authoring state-machine or path-boundary fixture tests that branch from a shared fixture instance or evaluate relative paths -> snapshot branch copies before any mutating transition resets counters, exercise every cap-hit branch while preconditions remain active (`improve_remaining > 0` and `unconfirmed_circles > 0`), and normalize inputs with `posixpath.normpath` while rejecting empty, dot, traversal, and forbidden directory segments -> Stage 5 and Stage 6 verify explicit pre-choice counter assertions (`unconfirmed_circles == 2`), `blocked_cap_unconfirmed` coverage, and paired positive/negative traversal and forbidden-dir witness failures.

## L-LES-6: Refresh Metered Byte Metrics and Complete V-Model Fields in the Same Edit Round
status: active
source: run issue-7-debrief-loop-efficiency, F-4/F-5/F-10/F-11, 2027-01-02
links: L-REQ-30, L-NFR-5, L-NFR-6, L-DEC-6, L-IMP-11, L-IMP-16, L-IMP-18, L-IMP-19, L-TST-26, L-TST-28, L-TST-30

- Trigger -> Rule -> Check: When any fix round edits a size-metered file (`skills/persistent-mode/SKILL.md`), adds new `L-TST` verification procedures, or executes `Wave L` lifecycle work -> immediately refresh concrete byte snapshots across `CHANGELOG.md` and `docs/lifecycle/` to exact shipped bytes, populate `- Method:` (`T`/`A`/`D`/`I`), `- Preconditions:`, and `- Teardown:` on every `L-TST` entry, and record corresponding `L-IMP` records (including `Wave L` `L-IMP-19` and follow-up fix tasks) in the same round -> Stage 5 enforces a zero-stale-metric scan alongside the 10-point lifecycle check (`Method`/`Preconditions`/`Teardown` counts and complete `L-REQ <-> L-IMP <-> L-TST` links) before Stage 6.
