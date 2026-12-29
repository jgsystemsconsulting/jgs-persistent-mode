<!-- Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE. -->
<!-- SPDX-License-Identifier: MPL-2.0 -->

# Evolve Lessons Learned

## L-LES-1: Declare Tool-Accurate Pre-Commit and Filtered Oracles Upfront in Stage 3
status: active
source: run persistent-evolve-v080, F-1/F-2/F-3/F-9, 2026-12-29
links: L-NFR-3, L-NFR-4, L-DEC-5, L-IMP-6, L-TST-19, L-TST-20

When planning verification commands that run pre-commit over uncommitted operator-approved contract edits or apply automated prose linters to technical Markdown, declare the exact executable command and deterministic exclusion rules in Stage 3 `plan.md` and Wave L verification procedures before Stage 5 runs. In Round 1, an unfiltered `prose_check.py` oracle produced 104 mechanical syntax hits (HTML comments, CLI flags, shields.io badge hyphens, and normative rubric identifiers) with zero real prose defects, and an unflagged `ael check --strict` oracle exited 3 pre-commit on `spec/readonly`, causing Stage 5 oracle self-substitution. Narrowing `REQ-12` and aligning `REQ-13` to `--allow-spec-edit` pre-commit (and unflagged `--strict` post-commit) in Round 2 eliminated command substitution and produced deterministic Stage 5 passes.

## L-LES-2: Inspect Raw Path Segments and Windows Junctions Before Normalizing Output Paths
status: active
source: run persistent-evolve-v080, F-4, 2026-12-29
links: L-REQ-14, L-INT-9, L-DEC-4, L-IMP-7, L-IMP-10, L-TST-16

Export guards for user-supplied paths such as `--out` must enforce repository-relative paths only (refusing POSIX `/`, Windows drive letters, UNC prefixes, `..` repository-root escapes, and `.git/`), inspect every raw path segment and ancestor directory for symlinks and Windows directory junctions before path normalization, and write strictly to the normalized path. Validating symlinks only after `normpath` allows paths like `reports/symlink_dir/../escape.md` to collapse away the symlink before checking while still traversing it if the writer uses the raw input string.

## L-LES-3: Pair Fixture Helper Tests with Direct Skill Contract Assertions
status: active
source: run persistent-evolve-v080, F-5/F-6/F-7/F-8, 2026-12-29
links: L-REQ-10, L-REQ-12, L-REQ-13, L-REQ-14, L-REQ-15, L-CMP-5, L-IMP-10, L-TST-14, L-TST-15, L-TST-16, L-TST-17, L-TST-18

When testing Markdown-governed agent skills with Python fixture harnesses, pair every behavioral helper test with direct read assertions on the normative `SKILL.md` and agent mirror clauses plus isolated temporary-copy fail-first witnesses. In Round 1, helper-only tests missed prose-vs-harness drift across `--out` guards, Phase 6 state transitions, and BMAD prerequisite clearing; adding direct `SKILL.md` clause assertions across `REQ-2`, `REQ-6`, `REQ-7`, and `REQ-8` in Round 2 locked both specification prose and test logic together.
