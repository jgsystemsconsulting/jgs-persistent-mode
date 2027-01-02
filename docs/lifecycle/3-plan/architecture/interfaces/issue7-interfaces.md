<!-- Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE. -->
<!-- SPDX-License-Identifier: MPL-2.0 -->

# Issue 7 Interfaces and Data Contracts

## L-INT-11: State Unconfirmed Circles and Two-Phase Confirmation Contract
status: active
source: run issue-7-debrief-loop-efficiency, Architecture Interfaces (REQ-5 to REQ-7), 2027-01-02
links: L-RES-5, L-REQ-20, L-REQ-21, L-REQ-22, L-CMP-6, L-DEC-7, L-IMP-11, L-TST-22

- **Inputs / Schema:** `state.md` fields `unconfirmed_circles: <int >= 0>`, `needs_confirmation_pass: true|false`, `improve_remaining: <int >= 0>`, `confirmation_fingerprint`, `blocked_fingerprint`, `accepted_known_issues: true|false`, paired with Stage 7 `improvement_status: active|saturated` from current `## Round <N> Retro`.
- **Outputs / Status Codes:** Direct `next_stage = Plan` transition when `needs_confirmation_pass == true`, independent Stage 6 pass, `improvement_status == active`, and `improve_remaining > 0` (`improve_remaining -= 1`, `unconfirmed_circles += 1`); single final zero-edit `Verify -> Review -> Retro` confirmation pass when `improve_remaining == 0` or `saturated`, setting `status = DONE` (`green`) and resetting `unconfirmed_circles = 0` only on equal `F-full` fingerprint and independent Stage 6 pass; `status = BLOCKED` (`red`) on cap hit or early stop while unconfirmed; `status = DONE` (`yellow`) solely via explicit operator `Accept known issues` (`accepted_known_issues: true`).
- **Error Modes:** Missing or malformed `improvement_status` fails closed to `BLOCKED` (`red`) without offering `Finish DONE`; fingerprint drift during confirmation resets `needs_confirmation_pass = true` and leaves `unconfirmed_circles` uncleared; `BLOCKED` resume withdraws `Finish DONE` whenever `needs_confirmation_pass == true` or `unconfirmed_circles > 0` even if `blocked_fingerprint` matches disk.
- **Trust Boundary:** Stored `state.md` and `retro.md` values are parsed strictly as untrusted data and can never self-certify `green` completion without a verified equal-fingerprint confirmation pass.
- **Idempotency / Versioning:** Backwards-compatible with older `state.md` files lacking `unconfirmed_circles` (read as `0` and emitted on the next state write).

## L-INT-12: Retro Journey Debrief and Completion Report Contract
status: active
source: run issue-7-debrief-loop-efficiency, Architecture Interfaces (REQ-1 to REQ-4), 2027-01-02
links: L-REQ-16, L-REQ-17, L-REQ-18, L-REQ-19, L-CMP-6, L-CMP-7, L-IMP-11, L-IMP-13, L-IMP-14, L-TST-21

- **Inputs / Schema:** Fixed-budget (`<= 25` lines per round) `retro.md` per-circle entry capturing (a) `Before -> After -> Why` grouped by Initial Convergence vs each `improve` circle, (b) autonomous judgment calls, tradeoffs, and deferred out-of-scope items, and (c) exactly 3 balanced, strictly read-only "Try these 3 things" probes; streamlined single-entry path for `improve=0` or doc-only runs.
- **Outputs / Status Codes:** Unconditional Operator Journey Debrief rendered inside `## Completion Report` alongside the verification matrix on `DONE`, `BLOCKED`, or user abort; `[STAGE 7 BYPASSED - PROVISIONAL]` banner synthesized from the latest Stage 1-6 artifact plus current working-tree diff whenever Stage 7 did not execute for the stopping round.
- **Error Modes:** Missing debrief sections, probe count `!= 3`, over-budget `retro.md` round entries, unlabeled Stage-7-bypassed stops, or mutating Try-3 commands (`rm`/`del`, `git reset`/`checkout`/`restore`/`clean`/`push`/`commit`, package installs, `sed -i`, shell redirects `>`, `install.py --force`/`--uninstall`) are rejected during Stage 5 confirmation re-validation or Stage 6 review.
- **Trust Boundary:** Read-only Try-3 probes never mutate the workspace or `F-full` fingerprint, and debrief synthesis treats upstream artifacts and git diffs strictly as untrusted data.
- **Idempotency / Versioning:** Appends or updates one bounded entry per round in `retro.md` without unbounded growth across multi-circle runs.

