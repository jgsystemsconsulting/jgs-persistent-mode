<!-- Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE. -->
<!-- SPDX-License-Identifier: MPL-2.0 -->

# Root-Cause Analysis, Known Issues, and Lessons Reference (Stage 7)

## Purpose and Load Trigger

- Bundled fallback for companion slot `review-retro` (canonical companion: `se-review-retro` from optional `jgsystemsconsulting/jgs-se-skills`).
- Load in Stage 7 (`persistent-retro`) when synthesizing round lessons into `retro.md` and staging `## Lifecycle close-out` payloads (`L-KI`, `L-LES`, `5-verify/coverage/`, and `Master VCRM` cell updates).
- Stage 7 writes nothing under `docs/lifecycle/`; terminal close-out publish is a pure transcription of the staged payload.

## Quality Rules

- **Lightweight `5-Whys` on recurring blockers:** whenever a `blocking_signature` repeats, shifts upstream, or a finding returns (`REGRESSED`), trace 2 to 5 grounded causal steps from observed evidence and classify the root cause as **systemic** (missing contract, invariant, or gate check requiring a structural fix) vs **symptomatic** (isolated one-off slip).
- **Actionable `L-KI` (Known Issues and Accepted Risks):** every staged `L-KI` declares concrete `Impact` (failure mode and blast radius), `Workaround` (containment or operator step), and an explicit, testable `Revisit Trigger` (threshold, dependency release, or next-touch condition). When a run resolves an existing `L-KI`, stage `status: retired` with `retired-reason:` citing the run and verification evidence (use `superseded-by:` only if residual risk changed in meaning).
- **Mechanical `L-LES` (Lessons Learned):** express every staged `L-LES` in exact `Trigger -> Rule -> Check` form so future Stage 1 (`persistent-elicit`) and Stage 2 (`persistent-research`) runs can enforce it mechanically without guessing.
- **Lean, sanitized `retro.md` and close-out payload:** keep `## Round <N> Retro` at `<= 25` lines per round, include one bare-token `- improvement_status: active` or `- improvement_status: saturated` line and `pack_defect_detected: true | false`, and stage `5-verify/coverage/` summaries plus `Master VCRM` (`Coverage`, `Last Result`, `Last Run`) updates only for executed `L-TST` rows when `docs/lifecycle/test-procedure.md` exists.
- **Strict hygiene ban:** stage zero secrets, credentials, PII, machine-local absolute paths, or raw logs inside `retro.md` or `## Lifecycle close-out`.

## Minimal Skeleton

```markdown
### Staged Known Issue Payload (retro.md -> 6-review/<topic>.md)
## L-KI-1: Unbounded Retry Queue Under Downstream Outage
status: active
source: run orders-auth, F-5, YYYY-MM-DD
links: L-CMP-2, L-NFR-2
- Impact: memory grows linearly if webhook target is unreachable > 15 min
- Workaround: operator cap `MAX_RETRY_DEPTH=500` drops oldest low-priority events with warning
- Revisit Trigger: before production webhook traffic exceeds 50 events/s or on next queue worker touch

### Staged Lesson Payload (retro.md -> 7-retro/<topic>.md)
## L-LES-1: Guard Cross-Boundary Mocks in Plan Verification Matrix
status: active
source: run orders-auth, R2, YYYY-MM-DD
links: L-TST-1, L-INT-1
- Trigger -> Rule -> Check: When a task touches an HTTP/IPC/storage boundary -> require at least one real Integration row in `plan.md` with no far-side mock -> Stage 5 and Stage 6 verify the test invokes the live boundary handler and fails when the contract check is broken in a temp copy.
```

## Anti-Patterns and Reviewer Triggers

- **Generic advice lessons (`MINOR` / `MAJOR`, `plan_flaw`):** writing vague reminders ("be more careful", "test edge cases") instead of an actionable `Trigger -> Rule -> Check` lesson.
- **Orphan accepted risk (`MAJOR`, `plan_flaw`):** staging an `L-KI` without `Impact`, `Workaround`, and a concrete `Revisit Trigger`, or leaving a resolved issue `active` instead of retiring it.
- **Overlong or noisy `retro.md` (`MINOR` / `MAJOR`, `impl_bug`):** exceeding `25` lines per round or staging raw logs, secrets, PII, or local paths into `## Lifecycle close-out` / `docs/lifecycle/`.
- **Shallow RCA on recurring blockers (`MAJOR`, `plan_flaw`):** treating a repeated `blocking_signature` as a local typo instead of applying `5-Whys` to isolate the systemic upstream gap.
