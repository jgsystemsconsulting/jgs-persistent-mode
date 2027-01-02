<!-- Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE. -->
<!-- SPDX-License-Identifier: MPL-2.0 -->

# Test Procedures, Verification Evidence, and VCRM Audit Reference (Stage 5)

## Purpose and Load Trigger

- Bundled fallback for companion slot `vcrm-verify` (canonical companion: `se-vcrm-verify` from optional `jgsystemsconsulting/jgs-se-skills`).
- Load in Stage 5 (`persistent-verify`) whenever executing `plan.md` Verification Matrix checks, verifying `L-TST` procedures and `Master VCRM` rows, or running read-only verification scripts.
- Stage 5 is strictly read-only on workspace files and `docs/lifecycle/`; every check must execute freshly on the current worktree.

## Quality Rules

- **Complete `L-TST` procedure contract:** every `L-TST` procedure specifies `V-Level` (`Unit`, `Integration`, `System`, or `Acceptance` matching `plan.md`), `Method: T | A | D | I`, `Preconditions` and fixtures, runnable `Command`, `Byte-Exact Oracle`, `Fail-First Witness`, and clean teardown.
- **Byte-Exact Oracle verification:** load every oracle string byte-exact from `plan.md` using a recorded byte length or loader contract; never retype an oracle from memory or reconstruct it from observed output. Exit code `0` alone is never enough: if observed output contradicts the pre-declared oracle, mark the row `FAIL`.
- **Fail-First Witness verification:** confirm every check added during the run (including mid-run grounding spot-checks) has a `temp`-copy witness run under the system temporary directory proving non-zero FAIL on the broken copy and exit `0` on the unbroken copy (using `git grep --no-index` or plain file tools, zero worktree edits, copy removed after run), or an explicit `witness: waived <reason>`.
- **Real cross-boundary depth and `K=3` flake proof:** flag any `Integration` check that mocks the far side instead of exercising the real boundary. For any suspected transient failure re-run, require `K=3` consecutive passes on an unchanged workspace fingerprint and log all 3 runs in `verification.md`; any failure across those 3 stays `FAIL`. Confirmation rounds re-run every matrix check freshly and cite current-round logs only.
- **Confirmation run read-only probes and `F-full` hygiene:** on final zero-edit confirmation runs, re-validate that the Operator Journey Debrief "Try these 3 things" checklist probes are strictly read-only and complete with zero workspace mutations leaving `F-full` untouched (record any mutating probe as `FAIL`). Untracked `F-full` coverage exclusions apply strictly to depth-1 real directories `<root>/coverage/` and `<root>/htmlcov/` (non-dereferencing); never self-exempt nested paths like `docs/lifecycle/5-verify/coverage/` or `packages/*/coverage/`.
- **All 10 lifecycle and `Master VCRM` checks:** on lifecycle-enabled runs, verify checks 1-6 (stage index parity with entry headings/status, no duplicate IDs per namespace, superseded target existence, top-index links, `links` ID resolution) and checks 7-10 (touched master-doc link resolution, zero copied bodies / `<= 200`-line soft cap, `ux.md` vs `ux: absent (<reason>)` invariant, and scoped `Master VCRM` completeness for every new or modified active `L-REQ`, `L-NFR`, and `L-UC`).
- **Optional read-only `se-vcrm-verify` script:** when installed, capture a pre-run workspace fingerprint, run read-only, and verify zero worktree writes (`pre_digest == post_digest`). Exit `0` = pass, exit `2` with concrete stdout = structural defect candidate for Stage 6, exit `1` or empty stdout = non-blocking tool error (never skips manual checks).

## Minimal Skeleton

```markdown
### Test Procedure Entry (docs/lifecycle/5-verify/procedures/orders-auth.md)
## L-TST-1: Expired Token
status: active
source: run orders-auth, REQ-1, YYYY-MM-DD
links: L-REQ-1, L-INT-1
- V-Level: Integration
- Method: T
- Preconditions: local test DB seeded; expired JWT signed with test key
- Command: `pytest tests/test_orders_auth.py -k expired`
- Byte-Exact Oracle: HTTP 401, body `{"error":"token_expired"}`, 0 rows inserted (loaded byte-exact from `plan.md`)
- Fail-First Witness: remove expiry check in temp copy -> HTTP 200 FAIL (exit 1); unbroken copy -> exit 0
- Teardown: rollback test transaction and delete temp copy

### Verification Table Row (verification.md)
| Req ID | AC Ref | Level | Check | Status | Evidence |
| --- | --- | --- | --- | --- | --- |
| REQ-1 | AC-1 | Integration | `pytest tests/test_orders_auth.py -k expired` | PASS | exit 0; oracle matched (94 bytes); witness: FAIL observed `verify-round-1.log` |
```

## Anti-Patterns and Reviewer Triggers

- **False `PASS` on exit 0 (`CRITICAL`, `verify_gap`):** marking `PASS` when exit code is `0` but stdout/stderr or inspected state contradicts the `Byte-Exact Oracle`.
- **Oracle reconstruction (`MAJOR` / `CRITICAL`, `verify_gap`):** retyping an oracle from memory or copying observed stdout back as the expected oracle.
- **Stale confirmation evidence (`CRITICAL`, `verify_gap`):** reusing prior-round logs on confirmation passes or skipping Verification Matrix rows.
- **Mocked-only cross-boundary `Integration` or missing witness (`MAJOR`, `verify_gap`):** stubbing the far boundary on an `Integration` row, or omitting `Fail-First Witness` / waiver (`no witness`).
- **Skipped lifecycle/VCRM audit or unproven flake (`MAJOR`, `verify_gap`):** omitting any of the 10 lifecycle + `Master VCRM` checks or clearing a transient failure without `K=3` consecutive passes on an unchanged fingerprint.
- **Mutating confirmation probes or self-exempted nested coverage (`MAJOR` / `CRITICAL`, `verify_gap`):** leaving mutating commands in "Try these 3 things" probes on a final confirmation run, or treating nested paths (`docs/lifecycle/5-verify/coverage/`, `packages/*/coverage/`) as `F-full`-excluded.
