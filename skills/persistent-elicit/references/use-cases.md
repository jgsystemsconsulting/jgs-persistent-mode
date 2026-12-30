<!-- Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE. -->
<!-- SPDX-License-Identifier: MPL-2.0 -->

# Use-Case Craft Reference (Stage 1)

## Purpose and Load Trigger

- Bundled fallback for companion slot `use-cases` (canonical companion: `se-use-cases` from optional `jgsystemsconsulting/jgs-se-skills`).
- Load in Stage 1 (`persistent-elicit`) whenever user or external-system journeys, workflows, or `L-UC` lifecycle deltas are in scope.
- Skip for pure internal refactors or single-function fixes that add or alter no actor-visible journey.
- Stage 1 drafts `L-UC` deltas in `elicit.md`; Stage 4 (`Wave L`) allocates permanent `L-UC-n` IDs under `docs/lifecycle/1-elicit/use-cases/` and links them from `prd.md`.

## Quality Rules

- **Cockburn lightweight structure:** every `L-UC` entry declares six explicit fields: `Primary Actor`, `Preconditions`, `Trigger`, numbered `Main Success Flow`, `Alternate and Exception Flows`, and `Postconditions`.
- **Verb-object title:** name each use case as an actor goal (`Rotate API Token`, `Export Audit Log`), never as a subsystem or screen name.
- **Observable numbered steps (`Main Success Flow`):** write 3 to 8 crisp steps alternating actor intent and system response. Each step states a visible interaction or state transition, not internal class or table mechanics.
- **Failure coverage (`Alternate and Exception Flows`):** include at least one explicit failure, validation, timeout, or permission-rejection branch on every failure-prone operation (auth, I/O, network, state mutation). Key each branch to the triggering step number (for example `2a`, `4a`).
- **Dual `Postconditions`:** record both the success end state (guaranteed after main flow) and the failure end state (minimal guarantee: no partial write, secret leak, or corrupt state).
- **UI and storage neutrality:** describe what crosses the actor-system boundary without hard-coding widget layouts, CSS classes, or internal DB table names.
- **Downstream traceability:** reference the `L-ACT` actor and `L-SCP` boundary in `links:` so Stage 3 requirements (`REQ-n` / `L-REQ`) trace directly to concrete steps and exception paths.

## Minimal Skeleton

```markdown
## L-UC-n: <Verb-Object Title>
status: active
source: run <slug>, AC-1, YYYY-MM-DD
links: L-ACT-n, L-SCP-n

- **Primary Actor:** <L-ACT-n role>
- **Preconditions:** <verified state required before trigger>
- **Trigger:** <actor action or external event that starts the flow>
- **Main Success Flow:**
  1. Actor submits <request or input>.
  2. System validates <rule or permission>.
  3. System performs <observable state change>.
  4. System returns <observable confirmation or output>.
- **Alternate and Exception Flows:**
  - `2a` Validation or permission fails: System rejects input with <error class>; flow ends in failure postcondition.
  - `3a` Downstream dependency unavailable: System aborts atomically without partial mutation; returns retryable error.
- **Postconditions:**
  - Success: <persisted state and visible outcome>.
  - Failure: <unchanged baseline state and safe error signal>.
```

## Anti-Patterns and Reviewer Triggers

- **Single-paragraph narrative blob (`MAJOR`, `elicit_gap`):** prose summary omitting `Preconditions`, `Trigger`, or numbered `Main Success Flow` steps.
- **Happy-path-only failure-prone flow (`MAJOR`, `elicit_gap`):** `L-UC` mutating state or crossing a trust boundary with zero `Alternate and Exception Flows` rejection or failure branch.
- **Implementation leakage (`MINOR` or `MAJOR`, `elicit_gap`):** embedding UI widget coordinates, SQL table columns, or internal helper names inside use-case steps instead of actor-observable outcomes.
- **Over-long flow (> 8 steps) (`MINOR`, `elicit_gap`):** split sub-goals into a separate `L-UC` or compress low-level mechanical clicks into goal-level steps.
- **Optional alternate flow polish (`MINOR`, `elicit_gap`):** non-critical branch wording improvement when core failure path is already covered.
