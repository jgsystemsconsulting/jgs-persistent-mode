<!-- Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE. -->
<!-- SPDX-License-Identifier: MPL-2.0 -->

# Issue 7 Trade Studies

## L-RES-4: Reclaiming Ten KiB Durable Headroom on Persistent Mode Orchestrator
status: active
source: run issue-7-debrief-loop-efficiency, L-RES-next-1, 2027-01-02
links: L-SCP-2, L-REQ-28, L-NFR-5, L-CMP-6, L-INT-14, L-DEC-6

- **Question:** How should `skills/persistent-mode/SKILL.md` (`76,727` B LF; `77,015` B worst-case CRLF) reclaim at least `10,727` B (`<= 66,000` B LF, worst-case CRLF `<= 76,800` B) while adding all four issue #7 capabilities and preserving 7-host transform invariants?
- **Checked Date:** 2027-01-02
- **Evidence Sources:** `skills/persistent-mode/SKILL.md:1-288`, `install.py:258-266, 307-325`, `scripts/check_release.py:36-56`, `tests/test_lifecycle_fixtures.py:339-703`, `tests/test_evolve_fixtures.py:1261-1336`, `tests/test_craft_references_fixtures.py:841-845`, `tests/test_setup_fixtures.py:18, 540-567`.
- **Evaluation Criteria:** Pack-surface invariance (11 skills, 8 agents, 13 refs, zero `skills/persistent-mode/references/`), test compatibility, Gemini `.toml` / Cursor `.mdc` invariant survival, cumulative cross-skill token budget (`<= 185,000` B LF).
- **Options Compared:**

| Option | Pack-Surface Invariance | Test Compatibility | Transform Invariant Survival | Cumulative Budget | Verdict |
| --- | --- | --- | --- | --- | --- |
| Option A: Genuine redundancy subtraction + stage-owned delegation to existing sibling skills/refs (Recommended) | Exact 11 / 8 / 13 preserved | 100% existing pinned strings preserved | Full (all 4 issue #7 invariants inline in `SKILL.md`) | Net shrink (`170,080` B achieved vs `186,418` B baseline) | Select |
| Option B: Raise `MAX_PERSISTENT_MODE_BYTES` above `76,800` | Preserved | Breaks 3 test suites and `.ael/system.k` | Full, but inflates every host load | Grows (`> 190` KiB) | Reject |
| Option C: Create `skills/persistent-mode/references/*.md` | Violates zero `persistent-mode/references/` invariant | Breaks `check_release.py`, `validate.yml`, `test_craft_references`, `test_setup_fixtures` | Inlined back into `.toml`/`.mdc` via `references_appendix()` (zero transform savings) | Inflates | Reject |

- **Eliminated Alternatives:**
  - Option B: rejected because `elicit.md` Non-Goals and fixed `76,800`-byte constraint forbid raising the cap, and worst-case CRLF already breached `76,800` (`77,015` B).
  - Option C: rejected because `scripts/check_release.py:54-56` and `test_setup_fixtures.py:540` enforce zero `skills/persistent-mode/references/`, and `install.py:456` appends references directly back into Gemini/Cursor transforms.
- **Open Unknowns:** None; Round 1 Wave 1 plus Round 2 `Task R2-1` reclaimed `19,893` B LF (`~19.4 KiB`; `56,834` B LF, `57,099` B worst-case CRLF, `19,701` B / `~19.2 KiB` buffer below `76,800` B) while preserving all pinned test tokens and inline issue #7 invariants.

## L-RES-5: Structuring Single Final Confirmation Pass While Preserving Lifecycle Finish Done Guards
status: active
source: run issue-7-debrief-loop-efficiency, L-RES-next-2, 2027-01-02
links: L-SCP-2, L-REQ-20, L-REQ-21, L-REQ-22, L-INT-11, L-DEC-7

- **Question:** How should `Convergence and Re-entry Gate` (Case A) enforce AC-2 (direct intermediate `improve` transition, single final confirmation pass before `DONE`/`green`, unconfirmed early stops `BLOCKED`/`red` unless `Accept known issues`/`yellow`) without breaking `test_lifecycle_fixtures.py:445` (`len == 3` lines matching `improvement_status` and `Finish DONE`)?
- **Checked Date:** 2027-01-02
- **Evidence Sources:** `skills/persistent-mode/SKILL.md:241-256`, `tests/test_lifecycle_fixtures.py:445-450, 537-541`.
- **Evaluation Criteria:** Terminal assurance (zero unconfirmed `DONE`/`green`), `improve=N` round savings (`improve + 2` clean minimum), cold-start resume safety (`unconfirmed_circles`), zero regression in existing lifecycle tests.
- **Options Compared:**

| Option | Terminal Assurance | Round Efficiency | Cold-Start Safety | Existing Test Compat | Verdict |
| --- | --- | --- | --- | --- | --- |
| Option A: Two-phase Case A (pre-confirmation intermediate `improve_remaining > 0` transition never offering `Finish DONE` when unconfirmed + post-confirmation `improvement_status` gate preserving all 3 confirmed `Finish DONE` lines) (Recommended) | Strict (unconfirmed paths never emit `Finish DONE`/`green`; `unconfirmed_circles` cleared only on equal-fingerprint confirmation) | Exact `improve + 2` minimum | `unconfirmed_circles` persisted in `state.md` | 100% pass on `test_lifecycle_fixtures.py:445` and `L537` | Select |
| Option B: Remove confirmed `improve_remaining > 0` branch and modify `test_lifecycle_fixtures.py:445` | Strict | Exact `improve + 2` minimum | `unconfirmed_circles` persisted | Breaks existing `test_lifecycle_fixtures.py:445` and leaves pre-confirmed resumed `improve_remaining > 0` unhandled | Reject |

- **Eliminated Alternatives:**
  - Option B: rejected because a resumed already-confirmed run with `improve_remaining > 0` still requires a deterministic post-confirmation cap branch, and Option A satisfies both AC-2 and `test_lifecycle_fixtures.py:445` cleanly.
- **Open Unknowns:** None; Phase 0 step 5 (`status == BLOCKED` resume) explicitly withdraws `Finish DONE` whenever `needs_confirmation_pass == true` or `unconfirmed_circles > 0`, even if `blocked_fingerprint` matches current disk.
