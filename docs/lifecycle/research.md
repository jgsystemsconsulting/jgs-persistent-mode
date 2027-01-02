<!-- Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE. -->
<!-- SPDX-License-Identifier: MPL-2.0 -->

# Research Summary

Index reference: [Stage 2 Research](2-research/index.md)

## Research Scope

Codebase baseline inspections across `jgs-persistent-mode` releases: (1) `v0.8.0` external prior-art and baseline packaging study for `persistent-evolve`, and (2) `v0.11.0` local-only byte-budget, CRLF octet envelope, pinned-test preservation, `install.py` transform, and two-phase Case A loop-efficiency analysis for GitHub issue #7 (`11` skills, `8` agents, `13` bundled craft references).

## Technical and Domain Findings

- **Orchestrator headroom and worst-case CRLF envelope:** Baseline `v0.10.0` `skills/persistent-mode/SKILL.md` reached `76,727` B LF (`73` B headroom) and `77,015` B under worst-case Windows CRLF (`215` B over `76,800` B) because `install.py` writes platform newlines on Windows. Delegating duplicated stage prose to existing sibling skills and 13 bundled craft references (`<= 85` lines each) reclaims `19,893` B LF (`~19.4 KiB`; `56,834` B LF / `57,099` B worst-case CRLF with `19,701` B / `~19.2 KiB` buffer below `76,800` B) and shrinks cumulative 11-skill LF size from `186,418` B to `170,080` B while keeping all four issue #7 invariants inline for Gemini `.toml` and Cursor `.mdc` transforms.
- **Two-phase confirmation gate compatibility:** Splitting Convergence Case A into an unconfirmed direct `Plan -> Retro` transition (`unconfirmed_circles += 1`) plus one single final zero-edit confirmation pass lowers clean rounds from `2 * (1 + improve)` to `improve + 2` (`Iterative polish`: `improve=2 max-rounds=6`) while preserving all 3 pinned post-confirmation `Finish DONE` lines in `tests/test_lifecycle_fixtures.py`.
- **Dynamic 7-host installer and release gate:** `install.py` loops dynamically over 11 `KIT_SKILLS` and 8 `KIT_AGENTS` across all 7 hosts while `scripts/check_release.py` and read-only `.github/workflows/validate.yml` verify sorted expected inventories and exact `scripts/sync_version.py` regex counts.
- **Line-ending and sync invariants:** Existing fixture tests enforce exact per-file LF vs CRLF preservation (`SKILLS.md`, `docs/skill-usage.md`, `install.py`, `agents/pm-review.md`, and `skills/persistent-{execute,verify}/SKILL.md` CRLF; `skills/persistent-mode/SKILL.md`, `skills/persistent-{review,retro,setup}/SKILL.md`, all 13 `references/*.md`, `README.md`, `CHANGELOG.md`, `docs/guide.md`, and `docs/index.html` LF).

## Trade Studies

- [L-RES-1: Agent Packaging and Lens Dispatch Trade Study](2-research/evolve-trade-studies.md#l-res-1-agent-packaging-and-lens-dispatch-trade-study)
- [L-RES-2: Deterministic Elevate-First Scoring Rubric Trade Study](2-research/evolve-trade-studies.md#l-res-2-deterministic-elevate-first-scoring-rubric-trade-study)
- [L-RES-3: Persistent Audit Storage and Read-Only Boundary Trade Study](2-research/evolve-trade-studies.md#l-res-3-persistent-audit-storage-and-read-only-boundary-trade-study)
- [L-RES-4: Reclaiming Ten KiB Durable Headroom on Persistent Mode Orchestrator](2-research/issue7-trade-studies.md#l-res-4-reclaiming-ten-kib-durable-headroom-on-persistent-mode-orchestrator)
- [L-RES-5: Structuring Single Final Confirmation Pass While Preserving Lifecycle Finish Done Guards](2-research/issue7-trade-studies.md#l-res-5-structuring-single-final-confirmation-pass-while-preserving-lifecycle-finish-done-guards)

## Open Unknowns and Constraints

- **AEL contract gate:** `.ael/system.k` governs `36` entities (`27/27` public Python symbols) and `.ael/ael.pins` pins 14 installer, release-gate, and test anchors; all `.ael/` updates remain strictly operator-gated with byte-identical pins and pinned tests.
- **Rationale paper version note:** `docs/paper/v-lifecycle-rationale.pdf` remains intentionally unchanged and retains its `It describes v0.6.0.` note in `README.md` and `docs/index.html`.
- **Windows path normalization and non-dereferencing checks:** Both `--out <path>` refusal and depth-1 `<root>/coverage/` / `<root>/htmlcov/` `F-full` exclusions must apply exact directory-entry and non-dereferencing symlink/junction checks so protected or nested paths cannot be bypassed on Windows.
