<!-- Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE. -->
<!-- SPDX-License-Identifier: MPL-2.0 -->

# VCRM and Falsifiable Oracle Reference (Stage 3)

## Purpose and Load Trigger

- Bundled fallback for companion slot `vcrm-verify` (canonical companion: `se-vcrm-verify` from optional `jgsystemsconsulting/jgs-se-skills`).
- Load in Stage 3 (`persistent-plan`) whenever authoring Verification Matrix rows, pre-declared oracles, fail-first witness states, or `test-procedure.md` `Master VCRM` mappings.
- Grounded in ISO 15288 and ISO 29148 verification discipline: every requirement carries an explicit method, depth level, and pre-declared pass/fail oracle before implementation begins.

## Quality Rules

- **Four Verification Methods (declare one per row):**
  - `Test (T)`: execute automated or scripted test with controlled inputs and asserted outputs.
  - `Analysis (A)`: mathematical, static, complexity, schema, or coverage calculation over artifacts.
  - `Demonstration (D)`: run the live feature end-to-end and observe expected external behavior.
  - `Inspection (I)`: deterministic audit of exact file paths, headers, selectors, or visual artifacts.
- **V-Level depth criteria (level names depth, not tool):**
  - `Unit`: single function or module in isolation.
  - `Integration`: two or more real components wired across a real boundary (never mock the far side alone).
  - `System`: whole product surface end-to-end.
  - `Acceptance`: check run against `AC-n` wording as a user or client observes it.
- **Traceability and boundary coverage:** every `REQ-n` maps to exactly one `AC-n` (or literal `Constraint`). Cross-boundary plans require at least one real `Integration` or `Acceptance` row plus an explicit boundary contract check naming payload fields, CLI flags, or status codes.
- **Falsifiable `Oracle / Assertion` before code exists:** state exact input + exact expected output, exit code, payload shape, or named invariant. Ban vague assertions ("works", "passes", "looks right", "handles errors").
- **Fail-first witness (`broken state`):** every check added during the run names a concrete `broken state` inside `Oracle / Assertion` so Stage 4/5 can observe one genuine FAIL before counting any PASS.
- **7-column `Master VCRM` schema:** plan lifecycle `L-TST` mappings so `docs/lifecycle/test-procedure.md` maintains the exact 7 columns: `Req / UC / NFR ID | V-Level | L-TST ID | Procedure | Coverage | Last Result | Last Run` (one permanent ID per row in column 1; resolving Markdown link with GitHub heading anchor in column 4; Stage 4 writes columns 1-4 with `- | pending | -` initial close-out cells; close-out publish updates columns 5-7).

## Minimal Skeleton

```markdown
### Verification Matrix Row (plan.md)
| Req ID | AC Ref | Level | Oracle / Assertion | Check |
| --- | --- | --- | --- | --- |
| REQ-1 | AC-1 | Integration | Method: Test (T). Given expired token on `POST /api/v1/orders`, returns HTTP 401 and `{"error":"token_expired"}` with zero rows written. Witness broken state: remove expiry check in `auth.verify_token` and observe HTTP 200 FAIL. | `pytest tests/test_orders_auth.py -k expired` |

### Master VCRM Row (docs/lifecycle/test-procedure.md)
| Req / UC / NFR ID | V-Level | L-TST ID | Procedure | Coverage | Last Result | Last Run |
| --- | --- | --- | --- | --- | --- | --- |
| L-REQ-1 | Integration | L-TST-1 | [orders-auth](5-verify/procedures/orders-auth.md#l-tst-1-expired-token) | - | pending | - |
```

## Anti-Patterns and Reviewer Triggers

- **Vague or post-hoc oracle (`MAJOR`, `plan_flaw`):** `Oracle / Assertion` saying "works", "passes", or "returns expected output" without concrete inputs, values, or invariants.
- **Missing verification method (`MAJOR`, `plan_flaw`):** omitting `Test (T)`, `Analysis (A)`, `Demonstration (D)`, or `Inspection (I)` from requirement verification planning.
- **Mocked-only cross-boundary `Integration` check (`MAJOR`, `verify_gap`):** claiming `Integration` level on a cross-module boundary while mocking the far side instead of exercising the real contract.
- **Unwitnessed added check (`MAJOR`, `plan_flaw`):** adding a new test/check without naming its `broken state` (or proving why no broken state can exist).
- **Schema drift in `Master VCRM` (`MAJOR`, `impl_bug`):** omitting or renaming any of the 7 required `Master VCRM` columns or adding permanent ID columns into `plan.md`'s 5-column Verification Matrix.
