---
name: persistent-plan
description: Use when running Stage 3 of persistent-mode, or when a task needs testable requirements, check commands, and an ordered task plan in plan.md before execution.
---
<!-- Copyright (c) 2026 JG Systems Consulting Ltd. Source: https://github.com/jgsystemsconsulting/jgs-persistent-mode. See LICENSE. -->
<!-- SPDX-License-Identifier: MIT -->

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
   - Attach a **Verification Matrix** mapping every `REQ-n` to either a runnable check command or an explicitly declared inspection check (naming target file, selector, or visual artifact).
   - For multi-file complex plans, you may delegate plan authoring to a planning subagent if supported; if subagent dispatch is unavailable or stalls, author `plan.md` directly.
5. **Write `plan.md`** with Objective, Requirements, Architecture/Approach, Ordered Tasks, and Verification Matrix.

## Exit Gate

`plan.md` exists, every `REQ-n` has a concrete verification method, all open `plan_flaw` and upstream `elicit_gap`/`research_gap`/`verify_gap` items are reflected in tasks or matrix rows, and all referenced file paths match `research.md`.
