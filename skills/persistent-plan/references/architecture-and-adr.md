<!-- Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE. -->
<!-- SPDX-License-Identifier: MPL-2.0 -->

# Architecture, Interface Contract, and ADR Reference (Stage 3)

## Purpose and Load Trigger

- Bundled fallback for companion slot `architecture` (canonical companion: `se-architecture` from optional `jgsystemsconsulting/jgs-se-skills`).
- Load in Stage 3 (`persistent-plan`) on cross-boundary changes, new/modified interfaces, or when planning `L-CMP`, `L-INT`, or `L-DEC` lifecycle entries.
- Skip on isolated single-function changes that introduce no component, interface, or design-decision delta.

## Quality Rules

- **Minimal-design ladder:** solve each design need at the earliest rung that holds:
  1. Reuse existing repo helper or established module pattern.
  2. Use language `stdlib`.
  3. Use native platform or OS capability.
  4. Use an already-installed dependency.
  5. Write the minimum working code; reject speculative abstractions, plugin layers, or wrappers built for hypothetical future reuse.
- **Component clarity (`L-CMP`):** give each component one coherent responsibility, exact owned file/directory paths, and explicit dependency direction (what it calls vs what calls it; no hidden circular imports).
- **Explicit boundary contract (`L-INT`):** every cross-module, CLI, HTTP, IPC, or storage boundary must specify:
  - Inputs and schema (field names, types, required vs optional, validation bounds).
  - Outputs and status/exit codes (success payload shape and codes).
  - `error modes` (concrete failure classes, status/exit codes, retryability, no silent swallow).
  - `trust boundary` and auth (untrusted caller inputs, authN/authZ checks, sanitization).
  - Idempotency, ordering, and versioning rules where state mutation or external consumers exist.
- **Decision record discipline (`L-DEC` ADR):** capture non-trivial trade-offs with `Context`, `Decision`, `Options Considered` (including rejected options and why), `Consequences` (positive and negative), and `Reversibility` (one-way door vs easy rollback plan).

## Minimal Skeleton

```markdown
## L-CMP-n: <Component Name>
status: active
source: run <slug>, Task 1, YYYY-MM-DD
links: L-REQ-n, L-INT-n
- Responsibility: <single cohesive responsibility>
- Owned paths: `<src/module_a/>`
- Dependencies: calls `<stdlib>`, `<L-CMP-m>`; called by `<caller>`

## L-INT-n: <Boundary Contract Name>
status: active
source: run <slug>, REQ-1, YYYY-MM-DD
links: L-CMP-n, L-REQ-n
- Inputs / Schema: `<payload fields, types, bounds>`
- Outputs / Status Codes: `<200/0 shape and fields>`
- Error modes: `<400/401/409/503 or non-zero exit codes and handling>`
- Trust boundary: `<caller trust level, auth check, input validation>`
- Idempotency / Versioning: `<key/header or version policy>`

## L-DEC-n: <Decision Title>
status: active
source: run <slug>, Task 1, YYYY-MM-DD
links: L-RES-n, L-CMP-n
- Context: <constraint or problem forcing a choice>
- Decision: <chosen approach>
- Options Considered: <Option A chosen; Option B rejected because ...>
- Consequences: <trade-offs accepted>
- Reversibility: <rollback steps or migration cost>
```

## Anti-Patterns and Reviewer Triggers

- **Missing boundary contract fields (`MAJOR`, `plan_flaw`):** cross-boundary `L-INT` omitting payload schema, `error modes`, or `trust boundary` rules.
- **Speculative abstraction (`MAJOR`, `plan_flaw`):** adding generic frameworks, extra indirection, or new dependencies when `stdlib` or an existing repo helper satisfies the requirement.
- **Rubber-stamp ADR (`MAJOR`, `plan_flaw`):** `L-DEC` stating only the chosen option while omitting rejected alternatives, negative consequences, or `Reversibility`.
- **Ambiguous ownership (`MAJOR`, `plan_flaw`):** two components claiming overlapping mutable state or unclear dependency direction.
- **ADR prose polish (`MINOR`, `plan_flaw`):** wording clarity improvements where decision, options, consequences, and reversibility are already grounded.
