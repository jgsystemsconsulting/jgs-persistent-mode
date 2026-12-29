<!-- Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE. -->
<!-- SPDX-License-Identifier: MPL-2.0 -->

# Evolve Scope

## L-SCP-1: Opt-In Capability Evolution Audit and Batch Recursive Scope
status: active
source: run persistent-evolve-v080, L-SCP, 2026-12-29
links: L-ACT-1, L-ACT-2, L-UC-1, L-UC-2, L-UC-3, L-REQ-1, L-REQ-12, L-NFR-3, L-NFR-4

Adds opt-in multi-lens capability improvement auditing, planning-ready report and persistent `EVO-n` backlog generation, and a batch-approved recursive evolution loop to `jgs-persistent-mode` v0.8.0 via an isolated `persistent-evolve` skill, a thin pre-Phase-0 hook (`<= 5` body lines) in `persistent-mode`, an optional `pm-evolve` agent mirror, 7-host installer and release-gate parity (10 skills, 8 agents), and a stdlib-only fixture test suite.

Constraints enforced across scope: strict read-only audit invariant (no edits outside `.persistent-mode/evolve/` or a validated `--out <path>`), elevate-first default prioritizing `[ENHANCE]` and `[CONNECT]` over scope-expanding `[NEW]`, mandatory human approval gates before recursive implementation and before follow-up re-audits, bounded `--with-market` defaulting OFF, MPL-2.0 and plain-prose hygiene (zero U+2014 em dashes, `ISO 15288` without joint prefix), stdlib-only Python, read-only CI, and operator-gated `.ael/` contract updates.

Non-goals: no unsupervised autonomous feature building, no third-party Python dependencies, no replacement of defect sweeps or BMAD planning ownership, no rewrite of `docs/paper/v-lifecycle-rationale.pdf` (retaining its `v0.6.0` scope note), and no mutations to live global host installs during testing.
