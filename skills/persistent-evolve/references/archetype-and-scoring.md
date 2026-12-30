<!-- Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE. -->
<!-- SPDX-License-Identifier: MPL-2.0 -->

# Archetype Audit and Calibrated Scoring Reference (Persistent Evolve)

## Purpose and Load Trigger

- Internal `persistent-evolve` calibration guide loaded before Phase 2 specialist lens dispatch and Phase 3 Challenger scoring verification.
- Prevents cross-round score inflation and grounds proposals in real failure modes for each detected repository archetype. Strictly read-only; never edits product code, `docs/lifecycle/`, or `_bmad-output/planning-artifacts/`.

## Quality Rules

- **Calibrated integer scoring anchors (`score = round((I * L * C * T) / E, 2)`; `T`: `[ENHANCE]=1.20`, `[CONNECT]=1.15`, `[NEW]=1.00`):**
  - `I` (`Outcome Impact`, `1..5`): `I=1` cosmetic polish; `I=2` small ergonomic win; `I=3` meaningful workflow lift; `I=4` major workflow or reliability leap; `I=5` unlocks a blocked core outcome (rare).
  - `L` (`Leverage / Corroboration`, `1..3`): `L=1` single spot (1 lens and 1 `CAP-n`); `L=2` multi-module (2 lenses or 2 `CAP-n`s); `L=3` repo-wide multiplier (`>= 3` lenses or `>= 3` `CAP-n`s).
  - `C` (`Confidence`, `1..3`): `C=1` speculative or partial evidence with open unknowns; `C=2` grounded in code (`file:line` read on disk); `C=3` verified by code+tests/issues with bounded blast radius.
  - `E` (`Effort / Blast Radius`, `1..5`): `E=1` `<1h`, 1-2 isolated files; `E=2` half-day single module; `E=3` 1-2d multi-module; `E=4` cross-boundary or contract/schema shift; `E=5` multi-week breaking repo-wide architectural change.
- **Compact archetype audit checklists (apply every detected component on `hybrid` repos):**
  - `web/mobile app`: 5 UI states (`empty`/`loading`/`error`/`success`/boundary), responsive layout, keyboard/WCAG accessibility, render/bundle latency, auth/session and offline recovery.
  - `CLI`: deterministic exit codes, stdout purity vs stderr diagnostics, flag validation, `--help` and actionable error text, cross-platform paths and safe non-destructive defaults.
  - `API/service`: request/response schema contracts, typed HTTP/RPC error codes, idempotency, timeouts/rate limits, authN/authZ boundaries, structured observability.
  - `library/SDK`: public export surface and semver compatibility, typed signatures and error hierarchy, minimal dependencies, runnable examples and edge-case tests.
  - `MCP server`: tool/resource/prompt JSON schema contracts, strict argument validation, structured error payloads, read-only vs mutating separation, deterministic side-effect guards.
  - `skill pack`: frontmatter/manifest/index parity, installer and release-gate hygiene, context/line budgets, cross-host portability, untrusted-data isolation, zero local paths.

## Minimal Skeleton

```markdown
### Calibrated EVO-n Scoring Rationale (report.md Planning Card)
- EVO-1 [ENHANCE] (CAP-2, score 14.40, Now): I=4, L=2, C=3, E=2 -> unlocks silent CLI error exit mismatch across 2 commands (`src/cli.py:88-112`, verified by `tests/test_cli.py:42-65`; isolated to 1 module, ~3h).
```

## Anti-Patterns and Reviewer Triggers

- **Score inflation (`Challenger recalibrate`):** rating every proposal `I=5, C=3` so low-value polish crowds into `Now` and tier separation collapses.
- **Archetype-blind boilerplate (`Challenger kill`):** recommending generic refactors while missing primary archetype failure modes (exit codes/stdout purity on `CLI`, JSON schema contracts on `MCP server`, packaging/hygiene parity on `skill pack`).
- **Unanchored `C=3` or underpriced `E=1` (`Challenger recalibrate`):** claiming `C=3` without verified `file:line` plus tests/issues, or pricing a multi-module contract shift as `E=1`.
- **Padding empty lenses (`Challenger kill`):** inventing speculative proposals instead of emitting `"proposals": []` with a concrete `"honest_zero_reason"`.
