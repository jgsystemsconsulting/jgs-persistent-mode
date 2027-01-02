<!-- Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE. -->
<!-- SPDX-License-Identifier: MPL-2.0 -->

# Issue 7 Debrief and Loop Efficiency Requirements

## L-REQ-16: Unconditional Operator Journey Debrief in Completion Report
status: active
source: run issue-7-debrief-loop-efficiency, REQ-1, 2027-01-02
links: L-SCP-2, L-UC-4, L-UC-5, L-CMP-6, L-INT-12, L-IMP-11, L-TST-21

When any `persistent-mode` run stops (`DONE`, `BLOCKED`, or user abort), `skills/persistent-mode/SKILL.md` shall mandate printing a structured Operator Journey Debrief inside `## Completion Report` alongside the verification matrix containing: (a) a `Before -> After -> Why` summary grouped by Initial Convergence vs each `improve` circle, (b) autonomous judgment calls, tradeoffs, and deferred out-of-scope items made without prompting the operator, and (c) a strictly read-only balanced "Try these 3 things" verification checklist.

## L-REQ-17: Fixed-Budget Per-Circle Journey Debrief in Retro and Read-Only Try-3 Ban
status: active
source: run issue-7-debrief-loop-efficiency, REQ-2, 2027-01-02
links: L-SCP-2, L-UC-4, L-CMP-7, L-INT-12, L-IMP-14, L-TST-21

When Stage 7 (`persistent-retro`) completes a round, `skills/persistent-retro/SKILL.md`, `agents/pm-retro.md`, and `skills/persistent-retro/references/rca-and-known-issues.md` shall require a fixed-budget (`<= 25` lines per round) per-circle Journey Debrief entry in `retro.md` (with a streamlined single-entry path for `improve=0` or doc-only runs) whose "Try these 3 things" probes contain strictly non-mutating read-only commands.

## L-REQ-18: Stage-7-Bypassed Provisional Journey Debrief Fallback
status: active
source: run issue-7-debrief-loop-efficiency, REQ-3, 2027-01-02
links: L-SCP-2, L-UC-5, L-CMP-6, L-INT-12, L-IMP-11, L-TST-21

If a `persistent-mode` run terminates before Stage 7 executes for the current round, then `skills/persistent-mode/SKILL.md` shall mandate emitting a `[STAGE 7 BYPASSED - PROVISIONAL]` Journey Debrief fallback synthesized from the latest Stage 1-6 artifact plus current working-tree diff.

## L-REQ-19: Final Confirmation Re-Validation of Read-Only Try-3 Probes
status: active
source: run issue-7-debrief-loop-efficiency, REQ-4, 2027-01-02
links: L-SCP-2, L-UC-4, L-CMP-7, L-INT-12, L-IMP-13, L-TST-21

While executing the final zero-edit confirmation pass, `skills/persistent-verify/SKILL.md`, `agents/pm-verify.md`, and `skills/persistent-verify/references/test-procedures-and-vcrm.md` shall require re-validating that the "Try these 3 things" checklist probes are strictly read-only and complete with zero workspace mutations.

## L-REQ-20: Direct Intermediate Improve Circle Transition and Unconfirmed Circles Tracking
status: active
source: run issue-7-debrief-loop-efficiency, REQ-5, 2027-01-02
links: L-SCP-2, L-UC-4, L-RES-5, L-CMP-6, L-INT-11, L-DEC-7, L-IMP-11, L-TST-22

While `improve_remaining > 0`, when an edit round passes Stage 6 independently (`open_critical == 0`, `open_major == 0`, `review_mode == independent` with valid current-round `review_dispatch`) and Stage 7 reports `improvement_status: active`, `skills/persistent-mode/SKILL.md` shall enforce `round >= max_rounds` first, decrement `improve_remaining`, increment `unconfirmed_circles` in `state.md`, keep `needs_confirmation_pass = true`, and transition directly to `next_stage = Plan` without running an intermediate zero-edit confirmation pass.

## L-REQ-21: Single Final Zero-Edit Confirmation Gate Before Terminal Done Green
status: active
source: run issue-7-debrief-loop-efficiency, REQ-6, 2027-01-02
links: L-SCP-2, L-UC-4, L-UC-5, L-RES-5, L-CMP-6, L-INT-11, L-DEC-7, L-IMP-11, L-TST-22

When `improve_remaining == 0` or Stage 7 reports `improvement_status: saturated`, `skills/persistent-mode/SKILL.md` shall require one single final zero-edit confirmation pass (`Verify -> Review -> Retro`) with equal multi-root `F-full` fingerprint and independent Stage 6 pass before setting `status = DONE` (`green`) and resetting `unconfirmed_circles = 0`, while preserving the three post-confirmation `improvement_status` / `Finish DONE` terminal gate lines.

## L-REQ-22: Unconfirmed Early-Stop Blocked Red Guard Cold-Start Resume and Yellow Acceptance
status: active
source: run issue-7-debrief-loop-efficiency, REQ-7, 2027-01-02
links: L-SCP-2, L-UC-5, L-RES-5, L-CMP-6, L-INT-11, L-DEC-7, L-IMP-11, L-TST-22

If a run stops early while `needs_confirmation_pass == true` or `unconfirmed_circles > 0`, then `skills/persistent-mode/SKILL.md` shall persist `unconfirmed_circles` in `state.md` across cold-start resume, withdraw `Finish DONE` on both live cap-hit gates and `BLOCKED` resume gates (even when `blocked_fingerprint` matches disk), keep `status = BLOCKED` (`red`), and permit unconfirmed termination only through the explicit operator `Accept known issues` (`yellow`, `accepted_known_issues: true`) gate.

## L-REQ-23: Updated Improve Plus Two Minimum and Improve Plus Four Recommended Setup Headroom
status: active
source: run issue-7-debrief-loop-efficiency, REQ-8, 2027-01-02
links: L-SCP-2, L-UC-4, L-CMP-7, L-CMP-8, L-DEC-7, L-IMP-14, L-IMP-15, L-IMP-18, L-TST-23

Where `improve >= 0`, `skills/persistent-setup/SKILL.md`, `docs/guide.md`, and `tests/test_setup_fixtures.py` shall specify and validate minimum clean rounds as `improve + 2`, recommended `max-rounds` headroom as `5` when `improve == 0` and `improve + 4` when `improve > 0`, the `Iterative polish` preset as `subagent improve=2 max-rounds=6`, and an explicit warning whenever user-supplied `max-rounds < improve + 2`.
