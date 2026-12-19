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

A version bump is applied by the sync script across RELEASE-INFO.txt, the three JSON manifests, CHANGELOG.md, CITATION.cff, README.md and docs/index.html, and the release gate checks that the same version appears in each of them. The validate workflow stays read-only unless a parity check proves that an edit is needed.

## AD-6
status: accepted
source: 2026-12-18-100x-mechanisms-v0-2-5

The five cross-stage rules (fail-first witness, finding triage, progress-based stall, read-only status, resume reconciliation) are prose inside the existing skills and agent mirrors. No skill or agent is added, the release helper `scripts/sync_version.py` is the only added script, no heading or frontmatter key is added, and the only state schema additions are the two stall counters and `blocked_fingerprint`. A rejected finding keeps the OPEN status with the reject recorded in the rationale, so the review-log schema is unchanged.
