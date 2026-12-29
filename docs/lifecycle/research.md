<!-- Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE. -->
<!-- SPDX-License-Identifier: MPL-2.0 -->

# Research Summary

Index reference: [Stage 2 Research](2-research/index.md)

## Research Scope

Codebase baseline inspection of `jgs-persistent-mode` (`v0.7.0` at `cdb1420`) and external prior-art comparison across portable repository audit and roadmap skills to establish minimal-bloat packaging, deterministic scoring, persistent storage, 7-host installer/CI parity, and `.ael/` contract safety for `persistent-evolve` v0.8.0.

## Technical and Domain Findings

- **Orchestrator hook budget:** `skills/persistent-mode/SKILL.md` sits near 75 KiB with strict LF line endings; inserting a compact pre-Phase-0 dispatch branch right after `**Read-only status (before Phase 0):**` preserves zero prompt bloat for normal 7-stage runs.
- **Dynamic 7-host installer and release gate:** `install.py` loops dynamically over `KIT_SKILLS` and `KIT_AGENTS` across all 7 hosts while `scripts/check_release.py` and read-only `.github/workflows/validate.yml` require matching alphabetically sorted expected lists.
- **Prior-art gap:** Existing external audit skills cover multi-lens quality checklists or tech-debt heuristics (such as WSJF/RICE), but omit an upfront grounded `CAP-n` inventory, an adversarial disk-verifying challenger, elevate-first track tags, a persistent `EVO-n` backlog, and human-gated recursive inner loops.
- **Line-ending and sync invariants:** Existing fixture tests enforce exact per-file LF vs CRLF preservation (`SKILLS.md` and `docs/skill-usage.md` CRLF; `skills/persistent-mode/SKILL.md`, `README.md`, `CHANGELOG.md`, `docs/index.html` LF) and exact `scripts/sync_version.py` regex match counts.

## Trade Studies

- [L-RES-1: Agent Packaging and Lens Dispatch Trade Study](2-research/evolve-trade-studies.md#l-res-1-agent-packaging-and-lens-dispatch-trade-study)
- [L-RES-2: Deterministic Elevate-First Scoring Rubric Trade Study](2-research/evolve-trade-studies.md#l-res-2-deterministic-elevate-first-scoring-rubric-trade-study)
- [L-RES-3: Persistent Audit Storage and Read-Only Boundary Trade Study](2-research/evolve-trade-studies.md#l-res-3-persistent-audit-storage-and-read-only-boundary-trade-study)

## Open Unknowns and Constraints

- **AEL contract gate:** `.ael/system.k` explicitly governed the prior 9-skill / 7-agent surface and `.ael/ael.pins` pins 14 installer, release-gate, and test anchors; all `.ael/` updates remain strictly operator-gated.
- **Rationale paper version note:** `docs/paper/v-lifecycle-rationale.pdf` is intentionally unchanged in v0.8.0 and retains its `It describes v0.6.0.` note in `README.md` and `docs/index.html`.
- **Windows path normalization:** Output-export path refusal must apply separator normalization, `.casefold()`, symlink checks, and ancestor/descendant prefix checks so protected paths cannot be bypassed on case-insensitive filesystems.
