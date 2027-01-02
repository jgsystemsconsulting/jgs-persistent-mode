<!-- Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE. -->
<!-- SPDX-License-Identifier: MPL-2.0 -->

# Lifecycle Authoring and Anti-Flattening Reference (Stage 4)

## Purpose and Load Trigger

- Internal workflow reference for `Wave L` (and Path (b) sequential lifecycle authoring) when Stage 4 writes `docs/lifecycle/` master documents, stage indexes, and topic trees.
- Skip completely when lifecycle is disabled (`no-lifecycle`, `docs/lifecycle/.disabled`, or `bmad-managed`), `lifecycle_published: deferred`, or `plan.md` records `lifecycle: no change`.
- Stage 4 is the sole writer of `1-elicit/` through `4-execute/`, `5-verify/strategy/`, `5-verify/procedures/`, stage indexes, and top-level master documents (`index.md`, `prd.md`, `research.md`, `architecture.md`, conditional `ux.md`, and `test-procedure.md` non-result sections plus `Master VCRM` columns 1 to 4).

## Quality Rules

- **Anti-Flattening rule:** `Wave L` MUST preserve upstream engineering structure verbatim rather than compressing multiple obligations into prose blobs:
  - Keep 1-to-1 / explicit singular EARS `REQ-n` -> `L-REQ` entries (never merge separate `shall` obligations under one ID).
  - Preserve structured Cockburn `L-UC` flow fields (`Primary Actor`, `Preconditions`, `Trigger`, `Main Success Flow`, `Alternate and Exception Flows`, `Postconditions`).
  - Preserve quantified `L-NFR` metric tables (`Metric | Target | Condition/Load | Measurement`), `L-INT` schema/`error modes`/`trust boundary` contracts, and `L-UX` 5-state plus keyboard/a11y rules.
- **Compact top-level master documents (`<= 200` lines):** keep `prd.md`, `research.md`, `architecture.md`, conditional `ux.md`, and `test-procedure.md` within `200` lines as link-only maps. Never copy topic entry bodies or `## L-*` headings into master docs; move excess detail into linked topic files. Split any topic file over `300` lines or `15` entries into subtopic files with entry IDs and bodies unchanged, updating stage index rows and master links in the same edit.
- **Atomic monotonic ID allocation and back-fill:** re-read `state.md` before every lifecycle write (halt immediately if `lifecycle_abandoned_by` names another run). Allocate each permanent ID as one more than the highest number in its stage index; write the topic entry, stage index row, affected master-doc link(s), and `plan.md` permanent-ID back-fill in one edit. Lazily create `index.md`, master docs, stage indexes, and topic files only alongside their first real content.
- **Edit-in-place vs supersede and conditional UX invariant:** edit wording fixes in place under the same ID; on meaning changes allocate a new ID, mark the old entry `status: superseded` with `superseded-by: <ID>`, and repoint citing links. Enforce `docs/lifecycle/index.md` `ux_surface` rules: record `ux: absent (<reason>)` with no `ux.md` or `3-plan/ux/` when absent and `ux.md` does not exist; lazily create `ux.md` and replace `ux: absent` when `ux_surface: applicable`; leave an existing `ux.md` link untouched on backend-only runs.
- **Flat depth-1 supersession record and close-out deferral:** when superseding active entries, write a flat depth-1 supersession record (`<old-ID> -> <new-ID>`) in `execution.md` (returned in the `Wave L` receipt for parent merge). Repoint citing links in active working files in the same edit, leaving expected active-to-superseded links in untouched `docs/lifecycle/6-review/` and `docs/lifecycle/7-retro/` close-out files deferred until terminal Close-Out Publish (never edit close-out files in `Wave L`). Any supersession that narrows an `elicit.md` obligation requires explicit human authorization beforehand.
- **Master VCRM columns 1 to 4:** author one permanent ID per row in column 1, matching `V-Level`, `L-TST` ID, and a resolving Markdown link with GitHub heading anchor slug in column 4, with `- | pending | -` initial close-out cells in columns 5 to 7 (preserving columns 5 to 7 on existing rows).
- **Sanitization rule:** copy no secrets, credentials, personal data/PII, machine-local absolute paths, or raw logs into any master doc, stage index, VCRM cell, or topic file.

## Minimal Skeleton

```markdown
### Topic Entry (docs/lifecycle/3-plan/requirements/<topic>.md)
## L-REQ-1: Reject Expired Order Tokens
status: active
source: run orders-auth, REQ-1, YYYY-MM-DD
links: L-UC-1, L-INT-1, L-TST-1
When `POST /api/v1/orders` receives an expired bearer token, the orders API shall return HTTP 401 and `{"error":"token_expired"}` without writing order rows.

### Master-Doc Link Row (docs/lifecycle/prd.md)
- [L-REQ-1: Reject Expired Order Tokens](3-plan/requirements/orders-auth.md#l-req-1-reject-expired-order-tokens)

### Master VCRM Row (docs/lifecycle/test-procedure.md)
| Req / UC / NFR ID | V-Level | L-TST ID | Procedure | Coverage | Last Result | Last Run |
| --- | --- | --- | --- | --- | --- | --- |
| L-REQ-1 | Integration | L-TST-1 | [orders-auth](5-verify/procedures/orders-auth.md#l-tst-1-expired-token) | - | pending | - |

### Flat Depth-1 Supersession Record (execution.md, `<old-ID> -> <new-ID>`)
| Superseded -> Replacement | Reason | Elicit Authorization |
| --- | --- | --- |
| L-REQ-1 -> L-REQ-9 | Token error schema extended | n/a (or human-authorized: <note>) |
```

## Anti-Patterns and Reviewer Triggers

- **Lossy flattening (`MAJOR`, `impl_bug`):** merging multiple singular `REQ-n` entries into one `L-REQ` paragraph blob or stripping structured `L-UC`, `L-NFR`, `L-INT`, or `L-UX` fields during `Wave L`.
- **Master-doc bloat or copied bodies (`MAJOR`, `impl_bug`):** pasting topic entry bodies or `## L-*` headings into top-level master docs or leaving a master doc over `200` lines.
- **Breaking the `ux_surface` conditional invariant (`MAJOR`, `impl_bug`):** creating `ux.md` or `3-plan/ux/` when `ux_surface` is absent, or inserting `ux: absent` when `ux.md` already exists.
- **Meaning change edited in place or partial sync (`MAJOR`, `impl_bug`):** mutating semantics under an old ID instead of superseding, or omitting stage index rows, master-doc links, or `plan.md` ID back-fill.
- **Unrecorded supersession or stale active links (`MAJOR`, `impl_bug`):** superseding an active ID without logging a flat depth-1 `<old-ID> -> <new-ID>` record in `execution.md`, leaving stale superseded links outside untouched `docs/lifecycle/6-review/` and `docs/lifecycle/7-retro/` close-out files, or editing close-out files during `Wave L` instead of deferring close-out link updates to terminal Close-Out Publish.
- **Unauthorized `elicit.md` narrowing (`MAJOR`, `elicit_gap`):** superseding an entry in a way that narrows an `elicit.md` obligation without explicit human authorization recorded beforehand.
- **VCRM drift or secret/path leakage (`MAJOR`, `impl_bug`):** placing multiple IDs in VCRM column 1, overwriting existing close-out cells in columns 5 to 7, or copying secrets, PII, local paths, or raw logs.
