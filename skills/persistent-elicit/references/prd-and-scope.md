<!-- Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE. -->
<!-- SPDX-License-Identifier: MPL-2.0 -->

# PRD and Scope Craft Reference (Stage 1)

## Purpose and Load Trigger

- Bundled fallback for companion slot `prd-scope` (canonical companion: `se-prd-scope` from optional `jgsystemsconsulting/jgs-se-skills`).
- Load in Stage 1 (`persistent-elicit`) for feature, behavior, or scope tasks.
- Skip on trivial `lifecycle: no change` tasks that alter no observable behavior or product contract.
- Stage 1 records proposed `L-ACT` and `L-SCP` deltas in `elicit.md` only; never writes `docs/lifecycle/` directly.

## Quality Rules

- **Measurable `AC-n` rubric:** every acceptance criterion states an observable outcome and explicit boundary condition that an independent verifier can pass or fail without guessing. Never renumber existing `AC-n` IDs across rounds; append new criteria at the next free number.
- **Actor discipline (`L-ACT`):** define each human or external system actor by role, primary goal, and explicit permission or capability boundary. Omit generic "user" placeholders when distinct privilege levels exist.
- **Explicit scope fence (`L-SCP`):** separate concrete in-scope deliverables from concrete non-goals and operational constraints. Name adjacent capabilities excluded on purpose so downstream stages do not drift.
- **Conditional UX classification:** record exactly one UX marker in `elicit.md` on every lifecycle-enabled run:
  - `ux_surface: applicable` when the task creates or changes interactive UI screens, views, forms, or visual workflows.
  - `ux_surface: absent (<reason>)` for CLI, API, library, daemon, or backend-only changes.
- **Compact `prd.md` master map:** keep `docs/lifecycle/prd.md` at `<= 200` lines as a link-only map pointing to `1-elicit/index.md`, `3-plan/index.md`, and topic files. Move full actor, scope, use-case, and requirement bodies into topic files.
- **Grounded scoping:** resolve codebase facts by reading files before asking the user; ask only true product or boundary choices.

## Minimal Skeleton

```markdown
## Acceptance Criteria (elicit.md)
- AC-1: Given <precondition/input>, when <action>, <observable outcome within boundary>.
- ux_surface: applicable | absent (<reason>)

## L-ACT-n: <Actor Role>
status: active
source: run <slug>, AC-1, YYYY-MM-DD
links: L-SCP-n
- Role: <who or what external system interacts>
- Primary goal: <outcome this actor seeks>
- Permission boundary: <allowed actions and explicit denials>

## L-SCP-n: <Scope Boundary or Non-Goal>
status: active
source: run <slug>, AC-1, YYYY-MM-DD
links: L-ACT-n
- In scope: <concrete included capability and boundary>
- Non-goals: <explicit excluded capability or deferred phase>
- Constraints: <security, compatibility, platform, or budget invariant>
```

## Anti-Patterns and Reviewer Triggers

- **Untestable `AC-n` (`MAJOR`, `elicit_gap`):** subjective wording ("clean", "intuitive", "works well") with no observable outcome or boundary.
- **Implicit non-goals (`MAJOR`, `elicit_gap`):** omitting explicit exclusions on multi-surface changes, causing silent scope creep in Stages 3-4.
- **Missing or wrong `ux_surface` marker (`MAJOR`, `elicit_gap`):** omitting `ux_surface: applicable` or `ux_surface: absent (<reason>)`, or marking a CLI-only change `applicable`.
- **Bloated `prd.md` (`MAJOR`, `impl_bug`):** copying full `L-ACT`, `L-SCP`, `L-UC`, or `L-REQ` bodies into `prd.md` instead of keeping `prd.md` a compact `<= 200`-line link-only map.
- **Renumbering `AC-n` on Round > 1 (`MAJOR`, `elicit_gap`):** breaks traceability from prior `plan.md`, `verification.md`, and `review-log.md` findings.
