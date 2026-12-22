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

## AD-7
status: accepted
source: 2026-12-22-lifecycle-documents

Opt-in is file presence plus one enabling-run exception, not configuration. docs/lifecycle/index.md existing at Phase 0 enables lifecycle documents at the fixed docs/lifecycle/ location, per root, and that presence is the whole test for every later run. Where the file is absent, an explicit user request recorded as an acceptance criterion in elicit.md makes that one run enabled from Stage 1 for the roots the criterion names, and Execute creates the file with the first real stage content. The pack never creates the file unasked. New state.md lifecycle fields are written only when enabled, and an older state.md without them reads as disabled unless elicit.md records the enabling request.

## AD-8
status: accepted
source: 2026-12-22-lifecycle-documents

Permanent IDs sit in a separate L- namespace so run-local AC-n, REQ-n and F-n keep restarting each run unchanged. The stage index is the allocator of record: Plan proposes new entries without final numbers, and the writing stage re-reads the index and takes the next free number at the moment of the write. The single mapping authority is one lifecycle mapping table in plan.md, so the verification matrix and verification table keep their existing columns.

## AD-9
status: accepted
source: 2026-12-22-lifecycle-documents

Close-out uses a staged payload plus a bounded publish step, and the Confirmation Fingerprint Rule gains no exclusion of any kind. The full fingerprint comparison that applies at the terminal gate runs first; straight after the gate decision the orchestrator captures a manifest (path plus sha256 for every path in that fingerprint) and gate copies of payload target files and indexes under .persistent-mode/<slug>/, publishes only payload entries and fields inside the close-out write set, then captures a second manifest. Every added or changed path must sit in the write set and be named in the payload, no path may be deleted, and entries and index rows outside the payload must match their gate copies. That manifest comparison is the proof that the reviewed tree did not change. Any failure re-enters Verify instead of finishing.

## AD-10
status: accepted
source: 2026-12-22-lifecycle-documents

The index stays correct by same-edit updates plus a Verify prose check, with no new script, skill or agent. The pack is prose installed into other repositories, so a shipped index generator would add install surface and a runtime assumption for a check an agent can perform on small index files. Entry headings are the source of truth, index rows mirror them, and a repository may add its own checker without the pack depending on it.

## AD-11
status: accepted
source: 2026-12-22-lifecycle-documents

Lifecycle writing is single-writer per repository root and lifecycle editing stays inside the existing skills and pm-* mirrors. Where another enabled run is IN_PROGRESS or BLOCKED for the same root, Phase 0 names it with its last update and the user picks defer (the default with no answer) or abandoned. A run picked as abandoned gets a note in its state.md; if it is later resumed it finishes deferred and publishes nothing, so the writer never races the index allocator. No lock file is added under docs/lifecycle/ because state.md under .persistent-mode/ already records which runs are live. The exact 9-skill and 7-agent release surface is preserved.
