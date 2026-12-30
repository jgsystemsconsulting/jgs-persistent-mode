<!-- Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE. -->
<!-- SPDX-License-Identifier: MPL-2.0 -->

# Code Craft and Fail-First Witness Reference (Stage 4)

## Purpose and Load Trigger

- Stage 4 code-worker craft guide for Path (a) per-task workers and Path (b) sequential code tasks.
- Bundled fallback for optional `AGENTS.md` slot `code-craft` (no canonical external companion; resolves an installed allowlisted `AGENTS.md` skill if configured, else falls back to this file).
- Skip on lifecycle-only plans with zero code tasks. Never spawn nested subagents.

## Quality Rules

- **Strict `Files:` allowlist:** edit ONLY paths listed in `Task N`'s `Files:` allowlist. Never edit `execution.md`, `state.md`, `plan.md`, `docs/lifecycle/`, or `_bmad-output/planning-artifacts/` (when `bmad_mode: enabled`). If an unscheduled file needs edits, stop editing and return `abort_reentry: plan_flaw` naming the missing path instead of straying.
- **Minimal-diff discipline:** deliver the smallest working root-cause fix matching existing repo helpers, stdlib, or installed dependencies. Avoid drive-by refactors, speculative wrappers, and concurrent full-repo installs or shared lockfile mutations inside parallel waves.
- **Fail-first witness in isolated `temp` copy:** every runnable check added during the run (including mid-run grounding spot-checks) must prove one genuine FAIL on its named broken state before the fix counts as passing:
  - Copy only the files the check reads into an isolated `temp` directory under the system temporary directory (outside every repo and fingerprint root).
  - Introduce the broken state inside that `temp` copy, run the check with plain file tools or `git grep --no-index`, confirm non-zero FAIL on the broken copy and exit `0` on the unbroken copy, then delete the `temp` copy.
  - Record `witness: FAIL observed <cmd/log>` (or `witness: waived <reason>` stating why no broken state can exist).
- **Checkable finding triage (`triage: F-n`):** write one line per open finding assigned to the task: `triage: F-n accept|reject|defer <proof>`.
  - `accept` cites the exact fixing file path(s).
  - `reject` cites checkable evidence (a re-runnable command + observed output, or exact `file:line`).
  - `defer` states the cost of leaving it open and is allowed ONLY for `MINOR` or `INFO` findings (never `CRITICAL` or `MAJOR`).
- **Different fix for returning findings:** when a finding carries `REGRESSED` or the same `F-n` has appeared twice across rounds, first reproduce the reviewer's exact cited command or `file:line` and log what was observed; then record a `different fix` approach before making any edit.
- **Destructive-command and hygiene ban:** never run `git checkout`, `git restore`, `git reset --hard`, `git clean`, `git switch -f`/`--discard-changes`, or `git stash` on the real worktree or `baseline_dirty`/gitignored files. Copy no secrets, credentials, PII, or machine-local paths.

## Minimal Skeleton

```markdown
### Path (a) Worker Receipt (<= 15 lines)
- task: Task 1
- status: DONE
- files_touched: src/orders/auth.py, tests/test_orders_auth.py
- witness: FAIL observed `pytest <temp_copy>/test_orders_auth.py -k expired` (exit 1 on broken copy; exit 0 on unbroken copy)
- triage: F-2 accept fixed expiry boundary in src/orders/auth.py
- deviations: none
- abort_reentry: none
```

## Anti-Patterns and Reviewer Triggers

- **Silent edits outside `Files:` (`MAJOR`, `impl_bug` / `stray_edit`):** modifying undeclared files, shared state files, or sibling wave paths triggers `stray_edit` and `abort_reentry: plan_flaw`.
- **Unproven `reject` or illegal `defer` (`MAJOR`, `impl_bug`):** writing `triage: F-n reject` without re-runnable command/file:line proof, omitting a triage line, or deferring a `CRITICAL` or `MAJOR` finding.
- **Repeating the exact prior failing edit (`MAJOR`, `impl_bug`):** editing a `REGRESSED` or repeat `F-n` without reproducing reviewer evidence and recording a `different fix` approach first.
- **Unwitnessed new check or worktree-mutating witness (`MAJOR`, `verify_gap` / `impl_bug`):** claiming pass without a `temp`-copy `witness: FAIL observed` (or valid waiver), or using `git stash`/`git checkout` on the real worktree.