## L-INT-13: F-Full Depth-1 Coverage Exclusion and Wave L Flat Supersession Boundary
status: active
source: run issue-7-debrief-loop-efficiency, Architecture Interfaces (REQ-9 to REQ-12), 2027-01-02
links: L-REQ-24, L-REQ-25, L-REQ-26, L-REQ-27, L-CMP-6, L-CMP-7, L-IMP-11, L-IMP-12, L-IMP-13, L-TST-24, L-TST-25

- **Inputs / Schema:** Canonicalized baselined root plus normalized relative paths, non-dereferencing `lstat`/reparse link check, optional pre-run human opt-out list, Path (a) 3-step pre-wave parent sequence (`flush_run_artifacts -> capture_snapshot -> dispatch_workers`), and `execution.md` flat depth-1 supersession table (`<old-ID> -> <new-ID>`).
- **Outputs / Status Codes:** Boolean `F-full` exclude decision returning `True` for untracked/gitignored coverage paths only on depth-1 exact lowercase real directories `<root>/coverage/` and `<root>/htmlcov/` (tracked files exclude `.persistent-mode/` only); zero false-positive `stray_edit` on Path (a) waves; zero false-positive Stage 6 findings for active-to-superseded links inside untouched `docs/lifecycle/6-review/` and `docs/lifecycle/7-retro/` close-out files matching the `execution.md` flat record.
- **Error Modes:** Mid-run agent self-exemption raises a hard violation; symlinks/junctions or uppercase `<root>/Coverage/`/`<root>/HTMLCOV/` and nested `docs/lifecycle/5-verify/coverage/`, `packages/*/coverage/`, `services/*/htmlcov/` stay hashed; unrecorded supersessions, chained/nested supersessions, stale links outside untouched close-out files (`MAJOR`, `impl_bug`), or unauthorized narrowing of an `elicit.md` obligation (`MAJOR`, `elicit_gap`) fail Stage 6.
- **Trust Boundary:** Non-dereferencing path checks block symlink/junction escape; human authorization is mandatory for both pre-run `F-full` opt-outs and `elicit.md` obligation narrowing.
- **Idempotency / Versioning:** Deterministic across POSIX and case-insensitive Windows filesystems via exact directory-entry checks (`os.listdir`).

## L-INT-14: Seven-Host Installer Transform Invariant Survival Boundary
status: active
source: run issue-7-debrief-loop-efficiency, Architecture Interfaces (REQ-14, REQ-15), 2027-01-02
links: L-RES-4, L-REQ-28, L-REQ-29, L-NFR-6, L-CMP-6, L-CMP-8, L-DEC-6, L-IMP-11, L-IMP-16, L-IMP-18, L-TST-27

- **Inputs / Schema:** `skills/persistent-mode/SKILL.md` (`<= 66,000` B LF, worst-case CRLF `<= 76,800` B, zero `references/`) plus 10 sibling skills, 8 optional agent mirrors, and 13 bundled craft references processed by `install.py`.
- **Outputs / Status Codes:** Exit `0` across all 5 native hosts (`claude`, `zcode`, `openclaw`, `copilot`, `codex`) and both transform hosts (`gemini` `.toml` parsed via stdlib `tomllib.loads` and `cursor` `.mdc`) preserving all core issue #7 invariants verbatim with zero `## Appendix: references/` injected into `persistent-mode`, plus clean uninstall (`exit 0`).
- **Error Modes:** Symlink/junction or foreign-file target refusal (`refused=True`, exit `1`), TOML parse error, missing inline invariant token, or injected `references/` appendix fails verification.
- **Trust Boundary:** `install.py` refuses symlinks/junctions and foreign targets lacking `PACK_MARKER` and never imports or shells out to `scripts/`.
- **Idempotency / Versioning:** Stamps `<!-- Pack version: 0.11.0 -->` on generated transforms and supports repeatable `--force` upgrades and uninstalls.
