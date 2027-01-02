<!-- Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE. -->
<!-- SPDX-License-Identifier: MPL-2.0 -->

# Issue 7 Architectural Decisions

## L-DEC-6: Reclaim Ten KiB on Persistent Mode Skill via Subtraction and Sibling Delegation
status: active
source: run issue-7-debrief-loop-efficiency, L-RES-next-1 (Resolved Decision 1), 2027-01-02
links: L-RES-4, L-REQ-28, L-NFR-5, L-CMP-6, L-CMP-7, L-INT-14, L-IMP-11

- **Context:** Baseline `skills/persistent-mode/SKILL.md` stood at `76,727` B LF (`73` B below `76,800`) and `77,015` B under worst-case Windows CRLF (`215` B over `76,800`), leaving zero room for issue #7 contracts without breaching size invariants.
- **Decision:** Select `L-RES-4` Option A: reclaim `>= 10,727` B LF (`<= 66,000` B LF; achieved `56,834` B LF / `57,099` B worst-case CRLF, reclaiming `19,893` B / `~19.4 KiB` LF) via genuine redundancy subtraction and delegating stage-owned mechanics to existing sibling skills (`persistent-{execute,verify,review,retro}`) and the 13 existing bundled craft references (`<= 85` lines each), while retaining all four core issue #7 invariants inline and polarity-complete for Gemini `.toml` and Cursor `.mdc` transforms.
- **Options Considered:** Option B (raising `MAX_PERSISTENT_MODE_BYTES` above `76,800`) rejected as a Non-Goal that inflates host context on every run and breaks 3 test suites plus `.ael/system.k`; Option C (creating `skills/persistent-mode/references/*.md`) rejected because it violates the zero `persistent-mode/references/` invariant and `install.py` inlines references straight back into `.toml`/`.mdc` transforms.
- **Consequences:** Yields `19,701` B (`~19.2 KiB`) worst-case CRLF safety buffer below `76,800` B and shrinks cumulative 11-skill LF size from `186,418` B to `170,080` B (`<= 185,000` B), at the cost of guarding 75+ pinned regression test strings during edits.
- **Reversibility:** High; pure Markdown edits revert cleanly via git with zero schema or data migration.

## L-DEC-7: Two-Phase Case A Single Final Confirmation Pass with Unconfirmed Circles
status: active
source: run issue-7-debrief-loop-efficiency, L-RES-next-2 (Resolved Decision 1), 2027-01-02
links: L-RES-5, L-REQ-20, L-REQ-21, L-REQ-22, L-REQ-23, L-CMP-6, L-CMP-7, L-INT-11, L-IMP-11, L-IMP-14

- **Context:** Running a zero-edit confirmation pass after every intermediate `improve` circle wasted rounds (`2 * (1 + improve)` clean minimum) and forced `Iterative polish` to budget `improve=2 max-rounds=8`.
- **Decision:** Select `L-RES-5` Option A: split Convergence Case A into (1) a pre-confirmation phase that transitions directly into the next `Plan -> Retro` improvement circle while `improve_remaining > 0` (`unconfirmed_circles += 1`, never offering `Finish DONE` while unconfirmed), and (2) one single final zero-edit confirmation pass (`Verify -> Review -> Retro`) with equal `F-full` fingerprint before setting `status = DONE` (`green`) and resetting `unconfirmed_circles = 0`, preserving all three post-confirmation `Finish DONE` terminal gate lines (`test_lifecycle_fixtures.py:445`) and lowering clean minimum rounds to `improve + 2` (recommended `5` when `improve == 0`, `improve + 4` when `improve > 0`, `Iterative polish` `improve=2 max-rounds=6`).
- **Options Considered:** Option B (removing the post-confirmation `improve_remaining > 0` branch and altering `test_lifecycle_fixtures.py:445`) rejected because it breaks existing lifecycle regression tests and leaves resumed already-confirmed runs with `improve_remaining > 0` unhandled.
- **Consequences:** Cuts clean multi-circle run cost from `2 * (1 + improve)` to `improve + 2` while preserving strict terminal assurance (`unconfirmed_circles` persisted across cold-start resume, `Finish DONE` withdrawn whenever unconfirmed, early stops stay `BLOCKED`/`red` unless explicitly accepted as `yellow`).
- **Reversibility:** High; self-contained across `persistent-mode/SKILL.md`, `persistent-setup/SKILL.md`, `docs/guide.md`, and `tests/test_setup_fixtures.py`.
