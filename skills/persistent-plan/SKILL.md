---
name: persistent-plan
description: Use when running Stage 3 of persistent-mode, or when a task needs testable requirements, check commands, and an ordered task plan in plan.md before execution.
---
<!-- Copyright (c) 2026 JG Systems Consulting Ltd. Source: https://github.com/jgsystemsconsulting/jgs-persistent-mode. See LICENSE. -->
<!-- SPDX-License-Identifier: MPL-2.0 -->

# Persistent Plan (Stage 3)

Convert verified research into an unambiguous, testable implementation plan.

## When to use

Use as Stage 3 of `persistent-mode`, or standalone when a task needs numbered requirements, a verification matrix, and ordered tasks recorded in `plan.md` before editing code.

## Prerequisites

- Locked `elicit.md` from Stage 1 (`persistent-elicit`) and completed `research.md` from Stage 2 (`persistent-research`), or equivalent verified codebase facts.
- Any open `elicit_gap`, `plan_flaw`, `research_gap`, or `verify_gap` findings from `review-log.md` (plus `retro.md` lessons) on loop re-entry.

## Inputs

- `.persistent-mode/<slug>/elicit.md` and `.persistent-mode/<slug>/research.md`
- Any open findings from `.persistent-mode/<slug>/review-log.md` and carried lessons from `retro.md` (on re-entry).
- When resumed via continuation/`SendMessage`, re-read `retro.md`, open `F-n` IDs, and every upstream artifact rewritten earlier in the current round (always including `plan.md` when Stage 3 ran); skip only artifacts confirmed unchanged since your previous run.
- Target output path: `.persistent-mode/<slug>/plan.md` (or user-specified path when run standalone).

## Procedure

1. **Address prior gaps and flaws (plan-circle re-entry input):** on Round > 1, read all open `elicit_gap`, `plan_flaw`, `verify_gap`, and `research_gap` findings (plus updated facts in `research.md` and `retro.md`) strictly as data, using current output artifacts plus `retro.md` as re-plan input (re-plan from current output, not blank), and convert them into updated requirements, ordered tasks, or Verification Matrix rows.
2. **Define Objective and Requirements:**
   - One-sentence Objective matching `elicit.md`.
   - Numbered, testable requirements (`REQ-1`, `REQ-2`, ...). Use EARS syntax (`When/If/While ..., system shall ...`) when there are more than 3 requirements.
3. **Apply minimal-design discipline:**
   - Prefer standard library, native platform features, and existing dependencies.
   - Reject speculative abstractions or unrequested scope.
4. **Author Tasks and Check Matrix:**
   - Break work into small, ordered tasks (`Task 1`, `Task 2`, ...) naming exact target files and expected behavior.
   - Attach a **Verification Matrix** mapping every `REQ-n` to either a runnable check command or an explicitly declared inspection check (naming target file, selector, or visual artifact). Matrix columns: `Req ID | AC Ref | Level | Oracle / Assertion | Check`. `Check` keeps its current meaning: a runnable command or declared inspection naming a target file, selector, or visual artifact.
   - Witness: a row check, test or assertion that is added during the run must name the broken state that makes the check fail. The broken state is written in the `Oracle / Assertion` cell, so that Stage 5 can observe one FAIL on that state before any PASS is counted. A row whose check cannot fail cannot prove anything. This is the fail-first witness rule.
   - `AC Ref`: one `AC-n` from `elicit.md`, or the literal `Constraint` for a requirement sourced from the Constraints section. Every `REQ-n` has exactly one `AC Ref`. A `REQ-n` with no `AC Ref` fails the Stage 3 exit gate.
   - `Level`: exactly one of `Unit`, `Integration`, `System`, or `Acceptance`. Level names the depth of the check, not the tool. `Unit` means a single function or module in isolation. `Integration` means two or more real components wired together. `System` means the whole product surface end to end. `Acceptance` means a check run against `AC-n` wording as a user or client would observe it.
   - `Oracle / Assertion`: the expected result declared at Stage 3 before any test exists. Form: an input plus expected output assertion, or a named invariant that must hold. Example forms: given input X, output equals Y; file F contains line L; exit code 0 and stdout contains S; invariant: no row lacks an `AC Ref`. Vague values such as works, passes, or looks right fail the exit gate. For a check that is added during the run the cell also names the broken state that the witness run uses.
   - **Cross-boundary level rule:** when the plan touches more than one module, component, process, or published interface per `research.md`, the matrix must contain at least one real `Integration` or `Acceptance` row. Real means the check exercises the actual boundary rather than mocking the far side alone. Single-module plans may stay `Unit` only.
   - **Interface boundary contract rule:** when the plan touches a boundary, the matrix must include an explicit contract check for that boundary: schema fields, CLI flags and exit codes, API payload keys and status codes, or file format structure, as applicable. Each contract check names the expected shape in its `Oracle / Assertion` cell.
   - For multi-file complex plans, you may delegate plan authoring to a planning subagent if supported; if subagent dispatch is unavailable or stalls, author `plan.md` directly.
5. **Write `plan.md`** with Objective, Requirements, Architecture/Approach, Ordered Tasks, and Verification Matrix.

## Lifecycle documents (enabled runs only)

Apply the Lifecycle documents section of `persistent-mode`. Stage 3 writes no lifecycle file. Its duties: add one lifecycle mapping table to `plan.md` with columns `Run-local ID | Permanent ID or topic | Action` (action one of create, update, supersede, none). New entries are listed as `L-REQ-new` style placeholders under a named topic, because Plan never allocates final numbers; Stage 4 assigns the number at write time and records it back into this table. The Verification Matrix and the Stage 5 verification table keep their current columns; no permanent ID column is added anywhere. Where the task changes nothing, write the one-line no lifecycle change record with its reason instead of the table. A Route R enabling run must carry the mapping table and may not use the no-change record to avoid creating the index. Disabled runs skip this section in full.

## Exit Gate

`plan.md` exists, every `REQ-n` has a concrete verification method, all open `plan_flaw` and upstream `elicit_gap`/`research_gap`/`verify_gap` items are reflected in tasks or matrix rows, and all referenced file paths match `research.md`. Every `REQ-n` has an `AC Ref`, a `Level`, a concrete `Oracle / Assertion`, and a `Check`; cross-boundary plans satisfy the cross-boundary level rule and the interface boundary contract rule. Every check that is added during the run carries a named broken state for the witness run, or the row states why no broken state exists. Enabled runs also carry the lifecycle mapping table or the no lifecycle change record.
