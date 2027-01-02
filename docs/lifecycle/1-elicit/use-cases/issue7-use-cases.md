<!-- Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE. -->
<!-- SPDX-License-Identifier: MPL-2.0 -->

# Issue 7 Use Cases

## L-UC-4: Run Multi-Circle Improve Loop with Single Final Confirmation and Operator Journey Debrief
status: active
source: run issue-7-debrief-loop-efficiency, L-UC-next-1 (AC-1 to AC-4), 2027-01-02
links: L-ACT-1, L-ACT-2, L-SCP-2, L-REQ-16, L-REQ-17, L-REQ-19, L-REQ-20, L-REQ-21, L-REQ-23, L-REQ-24, L-TST-21, L-TST-22, L-TST-23, L-TST-24

- **Primary Actor:** L-ACT-1 (Operator and Repository Maintainer)
- **Preconditions:** Target repository is accessible to `L-ACT-2`; operator invokes `persistent-mode` with `improve=N` (`N >= 1`) and `max-rounds >= improve + 2` (recommended `improve + 4`).
- **Trigger:** Operator launches a multi-circle `persistent-mode` improvement run on a scoped task.
- **Main Success Flow:**
  1. Operator submits the task with `improve=N` and headroom-sized `max-rounds`.
  2. System executes the initial convergence circle (`Elicit -> Retro`) and obtains an independent Stage 6 pass with zero open `CRITICAL` and zero open `MAJOR` findings while Stage 7 reports `improvement_status: active` and records a fixed-budget per-circle debrief entry in `retro.md`.
  3. System checks `round < max_rounds`, decrements `improve_remaining`, increments `unconfirmed_circles`, and transitions directly into the next `Plan -> Retro` improvement circle without running an intermediate zero-edit confirmation pass.
  4. System repeats step 3 until `improve_remaining == 0` or Stage 7 reports `improvement_status: saturated`.
  5. System captures the multi-root `F-full` fingerprint (excluding only depth-1 real `<root>/coverage/` and `<root>/htmlcov/` dirs among coverage paths) and runs the single final zero-edit confirmation pass (`Verify -> Review -> Retro`), re-validating the read-only "Try these 3 things" checklist.
  6. System confirms fingerprint equality and independent Stage 6 pass, clears `unconfirmed_circles` to `0`, completes Close-Out Publish (if lifecycle-enabled), marks `status = DONE`, and emits the Completion Report with the grouped Operator Journey Debrief (`Before -> After -> Why`, judgment calls/deferred items, read-only Try-3 probes) and `green` closing light.
- **Alternate and Exception Flows:**
  - `2a` Stage 6 reports open `CRITICAL` or `MAJOR` findings or self-review fallback: System does not transition to the next improve circle; it follows the standard Case B re-entry or review-independence retry/gate path.
  - `3a` `round >= max_rounds` before starting the next improvement circle or final confirmation pass while `unconfirmed_circles > 0` or `needs_confirmation_pass == true`: System sets `status = BLOCKED`, emits the Completion Report with closing light `red`, and requires either `Continue +3 rounds` to finish confirmation or explicit `Accept known issues` (`yellow`).
  - `5a` Non-excluded workspace file drifts during final confirmation (including `docs/lifecycle/5-verify/coverage/`, nested `packages/*/coverage/`, or symlinked `<root>/coverage`): System detects fingerprint mismatch, keeps `needs_confirmation_pass = true`, and re-enters `Verify` or `Execute` (or pauses at `BLOCKED` if at `max_rounds`).
- **Postconditions:**
  - Success: Terminal `DONE` (`green`) recorded only after zero-edit confirmation pass and `F-full` equality; `unconfirmed_circles == 0`; operator receives a grounded grouped Journey Debrief and strictly read-only Try-3 checklist.
  - Failure: No silent `DONE`/`green` emitted; `unconfirmed_circles` and `blocked_fingerprint` remain persisted in `state.md` for safe cold-start resume.

## L-UC-5: Stop or Resume an Unconfirmed Run with Provisional Journey Debrief
status: active
source: run issue-7-debrief-loop-efficiency, L-UC-next-2 (AC-1, AC-2), 2027-01-02
links: L-ACT-1, L-ACT-2, L-SCP-2, L-REQ-16, L-REQ-18, L-REQ-21, L-REQ-22, L-TST-21, L-TST-22

- **Primary Actor:** L-ACT-1 (Operator and Repository Maintainer)
- **Preconditions:** An `IN_PROGRESS` run has applied workspace edits (`needs_confirmation_pass == true` or `unconfirmed_circles > 0`) and either hits a cap/stall gate, aborts, or halts before Stage 7 runs.
- **Trigger:** Loop stops early at a human gate, user abort, or mid-round interruption.
- **Main Success Flow:**
  1. System persists `blocked_fingerprint`, `unconfirmed_circles`, and `status = BLOCKED` (or abort state) in `state.md`.
  2. System checks whether a current-round Stage 7 `retro.md` debrief entry exists; when Stage 7 was bypassed, system synthesizes a `[STAGE 7 BYPASSED - PROVISIONAL]` Journey Debrief from the latest Stage 1-6 artifact plus current working-tree diff.
  3. System prints the unconditional Completion Report with the debrief, strictly read-only Try-3 probes (or explicit confirmation warning), and closing light `red`.
  4. Operator chooses either to resume and extend rounds (`Continue +3 rounds`) or to explicitly accept unconfirmed state via `Accept known issues`.
  5. System either resumes cold-start preserving `unconfirmed_circles` until final confirmation clears it to `DONE` (`green`), or records `accepted_known_issues: true`, runs terminal close-out publish (if enabled), and closes with `yellow`.
- **Alternate and Exception Flows:**
  - `4a` Operator selects `Abort loop`: System halts immediately leaving `.persistent-mode/<slug>/` intact with `red` closing light and zero extra workspace writes.
  - `4b` Operator attempts to treat an unconfirmed stop as `DONE` without `Accept known issues`: System refuses silent `green` completion and maintains `BLOCKED` (`red`) until confirmed or explicitly accepted as `yellow`.
- **Postconditions:**
  - Success: Operator always receives a clear debrief (grounded or explicitly labeled `[STAGE 7 BYPASSED - PROVISIONAL]`), and closing light accurately reflects `green` (confirmed), `yellow` (explicitly accepted), or `red` (blocked/aborted).
  - Failure: Run state remains safely recoverable on disk with `unconfirmed_circles` intact and zero unconfirmed work misreported as `green`.
