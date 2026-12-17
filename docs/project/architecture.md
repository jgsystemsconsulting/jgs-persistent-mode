# Architecture

## AD-1
status: accepted
source: 2026-12-17-v-model-traceability-levels

Extend existing markdown tables and skill text in place. Do not add skills, agents, scripts, or a separate traceability tool. Table columns carry traceability; no external schema or generator.

## AD-2
status: accepted
source: 2026-12-17-v-model-traceability-levels

AC Ref values are AC-n or the literal Constraint. Constraint covers requirements sourced from the Constraints section rather than an acceptance criterion. No third value.

## AD-3
status: accepted
source: 2026-12-17-v-model-traceability-levels

Oracle / Assertion is declared at Stage 3 per REQ-n as input and output assertions or invariants. Stage 4 implements tests against that oracle. Stage 6 flags tests written without a pre-declared oracle.

## AD-4
status: accepted
source: 2026-12-17-v-model-traceability-levels

Cross-boundary determination is made by the plan author from research.md facts: the plan touches more than one module, component, process, or published interface. When true, at least one Integration or Acceptance level row is mandatory.

## AD-5
status: accepted
source: 2026-12-17-v-model-traceability-levels

Version 0.2.4 bump touches RELEASE-INFO.txt, the three JSON manifests, CHANGELOG.md, CITATION.cff, README.md, and docs/index.html only for parity. validate.yml is read-only unless the parity check proves an edit is needed.
