# Requirements

## req-1
status: accepted
source: 2026-12-17-v-model-traceability-levels

Stage 1 Acceptance Criteria shall be numbered AC-1, AC-2, ... in elicit.md so every downstream REQ-n and test traces to an explicit AC ID.

## req-2
status: accepted
source: 2026-12-17-v-model-traceability-levels

Stage 3 plan.md Verification Matrix shall include AC Ref (AC-n or Constraint), Level (Unit | Integration | System | Acceptance), and Oracle / Assertion columns defined upfront so Stage 4 cannot author self-passing tests without a pre-declared oracle.

## req-3
status: accepted
source: 2026-12-17-v-model-traceability-levels

When plan.md crosses module or component boundaries, plan.md shall mandate at least one real Integration or Acceptance check and an explicit interface boundary contract check (schemas, CLI flags, API payloads, file formats).

## req-4
status: accepted
source: 2026-12-17-v-model-traceability-levels

Stage 5 verification.md Requirement Verification Table shall use columns Req ID | AC Ref | Level | Check | Status | Evidence so bidirectional traceability and V-level coverage are preserved.

## req-5
status: accepted
source: 2026-12-17-v-model-traceability-levels

Stage 6 review shall check bidirectional AC-n <-> REQ-n traceability, Level coverage, and that Stage 4 honored the Stage 3 pre-declared Assertion Oracle, flagging orphans and mocked-only cross-boundary verification with existing root causes.

## req-6
status: accepted
source: 2026-12-17-v-model-traceability-levels

Skill, agent, doc, and manifest edits shall preserve the exact 9-skill and 7-agent set, zero literal U+2014 in skills/*/SKILL.md, zero machine-local drive paths, and version 0.2.4 parity across all gate-checked files.
