<!-- Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE. -->
<!-- SPDX-License-Identifier: MPL-2.0 -->

# EARS Requirements and NFR Craft Reference (Stage 3)

## Purpose and Load Trigger

- Bundled fallback for companion slot `requirements` (canonical companion: `se-requirements` from optional `jgsystemsconsulting/jgs-se-skills`).
- Load in Stage 3 (`persistent-plan`) whenever authoring `REQ-n`, `L-REQ`, or `L-NFR` entries.
- Governs functional requirements in `plan.md` and the lifecycle `L-REQ`/`L-NFR` payloads carried into Stage 4 (`Wave L`) via `L-REQ-new` / `L-NFR-new` mapping rows.

## Quality Rules

- **Nine requirement quality characteristics (NASA SE / ISO 29148):** every `REQ-n` and `L-REQ-n` must be `Necessary` (traces to an `AC-n` or `Constraint`), `Appropriate` (states what, not accidental internals), `Unambiguous` (one interpretation), `Complete` (all conditions and bounds stated), `Singular` (one testable obligation), `Feasible` (buildable within constraints), `Verifiable` (provable via `T`/`A`/`D`/`I`), `Correct` (matches verified facts), and `Conforming` (follows EARS and ID rules).
- **5+1 EARS patterns:** author functional requirements using one exact syntactic pattern:
  - `Ubiquitous`: `The <system> shall <response>.`
  - Event-driven: `When <event>, the <system> shall <response>.`
  - State-driven: `While <state>, the <system> shall <response>.`
  - Optional feature: `Where <feature>, the <system> shall <response>.`
  - Unwanted behavior: `If <fault>, then the <system> shall <response>.`
  - `Complex`: combine two or more clauses in order (`While <state>, when <event>, the <system> shall <response>.`).
- **Strict singular-obligation rule:** put exactly one testable `shall` obligation per `REQ-n` or `L-REQ-n`. Split compound requirements joined by "and" across distinct behaviors into separate IDs so each row maps cleanly to its own verification oracle.
- **Weak-word ban:** never use vague qualifiers or open-ended lists: `fast`, `easy`, `appropriate`, `robust`, `user-friendly`, `seamless`, `flexible`, `etc.`, or undefined `and/or`. Replace each with a concrete threshold, explicit enum, or bounded condition.
- **Quantified `L-NFR` rule:** every non-functional requirement (latency, throughput, memory, availability, security, accessibility) declares a numeric target, operating load/condition, and repeatable measurement method.

## Minimal Skeleton

```markdown
### Run-local Requirement (plan.md)
- REQ-1 (AC-1): When <trigger event>, the <component> shall <single observable response within bound>.

## L-REQ-n: <Singular Capability Title>
status: active
source: run <slug>, REQ-1, YYYY-MM-DD
links: L-UC-n, L-SCP-n
When <trigger event>, the <component> shall <single observable response within bound>.

## L-NFR-n: <Quality Attribute Title>
status: active
source: run <slug>, REQ-2, YYYY-MM-DD
links: L-REQ-n

| Metric | Target | Condition/Load | Measurement |
| --- | --- | --- | --- |
| p95 response latency | <= 250 ms | 100 req/s warm cache | Benchmark script against staging endpoint |
```

## Anti-Patterns and Reviewer Triggers

- **Compound mega-requirement (`MAJOR`, `plan_flaw`):** bundling two or more independent obligations into one `REQ-n` or `L-REQ-n` (for example "validate token, write audit row, and emit webhook").
- **Weak or unverifiable wording (`MAJOR`, `plan_flaw`):** using banned weak words (`fast`, `easy`, `appropriate`, `robust`, `user-friendly`, `seamless`, `flexible`, `etc.`, undefined `and/or`) with no measurable oracle.
- **Unquantified `L-NFR` (`MAJOR`, `plan_flaw`):** quality claim lacking a numeric `Target`, `Condition/Load`, or `Measurement` column value.
- **Premature implementation lock-in (`MINOR` or `MAJOR`, `plan_flaw`):** mandating an internal helper or data structure inside a requirement without a stated architectural or platform constraint rationale.
- **EARS phrasing polish (`MINOR`, `plan_flaw`):** singular, verifiable obligation whose clause wording can be tightened to match exact EARS syntax.
