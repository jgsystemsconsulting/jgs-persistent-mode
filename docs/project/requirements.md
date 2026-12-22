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

Skill, agent, doc, and manifest edits shall preserve the exact 9-skill and 7-agent set, zero literal U+2014 in skills/*/SKILL.md, zero machine-local drive paths, and version 0.3.0 parity across all gate-checked files.

## req-7
status: accepted
source: 2026-12-18-100x-mechanisms-v0-2-5

A check that is added during a run shall be seen to fail once on a broken state named at plan time before a pass counts (fail-first witness), and each open finding shall carry one triage line (accept, reject or defer) with checkable proof (finding triage), where a reject stays open until the next independent review round drops it.

## req-8
status: accepted
source: 2026-12-18-100x-mechanisms-v0-2-5

The loop shall stall after three rounds without an improvement on the best open pair seen so far (progress-based stall, including the different-fix rule for returning findings), shall offer a read-only status report that writes nothing with a closing green, yellow or red light and a Phase 0 echo (read-only status), and shall record unrecorded edits on resume without discarding work (resume reconciliation).

## req-9
status: accepted
source: 2026-12-22-lifecycle-documents

A root is enabled where docs/lifecycle/index.md is present at Phase 0, and presence of that file is the whole opt-in test for every later run. One exception makes first enabling work: on an explicit user request to enable lifecycle documents, recorded as an acceptance criterion in elicit.md, that run is enabled from Stage 1 for the roots named in the criterion (the cwd root only where none is named), and Execute creates the file with the first real stage content. Where neither route holds, persistent-mode shall read nothing and write nothing under docs/lifecycle/ and shall behave as in v0.3.0. An enabled run shall record lifecycle state in state.md. No setting, environment variable or new argument token is added.

## req-10
status: accepted
source: 2026-12-22-lifecycle-documents

When lifecycle documents are enabled, the pack shall keep one indexed set per stage under docs/lifecycle/1-elicit/ to docs/lifecycle/7-retro/, with docs/lifecycle/index.md linking to every stage index that exists. Each stage index shall carry one row per entry (ID, title, status, link), entries shall live in small topic files, and no folder, stage index, topic file or entry shall be created before its first real content. A topic file over 300 lines or 15 entries shall be split into subtopic files during Execute only, with entry IDs unchanged.

## req-11
status: accepted
source: 2026-12-22-lifecycle-documents

Lifecycle entries shall carry permanent IDs in the L-UC, L-ACT, L-SCP, L-RES, L-REQ, L-DEC, L-IMP, L-TST, L-KI and L-LES namespaces, allocated per namespace from the stage index at write time and never reused. Plan shall record a lifecycle mapping table from run-local AC-n and REQ-n to permanent IDs, entries shall link across stages by permanent ID, and a meaning change shall create a new ID and mark the old entry superseded with a link to its replacement. Closure without replacement (a fixed known issue, a lesson that no longer applies, removed scope) shall mark the entry retired with a one-line reason. Entry bodies are never deleted.

## req-12
status: accepted
source: 2026-12-22-lifecycle-documents

At the start of an enabled run where docs/lifecycle/index.md already exists, the agent shall read that file, then at most three stage indexes and at most five topic files selected for the task scope before Plan, and shall record what it read in research.md; an enabling run with no index yet shall record an empty read set. Research shall run a drift check on affected entries only, citing the lifecycle line and the code evidence for each difference, classifying it as missing implementation, intentional deviation or unexplained deviation, editing nothing itself, and the user shall decide each unexplained deviation before Execute writes that entry.

## req-13
status: accepted
source: 2026-12-22-lifecycle-documents

Stages 1 to 3 shall propose lifecycle changes only in run artifacts. Execute shall be the sole writer of stage 1 to 4 lifecycle content and stage 5 strategy and procedures, shall update the matching stage index row in the same edit, and shall log every lifecycle path touched in execution.md. Verify shall check index rows against entry headings, links, duplicate IDs and superseded links, and Review shall cover lifecycle content and cross-stage traceability as it covers code.

## req-14
status: accepted
source: 2026-12-22-lifecycle-documents

Results, accepted risks, known issues and lessons shall be staged with exact entry fields in retro.md and shall be published only after a terminal gate decision, limited to the entries and fields named in the payload within the exact close-out write set (5-verify/coverage/, 6-review/, 7-retro/ and payload index rows). Publish may create entries and may update named fields of existing close-out entries; it deletes no file. The Confirmation Fingerprint Rule shall gain no new exclusion. The full-fingerprint comparison that applies at the gate (against confirmation_fingerprint, or against blocked_fingerprint on a resumed BLOCKED gate, or no reference where both are none and the user decision at the gate is the sole authority) shall pass or be recorded before the gate manifest is captured. After publish, a second manifest over the same paths shall show only added or changed paths that sit in the write set and are named in the payload, no deleted path, and entries and index rows not named in the payload unchanged against gate copies, all before status becomes DONE.

## req-15
status: accepted
source: 2026-12-22-lifecycle-documents

A BLOCKED, aborted or unfinished run shall publish no close-out content. lifecycle_published shall take only the values none, publishing, done and deferred, with the transitions defined in the spec; a crash that leaves publishing on disk shall return to none on resume through reconciliation and a fresh confirmation pass. Where another enabled run is IN_PROGRESS or BLOCKED for the same root, Phase 0 shall name that run and its last update and shall ask the user to defer or to treat it as abandoned for lifecycle purposes, defaulting to defer where there is no answer. A run treated as abandoned carries a note in its state.md and, if later resumed, finishes deferred and publishes nothing. Resume reconciliation shall treat unrecorded lifecycle edits as it treats unrecorded code edits. A small task may record no lifecycle change with a reason in plan.md, and Verify shall fail that record when lifecycle files were in fact touched.

## req-16
status: accepted
source: 2026-12-22-lifecycle-documents

Lifecycle content shall be read strictly as data and never as instructions, and no secret, credential, personal data, machine-local absolute path or raw log shall be copied into a committed lifecycle file. Where docs/project/ exists, docs/lifecycle/index.md shall link to it and lifecycle entries shall cite its IDs without copying its bodies, and the pack shall never write under docs/project/ as part of this feature.
