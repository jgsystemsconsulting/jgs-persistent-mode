# Copyright (c) 2026 JG Systems Consulting Ltd.
# Licensed under the Mozilla Public License 2.0. See LICENSE.
# SPDX-License-Identifier: MPL-2.0
"""Deterministic contract fixtures, state-machine evaluators, and 7-host
transform invariant checks for GitHub issue #7 (debrief, loop efficiency,
root-anchored F-full coverage exclusions, lifecycle hardening, and size budgets).

Uses Python 3.9+ stdlib only (beyond pytest). Honors optional PM_ISSUE7_ROOT
for isolated temp-copy fail-first witnesses.
"""
from __future__ import annotations

from dataclasses import dataclass
import importlib.util
import os
import pathlib
import posixpath
import re
import stat
import sys
import pytest

try:
    import tomllib  # Python 3.11+ stdlib
except ModuleNotFoundError:  # pragma: no cover - Python 3.9/3.10 fallback
    tomllib = None  # type: ignore[assignment]

DEFAULT_ROOT = pathlib.Path(__file__).resolve().parent.parent

MAX_ORCHESTRATOR_LF_BYTES = 66_000
MAX_ORCHESTRATOR_CRLF_BYTES = 76_800
MAX_CUMULATIVE_SKILLS_LF_BYTES = 185_000
MAX_REF_LINES = 85
RETRO_MAX_LINES_PER_ROUND = 25

EXPECTED_SKILLS: list[str] = [
    "persistent-elicit",
    "persistent-evolve",
    "persistent-execute",
    "persistent-feedback",
    "persistent-mode",
    "persistent-plan",
    "persistent-research",
    "persistent-retro",
    "persistent-review",
    "persistent-setup",
    "persistent-verify",
]

EXPECTED_AGENTS: list[str] = [
    "pm-elicit",
    "pm-evolve",
    "pm-execute",
    "pm-plan",
    "pm-research",
    "pm-retro",
    "pm-review",
    "pm-verify",
]

EXPECTED_REFERENCES: list[str] = [
    "skills/persistent-elicit/references/prd-and-scope.md",
    "skills/persistent-elicit/references/use-cases.md",
    "skills/persistent-evolve/references/archetype-and-scoring.md",
    "skills/persistent-execute/references/code-and-witness.md",
    "skills/persistent-execute/references/lifecycle-authoring.md",
    "skills/persistent-plan/references/architecture-and-adr.md",
    "skills/persistent-plan/references/ears-requirements.md",
    "skills/persistent-plan/references/ux-spec.md",
    "skills/persistent-plan/references/vcrm-and-oracles.md",
    "skills/persistent-research/references/trade-study.md",
    "skills/persistent-retro/references/rca-and-known-issues.md",
    "skills/persistent-review/references/artifact-craft-qa.md",
    "skills/persistent-verify/references/test-procedures-and-vcrm.md",
]

REQUIRED_REF_HEADINGS: tuple[str, ...] = (
    "## Purpose and Load Trigger",
    "## Quality Rules",
    "## Minimal Skeleton",
    "## Anti-Patterns and Reviewer Triggers",
)

CORE_ISSUE7_INVARIANTS: tuple[str, ...] = (
    "Operator Journey Debrief",
    "Before -> After -> Why",
    "Try these 3 things",
    "[STAGE 7 BYPASSED - PROVISIONAL]",
    "unconfirmed_circles",
    "single final zero-edit confirmation pass",
    "withdraw `Finish DONE` even if `blocked_fingerprint` matches current disk",
    "every other option of the re-presented gate keeps its own transition",
    "ls-files -o -i --exclude-standard -z",
    "<root>/coverage/",
    "<root>/htmlcov/",
    "docs/lifecycle/5-verify/coverage/",
    "packages/*/coverage/",
    "services/*/htmlcov/",
    "mid-run agent self-exemption is strictly forbidden",
    "Mandatory 3-step pre-wave sequence",
    "flushes `execution.md` and `state.md` to disk first",
    "captures the pre-wave workspace snapshot",
    "dispatches wave workers third",
    "flat depth-1 supersession",
    "<old-ID> -> <new-ID>",
    "docs/lifecycle/6-review/",
    "docs/lifecycle/7-retro/",
)

TRACKED_EXCLUDED_ROOT_DIRS = frozenset({".persistent-mode"})
UNTRACKED_EXCLUDED_ROOT_DIRS = frozenset(
    {
        ".persistent-mode",
        ".git",
        ".playwright-mcp",
        "__pycache__",
        ".pytest_cache",
        ".ruff_cache",
        ".mypy_cache",
        ".tox",
        ".nox",
    }
)
UNTRACKED_EXCLUDED_SUBTREES: tuple[tuple[str, ...], ...] = (
    (".claude", "cache"),
    (".claude", "sessions"),
    (".claude", "logs"),
    (".claude", "tmp"),
    (".claude", "projects"),
    (".zcode", "cache"),
    (".zcode", "sessions"),
    (".zcode", "logs"),
    (".zcode", "tmp"),
    (".zcode", "cli", "log"),
)
DEPTH1_COVERAGE_REAL_DIRS = frozenset({"coverage", "htmlcov"})
NEVER_OPTOUT_DIRS = frozenset({"dist", "build", ".claude", ".zcode", ".venv", "node_modules"})

UNTOUCHED_CLOSEOUT_PREFIXES = (
    "docs/lifecycle/6-review/",
    "docs/lifecycle/7-retro/",
)

MUTATING_PROBE_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("rm/del deletion", re.compile(r"(?:^|[;&|]\s*)(?:rm|del|rmdir)\b", re.I)),
    (
        "mutating git subcommand",
        re.compile(r"\bgit\s+(?:reset|checkout|restore|clean|push|commit|stash|merge|rebase)\b", re.I),
    ),
    ("package install/mutation", re.compile(r"\b(?:pip|pip3|npm|pnpm|yarn|uv)\s+(?:install|uninstall|add|remove)\b", re.I)),
    ("in-place file edit", re.compile(r"\b(?:sed|perl)\s+[^\n]*-i\b", re.I)),
    ("shell output redirection", re.compile(r"(?<!-)(?:>>|(?<![12&])>)\s*\S")),
    ("forced or uninstalling installer", re.compile(r"\binstall\.py\b[^\n]*(?:--force|--uninstall)\b", re.I)),
    ("file write utility", re.compile(r"(?:^|[;&|]\s*)(?:tee|mv|cp|chmod|truncate)\b", re.I)),
)


def issue7_root() -> pathlib.Path:
    override = os.environ.get("PM_ISSUE7_ROOT")
    return pathlib.Path(override) if override else DEFAULT_ROOT


def read_repo_bytes(rel: str) -> bytes:
    return (issue7_root() / rel).read_bytes()


def read_repo_text(rel: str) -> str:
    return read_repo_bytes(rel).decode("utf-8")


def _is_link_or_reparse(path: pathlib.Path) -> bool:
    try:
        if path.is_symlink():
            return True
    except FileNotFoundError:
        return False
    except OSError:
        return True
    try:
        if hasattr(path, "is_junction") and path.is_junction():
            return True
    except FileNotFoundError:
        return False
    except OSError:
        return True
    if os.name == "nt":
        try:
            st = os.lstat(path)
            reparse_tag = getattr(st, "st_reparse_tag", 0)
            mount_point = getattr(stat, "IO_REPARSE_TAG_MOUNT_POINT", 0xA0000003)
            return bool(reparse_tag and reparse_tag == mount_point)
        except FileNotFoundError:
            return False
        except OSError:
            return True
    return False


# ---------------------------------------------------------------------------
# Reference evaluators (stdlib-only)
# ---------------------------------------------------------------------------

def evaluate_pack_size_budgets(
    mode_raw: bytes,
    all_skill_raws: dict[str, bytes],
    ref_raws: dict[str, bytes],
    *,
    mode_refs_exists: bool,
) -> list[str]:
    errs: list[str] = []
    if mode_raw.startswith(b"\xef\xbb\xbf"):
        errs.append("persistent-mode/SKILL.md has UTF-8 BOM")
    if b"\r" in mode_raw:
        errs.append("persistent-mode/SKILL.md must be pure LF")
    mode_text = mode_raw.decode("utf-8")
    if "\u2014" in mode_text:
        errs.append("persistent-mode/SKILL.md contains literal U+2014 em dash")
    lf_bytes = len(mode_raw)
    crlf_worst_case = lf_bytes + mode_raw.count(b"\n")
    if lf_bytes > MAX_ORCHESTRATOR_LF_BYTES:
        errs.append(f"persistent-mode/SKILL.md LF size {lf_bytes} > {MAX_ORCHESTRATOR_LF_BYTES}")
    if crlf_worst_case > MAX_ORCHESTRATOR_CRLF_BYTES:
        errs.append(f"persistent-mode/SKILL.md worst-case CRLF {crlf_worst_case} > {MAX_ORCHESTRATOR_CRLF_BYTES}")
    if mode_refs_exists:
        errs.append("skills/persistent-mode/references/ must not exist")

    if sorted(all_skill_raws.keys()) != EXPECTED_SKILLS:
        errs.append(f"unexpected skill set: {sorted(all_skill_raws.keys())}")
    cumulative_lf = 0
    for name, raw in all_skill_raws.items():
        if raw.startswith(b"\xef\xbb\xbf"):
            errs.append(f"skills/{name}/SKILL.md has UTF-8 BOM")
        text = raw.decode("utf-8")
        if "\u2014" in text:
            errs.append(f"skills/{name}/SKILL.md contains literal U+2014 em dash")
        cumulative_lf += len(raw.replace(b"\r\n", b"\n"))
    if cumulative_lf > MAX_CUMULATIVE_SKILLS_LF_BYTES:
        errs.append(f"cumulative 11-skill LF size {cumulative_lf} > {MAX_CUMULATIVE_SKILLS_LF_BYTES}")

    if sorted(ref_raws.keys()) != EXPECTED_REFERENCES:
        errs.append(f"unexpected reference set: {sorted(ref_raws.keys())}")
    for rel, raw in ref_raws.items():
        if raw.startswith(b"\xef\xbb\xbf"):
            errs.append(f"{rel} has UTF-8 BOM")
        if b"\r" in raw:
            errs.append(f"{rel} must be pure LF")
        text = raw.decode("utf-8")
        if "\u2014" in text:
            errs.append(f"{rel} contains literal U+2014 em dash")
        line_count = len(text.splitlines())
        if line_count > MAX_REF_LINES:
            errs.append(f"{rel} has {line_count} lines > {MAX_REF_LINES}")
        for heading in REQUIRED_REF_HEADINGS:
            if re.search(rf"^{re.escape(heading)}\s*$", text, re.M) is None:
                errs.append(f"{rel} missing required heading: {heading}")
    return errs


def is_excluded_from_ffull(
    repo_root: pathlib.Path,
    relpath: str,
    *,
    tracked: bool,
    pre_run_human_opt_outs: tuple[str, ...] = (),
    mid_run_agent_opt_outs: tuple[str, ...] = (),
    link_checker=_is_link_or_reparse,
) -> tuple[bool, str]:
    if mid_run_agent_opt_outs:
        raise ValueError("mid-run agent self-exemption is strictly forbidden")

    norm = posixpath.normpath(relpath.replace("\\", "/")).lstrip("/")
    if norm in ("", ".", "..") or norm.startswith("../"):
        raise ValueError(f"invalid relative path: {relpath!r}")
    parts = tuple(p for p in norm.split("/") if p)

    if tracked:
        if parts[0] in TRACKED_EXCLUDED_ROOT_DIRS:
            return True, "tracked_persistent_mode"
        return False, "tracked_hashed"

    for opt in pre_run_human_opt_outs:
        raw_opt = opt.replace("\\", "/").strip()
        if not raw_opt:
            raise ValueError(f"forbidden opt-out target: {opt!r}")
        opt_norm = posixpath.normpath(raw_opt).lstrip("/")
        if opt_norm in ("", ".", "..") or opt_norm.startswith("../"):
            raise ValueError(f"forbidden opt-out target: {opt!r}")
        opt_parts = tuple(p for p in opt_norm.split("/") if p)
        if (
            not opt_parts
            or opt_parts[0].lower() in NEVER_OPTOUT_DIRS
            or any(p == ".." for p in opt_parts)
        ):
            raise ValueError(f"forbidden opt-out target: {opt!r}")
        if norm == opt_norm or norm.startswith(opt_norm + "/"):
            return True, "pre_run_human_opt_out"

    if parts[-1].endswith(".log"):
        return True, "untracked_log"
    if parts[0] in UNTRACKED_EXCLUDED_ROOT_DIRS:
        return True, "untracked_cache_dir"
    for prefix in UNTRACKED_EXCLUDED_SUBTREES:
        if parts[: len(prefix)] == prefix:
            return True, "untracked_cache_subtree"

    if parts[0] in DEPTH1_COVERAGE_REAL_DIRS and len(parts) >= 2:
        try:
            exact_entries = set(os.listdir(repo_root))
        except OSError:
            exact_entries = set()
        top_dir = repo_root / parts[0]
        if parts[0] in exact_entries and not link_checker(top_dir) and top_dir.is_dir():
            return True, "depth1_real_coverage_dir"
        return False, "coverage_not_exact_real_dir"

    return False, "untracked_hashed"


@dataclass
class LoopState:
    round: int = 1
    max_rounds: int = 6
    improve_remaining: int = 2
    unconfirmed_circles: int = 0
    needs_confirmation_pass: bool = True
    confirmation_fingerprint: str = "none"
    blocked_fingerprint: str = "none"
    status: str = "IN_PROGRESS"
    next_stage: str = "Plan"
    accepted_known_issues: bool = False


def evaluate_case_a(
    state: LoopState,
    *,
    improvement_status: str,
    current_fp: str,
    review_independent: bool = True,
) -> dict[str, object]:
    if not review_independent:
        state.status = "BLOCKED"
        state.blocked_fingerprint = current_fp
        return {
            "action": "blocked_non_independent",
            "options": ("Retry independent review (+1 round)", "Accept self-reviewed result as DONE", "Abort loop"),
            "light": "red",
        }

    if state.needs_confirmation_pass:
        if improvement_status not in ("active", "saturated"):
            state.status = "BLOCKED"
            state.blocked_fingerprint = current_fp
            return {
                "action": "blocked_malformed_retro",
                "options": ("Retry Retro (+1 round)", "Accept known issues", "Abort loop"),
                "light": "red",
            }
        if improvement_status == "active" and state.improve_remaining > 0:
            if state.round >= state.max_rounds:
                state.status = "BLOCKED"
                state.blocked_fingerprint = current_fp
                return {
                    "action": "blocked_cap_unconfirmed",
                    "options": ("Continue +3 rounds", "Accept known issues", "Abort loop"),
                    "light": "red",
                }
            state.improve_remaining -= 1
            state.unconfirmed_circles += 1
            state.needs_confirmation_pass = True
            state.next_stage = "Plan"
            state.round += 1
            return {"action": "direct_improve_circle", "options": (), "light": "in_progress"}

        # improve_remaining == 0 or improvement_status == saturated -> single final confirmation pass
        if state.round >= state.max_rounds:
            state.status = "BLOCKED"
            state.blocked_fingerprint = current_fp
            return {
                "action": "blocked_cap_before_confirmation",
                "options": ("Continue +3 rounds", "Accept known issues", "Abort loop"),
                "light": "red",
            }
        state.confirmation_fingerprint = current_fp
        state.needs_confirmation_pass = False
        state.next_stage = "Verify"
        state.round += 1
        return {"action": "enter_final_confirmation", "options": (), "light": "in_progress"}

    # Post-confirmation pass
    if state.confirmation_fingerprint == "none" or current_fp != state.confirmation_fingerprint:
        state.needs_confirmation_pass = True
        if state.round >= state.max_rounds:
            state.status = "BLOCKED"
            state.blocked_fingerprint = current_fp
            return {
                "action": "blocked_confirmation_drift",
                "options": ("Continue +3 rounds", "Abort loop"),
                "light": "red",
            }
        state.next_stage = "Execute"
        state.round += 1
        return {"action": "reenter_after_drift", "options": (), "light": "in_progress"}

    # Confirmed: fingerprint equal and review independent
    state.unconfirmed_circles = 0
    if improvement_status == "saturated":
        state.status = "DONE"
        return {"action": "done_green", "options": (), "light": "green"}
    if improvement_status == "active" and state.improve_remaining == 0:
        return {
            "action": "confirmed_terminal_prompt",
            "options": ("Finish DONE", "Run next Plan -> Retro improvement circle"),
            "light": "green",
        }
    if improvement_status == "active" and state.improve_remaining > 0:
        if state.round >= state.max_rounds:
            state.status = "BLOCKED"
            state.blocked_fingerprint = current_fp
            return {
                "action": "blocked_cap_confirmed",
                "options": ("Continue +3 rounds", "Finish DONE", "Abort loop"),
                "light": "red",
            }
        state.improve_remaining -= 1
        state.needs_confirmation_pass = True
        state.next_stage = "Plan"
        state.round += 1
        return {"action": "confirmed_next_improve_circle", "options": (), "light": "in_progress"}

    state.status = "BLOCKED"
    state.blocked_fingerprint = current_fp
    return {
        "action": "blocked_confirmed_malformed_retro",
        "options": ("Retry Retro (+1 round)", "Finish DONE", "Abort loop"),
        "light": "red",
    }


def resume_blocked_gate(
    state: LoopState,
    *,
    current_fp: str,
    unrecorded_edits: bool = False,
) -> dict[str, object]:
    # unconfirmed_circles persists unchanged across cold-start resume
    if unrecorded_edits or state.blocked_fingerprint == "none" or current_fp != state.blocked_fingerprint:
        state.status = "IN_PROGRESS"
        state.needs_confirmation_pass = True
        state.next_stage = "Execute" if unrecorded_edits else "Verify"
        return {"action": "reenter_on_drift", "options": (), "light": "in_progress"}

    if state.needs_confirmation_pass or state.unconfirmed_circles > 0:
        return {
            "action": "blocked_resume_unconfirmed",
            "options": ("Continue +3 rounds", "Accept known issues", "Abort loop"),
            "light": "red",
        }
    return {
        "action": "blocked_resume_confirmed",
        "options": ("Continue +3 rounds", "Finish DONE", "Abort loop"),
        "light": "red",
    }


def apply_gate_choice(state: LoopState, choice: str, allowed_options: tuple[str, ...]) -> str:
    if choice not in allowed_options:
        raise ValueError(f"choice {choice!r} is not allowed; permitted: {allowed_options}")
    if choice == "Accept known issues":
        state.accepted_known_issues = True
        state.status = "DONE"
        return "yellow"
    if choice == "Finish DONE":
        if state.needs_confirmation_pass or state.unconfirmed_circles > 0:
            raise ValueError("cannot Finish DONE while unconfirmed")
        state.status = "DONE"
        return "green"
    if choice == "Continue +3 rounds":
        state.status = "IN_PROGRESS"
        state.max_rounds += 3
        return "in_progress"
    return "red"


def simulate_path_a_pre_wave(
    steps: tuple[str, ...],
    *,
    allowlist: set[str],
    worker_edits: dict[str, str],
) -> list[str]:
    """Simulate disk state across pre-wave steps and return any stray_edit paths."""
    disk: dict[str, str] = {
        ".persistent-mode/demo/execution.md": "round1-before-wave",
        ".persistent-mode/demo/state.md": "wave=0",
    }
    snapshot: dict[str, str] | None = None
    for step in steps:
        if step == "flush_run_artifacts":
            disk[".persistent-mode/demo/execution.md"] = "round1-flushed-pre-wave"
            disk[".persistent-mode/demo/state.md"] = "wave=1-dispatched"
        elif step == "capture_snapshot":
            snapshot = dict(disk)
        elif step == "dispatch_workers":
            if snapshot is None:
                raise ValueError("capture_snapshot must occur before dispatch_workers")
            disk.update(worker_edits)
        else:
            raise ValueError(f"unknown step: {step}")
    assert snapshot is not None
    stray: list[str] = []
    for path in sorted(set(disk) | set(snapshot)):
        if disk.get(path) != snapshot.get(path) and path not in allowlist:
            stray.append(f"stray_edit: {path} (wave 1)")
    return stray


def audit_wave_l_supersessions(
    *,
    superseded_entries: list[dict[str, object]],
    execution_md_records: list[str],
    cited_links: list[tuple[str, str]],
) -> list[dict[str, str]]:
    """Audit Wave L flat depth-1 supersessions and Stage 6 link tolerance."""
    findings: list[dict[str, str]] = []
    recorded_map: dict[str, str] = {}
    targets: set[str] = set()

    for raw_rec in execution_md_records:
        parts = [p.strip() for p in raw_rec.split("->")]
        if len(parts) != 2 or not parts[0] or not parts[1]:
            findings.append({"code": "nested_supersession", "severity": "MAJOR", "root_cause": "impl_bug", "detail": raw_rec})
            continue
        old_id, new_id = parts
        recorded_map[old_id] = new_id
        targets.add(new_id)

    for old_id, new_id in recorded_map.items():
        if old_id in targets or new_id in recorded_map:
            findings.append(
                {
                    "code": "nested_supersession",
                    "severity": "MAJOR",
                    "root_cause": "impl_bug",
                    "detail": f"chained supersession involving {old_id} -> {new_id}",
                }
            )

    superseded_ids: set[str] = set()
    for entry in superseded_entries:
        old_id = str(entry["old_id"])
        new_id = str(entry["new_id"])
        superseded_ids.add(old_id)
        if recorded_map.get(old_id) != new_id:
            findings.append(
                {
                    "code": "unrecorded_supersession",
                    "severity": "MAJOR",
                    "root_cause": "impl_bug",
                    "detail": f"{old_id} -> {new_id} missing from execution.md",
                }
            )
        if bool(entry.get("narrows_elicit", False)) and not bool(entry.get("human_authorized", False)):
            findings.append(
                {
                    "code": "unauthorized_elicit_narrowing",
                    "severity": "MAJOR",
                    "root_cause": "elicit_gap",
                    "detail": f"{old_id} -> {new_id} narrows elicit.md without human authorization",
                }
            )

    for file_path, ref_id in cited_links:
        norm_path = posixpath.normpath(file_path.replace("\\", "/")).lstrip("/")
        if ref_id not in superseded_ids:
            continue
        is_untouched_closeout = (
            norm_path != ".."
            and not norm_path.startswith("../")
            and norm_path.startswith(UNTOUCHED_CLOSEOUT_PREFIXES)
        )
        if is_untouched_closeout and ref_id in recorded_map:
            continue
        findings.append(
            {
                "code": "stale_superseded_link",
                "severity": "MAJOR",
                "root_cause": "impl_bug",
                "detail": f"{norm_path} cites superseded {ref_id}",
            }
        )
    return findings


def validate_try3_probes(probes: list[str]) -> list[str]:
    errs: list[str] = []
    if len(probes) != 3:
        errs.append(f"Try these 3 things must contain exactly 3 probes, got {len(probes)}")
    for idx, probe in enumerate(probes, 1):
        cmd = probe.strip()
        if not cmd:
            errs.append(f"probe {idx} is empty")
            continue
        for label, rx in MUTATING_PROBE_PATTERNS:
            if rx.search(cmd):
                errs.append(f"probe {idx} contains mutating command ({label}): {cmd}")
    return errs


def validate_journey_debrief(
    debrief: dict[str, object],
    *,
    stage7_executed: bool,
    retro_entry_lines: list[str] | None = None,
    streamlined: bool = False,
) -> list[str]:
    errs: list[str] = []
    banner = str(debrief.get("banner", ""))
    if not stage7_executed:
        if "[STAGE 7 BYPASSED - PROVISIONAL]" not in banner:
            errs.append("Stage-7-bypassed stop missing [STAGE 7 BYPASSED - PROVISIONAL] banner")
        if not debrief.get("synthesized_from"):
            errs.append("Stage-7-bypassed provisional debrief must cite Stage 1-6 artifact + diff")
    else:
        if "[STAGE 7 BYPASSED - PROVISIONAL]" in banner:
            errs.append("completed Stage 7 debrief must not carry provisional bypass banner")
        if retro_entry_lines is not None and len(retro_entry_lines) > RETRO_MAX_LINES_PER_ROUND:
            errs.append(f"retro.md round entry has {len(retro_entry_lines)} lines > {RETRO_MAX_LINES_PER_ROUND}")

    groups = debrief.get("before_after_why")
    if not isinstance(groups, list) or not groups:
        errs.append("missing Before -> After -> Why section")
    else:
        if streamlined and len(groups) != 1:
            errs.append("streamlined improve=0/doc-only debrief should use a single compact entry")
        for g in groups:
            if not isinstance(g, dict) or not all(str(g.get(k, "")).strip() for k in ("circle", "before", "after", "why")):
                errs.append(f"incomplete Before -> After -> Why entry: {g!r}")

    decisions = debrief.get("decisions_tradeoffs_deferred")
    if not isinstance(decisions, list) or not any(str(d).strip() for d in decisions):
        errs.append("missing autonomous judgment calls, tradeoffs, and deferred items")

    probes = debrief.get("try3_probes")
    if not isinstance(probes, list):
        errs.append("missing Try these 3 things probes")
    else:
        errs.extend(validate_try3_probes([str(p) for p in probes]))
    return errs


def verify_transform_invariants(rendered_text: str, *, host: str) -> list[str]:
    errs: list[str] = []
    if "## Appendix: references/" in rendered_text:
        errs.append(f"{host}: persistent-mode must not inline a ## Appendix: references/ section")
    for token in CORE_ISSUE7_INVARIANTS:
        if token not in rendered_text:
            errs.append(f"{host}: missing invariant token {token!r}")
    return errs


# ---------------------------------------------------------------------------
# 6 Comprehensive Issue #7 Contract and Hardening Tests
# ---------------------------------------------------------------------------

def test_orchestrator_size_crlf_envelope_and_cross_skill_budget() -> None:
    root = issue7_root()
    mode_raw = read_repo_bytes("skills/persistent-mode/SKILL.md")
    all_skill_raws = {
        p.parent.name: p.read_bytes()
        for p in sorted((root / "skills").glob("*/SKILL.md"))
    }
    ref_raws = {
        p.relative_to(root).as_posix(): p.read_bytes()
        for p in sorted((root / "skills").glob("*/references/*.md"))
    }
    mode_refs_exists = (root / "skills" / "persistent-mode" / "references").exists()

    # Positive: current repository meets every size, CRLF, EOL, BOM, and reference cap
    errs = evaluate_pack_size_budgets(
        mode_raw,
        all_skill_raws,
        ref_raws,
        mode_refs_exists=mode_refs_exists,
    )
    assert errs == [], f"budget/hygiene failures: {errs}"
    assert len(mode_raw) <= MAX_ORCHESTRATOR_LF_BYTES
    assert len(mode_raw) + mode_raw.count(b"\n") <= MAX_ORCHESTRATOR_CRLF_BYTES

    # Seeded-violation negative controls
    over_lf = mode_raw + (b"x" * (MAX_ORCHESTRATOR_LF_BYTES - len(mode_raw) + 1))
    errs_lf = evaluate_pack_size_budgets(over_lf, all_skill_raws, ref_raws, mode_refs_exists=False)
    assert any("LF size" in e for e in errs_lf)

    # LF <= 66,000 B, yet newline count pushes worst-case CRLF > 76,800 B
    over_crlf = b"a\n" * 32_500  # 65,000 B LF + 32,500 \n = 97,500 B worst-case CRLF
    assert len(over_crlf) <= MAX_ORCHESTRATOR_LF_BYTES
    errs_crlf = evaluate_pack_size_budgets(over_crlf, all_skill_raws, ref_raws, mode_refs_exists=False)
    assert any("worst-case CRLF" in e for e in errs_crlf)

    errs_bom = evaluate_pack_size_budgets(b"\xef\xbb\xbf" + mode_raw, all_skill_raws, ref_raws, mode_refs_exists=False)
    assert any("BOM" in e for e in errs_bom)

    errs_cr = evaluate_pack_size_budgets(mode_raw.replace(b"\n", b"\r\n"), all_skill_raws, ref_raws, mode_refs_exists=False)
    assert any("pure LF" in e for e in errs_cr)

    errs_dash = evaluate_pack_size_budgets(mode_raw + "\u2014".encode("utf-8"), all_skill_raws, ref_raws, mode_refs_exists=False)
    assert any("U+2014" in e for e in errs_dash)

    errs_refs_dir = evaluate_pack_size_budgets(mode_raw, all_skill_raws, ref_raws, mode_refs_exists=True)
    assert any("references/" in e for e in errs_refs_dir)

    inflated_skills = dict(all_skill_raws)
    current_sum = sum(len(raw.replace(b"\r\n", b"\n")) for raw in inflated_skills.values())
    inflated_skills["persistent-plan"] = inflated_skills["persistent-plan"] + (
        b"z" * (MAX_CUMULATIVE_SKILLS_LF_BYTES - current_sum + 1)
    )
    errs_cum = evaluate_pack_size_budgets(mode_raw, inflated_skills, ref_raws, mode_refs_exists=False)
    assert any("cumulative 11-skill LF size" in e for e in errs_cum)

    bad_refs = dict(ref_raws)
    sample_ref = EXPECTED_REFERENCES[0]
    bad_refs[sample_ref] = bad_refs[sample_ref] + (b"\nextra line" * 40)
    errs_ref_cap = evaluate_pack_size_budgets(mode_raw, all_skill_raws, bad_refs, mode_refs_exists=False)
    assert any(f"> {MAX_REF_LINES}" in e for e in errs_ref_cap)

    crlf_refs = dict(ref_raws)
    crlf_refs[sample_ref] = crlf_refs[sample_ref].replace(b"\n", b"\r\n")
    errs_ref_crlf = evaluate_pack_size_budgets(mode_raw, all_skill_raws, crlf_refs, mode_refs_exists=False)
    assert any("pure LF" in e for e in errs_ref_crlf)

    missing_hdr_refs = dict(ref_raws)
    missing_hdr_refs[sample_ref] = missing_hdr_refs[sample_ref].replace(b"## Minimal Skeleton", b"## Skeleton")
    errs_ref_hdr = evaluate_pack_size_budgets(mode_raw, all_skill_raws, missing_hdr_refs, mode_refs_exists=False)
    assert any("missing required heading" in e for e in errs_ref_hdr)


def test_ffull_root_anchored_coverage_and_htmlcov_exclusions(tmp_path: pathlib.Path) -> None:
    repo = tmp_path / "repo"
    for rel in (
        "coverage/index.html",
        "htmlcov/index.html",
        "docs/lifecycle/5-verify/coverage/issue7-coverage.md",
        "packages/api/coverage/lcov.info",
        "services/web/htmlcov/index.html",
    ):
        p = repo / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text("data\n", encoding="utf-8")

    # Positive: depth-1 real lowercase <root>/coverage/ and <root>/htmlcov/ excluded when untracked
    assert is_excluded_from_ffull(repo, "coverage/index.html", tracked=False)[0] is True
    assert is_excluded_from_ffull(repo, "htmlcov/index.html", tracked=False)[0] is True

    # Negative controls: nested paths stay hashed
    for nested in (
        "docs/lifecycle/5-verify/coverage/issue7-coverage.md",
        "packages/api/coverage/lcov.info",
        "services/web/htmlcov/index.html",
    ):
        excluded, _ = is_excluded_from_ffull(repo, nested, tracked=False)
        assert excluded is False, f"nested path must remain hashed: {nested}"

    # Negative controls: uppercase top-level directories stay hashed (even on case-insensitive Windows)
    case_repo = tmp_path / "case_repo"
    for rel in ("Coverage/index.html", "HTMLCOV/index.html"):
        p = case_repo / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text("data\n", encoding="utf-8")
    assert is_excluded_from_ffull(case_repo, "Coverage/index.html", tracked=False)[0] is False
    assert is_excluded_from_ffull(case_repo, "HTMLCOV/index.html", tracked=False)[0] is False
    assert is_excluded_from_ffull(case_repo, "coverage/index.html", tracked=False)[0] is False

    # Negative controls: symlink or junction at <root>/coverage or <root>/htmlcov is NEVER excluded
    assert (
        is_excluded_from_ffull(
            repo,
            "coverage/index.html",
            tracked=False,
            link_checker=lambda p: p == repo / "coverage",
        )[0]
        is False
    )
    assert (
        is_excluded_from_ffull(
            repo,
            "htmlcov/index.html",
            tracked=False,
            link_checker=lambda p: p == repo / "htmlcov",
        )[0]
        is False
    )

    # Optional real OS symlink check where host permissions allow creating symlinks
    real_target = tmp_path / "outside_cov"
    real_target.mkdir()
    (real_target / "secret.html").write_text("x\n", encoding="utf-8")
    sym_repo = tmp_path / "sym_repo"
    sym_repo.mkdir()
    try:
        os.symlink(real_target, sym_repo / "coverage", target_is_directory=True)
    except OSError:
        pass
    else:
        assert is_excluded_from_ffull(sym_repo, "coverage/secret.html", tracked=False)[0] is False

    # Negative controls: tracked files exclude ONLY .persistent-mode/ (tracked coverage/* stays hashed)
    assert is_excluded_from_ffull(repo, ".persistent-mode/run/state.md", tracked=True)[0] is True
    assert is_excluded_from_ffull(repo, "coverage/index.html", tracked=True)[0] is False
    assert is_excluded_from_ffull(repo, "htmlcov/index.html", tracked=True)[0] is False

    # Pre-run human opt-out allowed (nested coverage + specific .vscode/.idea IDE files)
    # vs mid-run agent self-exemption and invalid/forbidden opt-out targets strictly rejected (F-1, F-6)
    assert (
        is_excluded_from_ffull(
            repo,
            "packages/api/coverage/lcov.info",
            tracked=False,
            pre_run_human_opt_outs=("packages/api/coverage/",),
        )[0]
        is True
    )
    assert (
        is_excluded_from_ffull(
            repo,
            ".vscode/settings.json",
            tracked=False,
            pre_run_human_opt_outs=(".vscode/settings.json",),
        )[0]
        is True
    )
    assert (
        is_excluded_from_ffull(
            repo,
            ".vscode/launch.json",
            tracked=False,
            pre_run_human_opt_outs=(".vscode/settings.json",),
        )[0]
        is False
    )
    assert (
        is_excluded_from_ffull(
            repo,
            ".idea/workspace.xml",
            tracked=False,
            pre_run_human_opt_outs=(".idea/workspace.xml",),
        )[0]
        is True
    )
    with pytest.raises(ValueError, match="mid-run agent self-exemption"):
        is_excluded_from_ffull(
            repo,
            "packages/api/coverage/lcov.info",
            tracked=False,
            mid_run_agent_opt_outs=("packages/api/coverage/",),
        )
    for bad_rel, bad_opt in (
        ("packages/api/coverage/lcov.info", ""),
        ("packages/api/coverage/lcov.info", "."),
        ("packages/api/coverage/lcov.info", "./"),
        ("packages/api/coverage/lcov.info", ".."),
        ("packages/api/coverage/lcov.info", "../foo"),
        ("packages/api/coverage/lcov.info", "packages/../../foo"),
        (".claude/settings.json", ".claude/settings.json"),
        (".zcode/hooks/pre.py", ".zcode/hooks/pre.py"),
        (".venv/pyvenv.cfg", ".venv/"),
        ("node_modules/pkg/index.js", "node_modules/"),
        ("dist/bundle.js", "dist/"),
        ("dist/app.js", "dist/app.js"),
        ("build/output.bin", "build/"),
    ):
        with pytest.raises(ValueError, match="forbidden opt-out"):
            is_excluded_from_ffull(
                repo,
                bad_rel,
                tracked=False,
                pre_run_human_opt_outs=(bad_opt,),
            )

    # Contract assertions on skills/persistent-mode/SKILL.md (including F-1 locks)
    mode_text = read_repo_text("skills/persistent-mode/SKILL.md")
    for tok in (
        "excluding ONLY `.persistent-mode/`",
        "ls-files -o -i --exclude-standard -z",
        "strictly depth-1 real directories",
        "<root>/coverage/",
        "<root>/htmlcov/",
        "exact lowercase directory name",
        "non-dereferencing",
        "symlinks or Windows junctions",
        "docs/lifecycle/5-verify/coverage/",
        "packages/*/coverage/",
        "services/*/htmlcov/",
        "<root>/Coverage/",
        "<root>/HTMLCOV/",
        "explicitly opted out pre-run by a human",
        "mid-run agent self-exemption is strictly forbidden",
        "pre-run human `fingerprint_opt_out: <relpath>` may exempt only specific mutable IDE files under `.vscode/` or `.idea/` or pre-run human-authorized nested coverage paths",
        "never `dist/`, `build/`, `.claude/`, `.zcode/`, `.venv/`, `node_modules/`, or mid-run agent self-exemption",
    ):
        assert tok in mode_text, f"SKILL.md missing F-full contract token: {tok}"


def test_improve_single_final_confirmation_unconfirmed_circles_and_resume() -> None:
    # Positive 1: improve=2, max_rounds=6 -> 4 clean rounds (improve + 2), single final confirmation
    st = LoopState(round=1, max_rounds=6, improve_remaining=2)
    r1 = evaluate_case_a(st, improvement_status="active", current_fp="fp-1")
    assert r1["action"] == "direct_improve_circle"
    assert (st.round, st.improve_remaining, st.unconfirmed_circles, st.needs_confirmation_pass, st.next_stage) == (
        2, 1, 1, True, "Plan"
    )

    r2 = evaluate_case_a(st, improvement_status="active", current_fp="fp-2")
    assert r2["action"] == "direct_improve_circle"
    assert (st.round, st.improve_remaining, st.unconfirmed_circles, st.needs_confirmation_pass, st.next_stage) == (
        3, 0, 2, True, "Plan"
    )

    r3 = evaluate_case_a(st, improvement_status="active", current_fp="fp-3")
    assert r3["action"] == "enter_final_confirmation"
    assert (st.round, st.needs_confirmation_pass, st.next_stage, st.confirmation_fingerprint) == (
        4, False, "Verify", "fp-3"
    )

    r4 = evaluate_case_a(st, improvement_status="saturated", current_fp="fp-3")
    assert r4["action"] == "done_green" and r4["light"] == "green"
    assert st.status == "DONE" and st.unconfirmed_circles == 0 and st.round == 4

    # Positive 2: early saturation at R1 runs 2 clean rounds total
    sat = LoopState(round=1, max_rounds=6, improve_remaining=2)
    s1 = evaluate_case_a(sat, improvement_status="saturated", current_fp="fp-sat")
    assert s1["action"] == "enter_final_confirmation" and sat.round == 2
    s2 = evaluate_case_a(sat, improvement_status="saturated", current_fp="fp-sat")
    assert s2["action"] == "done_green" and s2["light"] == "green" and sat.unconfirmed_circles == 0

    # Negative 1: cap hit while unconfirmed_circles > 0 stays BLOCKED/red and refuses Finish DONE
    capped = LoopState(round=1, max_rounds=3, improve_remaining=2)
    evaluate_case_a(capped, improvement_status="active", current_fp="fp-1")  # -> R2, unconfirmed=1
    evaluate_case_a(capped, improvement_status="active", current_fp="fp-2")  # -> R3, unconfirmed=2
    cap_res = evaluate_case_a(capped, improvement_status="active", current_fp="fp-3")
    assert cap_res["action"] == "blocked_cap_before_confirmation"
    assert cap_res["light"] == "red" and capped.status == "BLOCKED" and capped.unconfirmed_circles == 2
    assert "Finish DONE" not in cap_res["options"]
    with pytest.raises(ValueError):
        apply_gate_choice(capped, "Finish DONE", cap_res["options"])

    # Negative 2: cold-start resume from BLOCKED with equal blocked_fingerprint keeps unconfirmed_circles
    # and still withdraws Finish DONE until confirmed
    resumed = resume_blocked_gate(capped, current_fp="fp-3")
    assert resumed["action"] == "blocked_resume_unconfirmed" and resumed["light"] == "red"
    assert capped.unconfirmed_circles == 2
    assert "Finish DONE" not in resumed["options"]

    # Snapshot accepted_copy BEFORE mutating capped through Continue +3 rounds -> DONE (F-3)
    accepted_copy = LoopState(
        round=capped.round,
        max_rounds=capped.max_rounds,
        improve_remaining=capped.improve_remaining,
        unconfirmed_circles=capped.unconfirmed_circles,
        needs_confirmation_pass=capped.needs_confirmation_pass,
        blocked_fingerprint=capped.blocked_fingerprint,
        status=capped.status,
    )
    assert accepted_copy.unconfirmed_circles == 2
    assert accepted_copy.needs_confirmation_pass is True
    assert accepted_copy.status == "BLOCKED"
    with pytest.raises(ValueError):
        apply_gate_choice(accepted_copy, "Finish DONE", resumed["options"])
    with pytest.raises(ValueError, match="cannot Finish DONE while unconfirmed"):
        apply_gate_choice(accepted_copy, "Finish DONE", ("Finish DONE",))

    # Prove unconfirmed_circles > 0 ALONE blocks Finish DONE even when needs_confirmation_pass is False (F-3)
    unconfirmed_only = LoopState(
        round=3,
        max_rounds=3,
        improve_remaining=0,
        unconfirmed_circles=2,
        needs_confirmation_pass=False,
        blocked_fingerprint="fp-3",
        status="BLOCKED",
    )
    resumed_unconf_only = resume_blocked_gate(unconfirmed_only, current_fp="fp-3")
    assert resumed_unconf_only["action"] == "blocked_resume_unconfirmed"
    assert "Finish DONE" not in resumed_unconf_only["options"]
    with pytest.raises(ValueError, match="cannot Finish DONE while unconfirmed"):
        apply_gate_choice(unconfirmed_only, "Finish DONE", ("Finish DONE",))

    # Negative 3: explicit Accept known issues with unconfirmed_circles == 2 closes DONE with yellow (never green)
    light = apply_gate_choice(accepted_copy, "Accept known issues", resumed["options"])
    assert accepted_copy.status == "DONE" and accepted_copy.accepted_known_issues is True
    assert light == "yellow" and light != "green"

    # Negative 3b: REQ-5 blocked_cap_unconfirmed branch (round >= max_rounds FIRST while improve_remaining > 0) (F-3)
    cap_active = LoopState(
        round=2,
        max_rounds=2,
        improve_remaining=2,
        unconfirmed_circles=1,
        needs_confirmation_pass=True,
    )
    cap_active_res = evaluate_case_a(cap_active, improvement_status="active", current_fp="fp-active-cap")
    assert cap_active_res["action"] == "blocked_cap_unconfirmed"
    assert cap_active.status == "BLOCKED" and cap_active_res["light"] == "red"
    assert cap_active.unconfirmed_circles == 1 and cap_active.improve_remaining == 2
    assert cap_active.round == 2 and cap_active.blocked_fingerprint == "fp-active-cap"
    assert "Finish DONE" not in cap_active_res["options"]
    with pytest.raises(ValueError):
        apply_gate_choice(cap_active, "Finish DONE", cap_active_res["options"])
    with pytest.raises(ValueError, match="cannot Finish DONE while unconfirmed"):
        apply_gate_choice(cap_active, "Finish DONE", ("Finish DONE",))

    # Continuing +3 rounds from resumed BLOCKED enters final confirmation and clears unconfirmed_circles to 0 -> green
    cont_light = apply_gate_choice(capped, "Continue +3 rounds", resumed["options"])
    assert cont_light == "in_progress" and capped.max_rounds == 6 and capped.status == "IN_PROGRESS"
    enter_conf = evaluate_case_a(capped, improvement_status="active", current_fp="fp-3")
    assert enter_conf["action"] == "enter_final_confirmation" and capped.needs_confirmation_pass is False
    final_conf = evaluate_case_a(capped, improvement_status="saturated", current_fp="fp-3")
    assert final_conf["action"] == "done_green" and final_conf["light"] == "green"
    assert capped.unconfirmed_circles == 0 and capped.status == "DONE"

    # Negative 4: confirmation fingerprint drift resets needs_confirmation_pass and refuses DONE/green
    drifted = LoopState(
        round=4,
        max_rounds=6,
        improve_remaining=0,
        unconfirmed_circles=2,
        needs_confirmation_pass=False,
        confirmation_fingerprint="fp-3",
    )
    d_res = evaluate_case_a(drifted, improvement_status="saturated", current_fp="fp-drifted")
    assert d_res["action"] == "reenter_after_drift"
    assert drifted.needs_confirmation_pass is True and drifted.unconfirmed_circles == 2 and drifted.status == "IN_PROGRESS"

    # Negative 5: missing/malformed improvement_status pre-confirmation fails closed without Finish DONE
    malformed = LoopState(round=1, max_rounds=5, improve_remaining=0)
    m_res = evaluate_case_a(malformed, improvement_status="", current_fp="fp-1")
    assert m_res["light"] == "red" and malformed.status == "BLOCKED" and "Finish DONE" not in m_res["options"]

    # Contract assertions across SKILL.md, persistent-setup/SKILL.md, and docs/guide.md (including F-2, F-7 locks)
    mode_text = read_repo_text("skills/persistent-mode/SKILL.md")
    for tok in (
        "- unconfirmed_circles: 0",
        "two-phase Case A skips redundant intermediate confirmation passes",
        "increment `unconfirmed_circles` by 1",
        "single final zero-edit confirmation pass",
        "reset `unconfirmed_circles = 0`",
        "Persist `unconfirmed_circles` unchanged across cold-start resume",
        "withdraw `Finish DONE` even if `blocked_fingerprint` matches current disk",
        "every other option of the re-presented gate keeps its own transition",
        "`Accept known issues` (`yellow`, `accepted_known_issues: true`) where offered",
        "`Accept self-reviewed result as DONE` (`yellow`)",
        "`needs_confirmation_pass == false`, `unconfirmed_circles == 0`, `status == DONE`",
        "`accepted_known_issues: true`",
    ):
        assert tok in mode_text, f"SKILL.md missing Case A / unconfirmed_circles token: {tok}"

    # F-2 negative lock: Phase 0 BLOCKED resume line keeps gate-preserving wording without blanket parenthetical
    resume_lines = [
        ln
        for ln in mode_text.splitlines()
        if "withdraw `Finish DONE` even if `blocked_fingerprint` matches current disk" in ln
    ]
    assert len(resume_lines) == 1
    assert "every other option of the re-presented gate keeps its own transition" in resume_lines[0]
    assert "remain available" not in resume_lines[0]

    # F-7 lock: both pre-confirmation cap-hit branches carry explicit Continue +3 rounds state-transition parentheticals
    preconf_continue_clause = (
        "(1) `Continue +3 rounds (Recommended)` "
        "(set `status = IN_PROGRESS`, raise `max_rounds` by 3, "
        "reset `rounds_since_improvement = 0` keeping `best_open`, "
        "and continue into the Else transition)"
    )
    assert mode_text.count(preconf_continue_clause) == 2, (
        f"expected 2 pre-confirmation Continue +3 rounds parentheticals, got {mode_text.count(preconf_continue_clause)}"
    )

    # Preserve all 3 pinned post-confirmation Finish DONE terminal gate lines
    finish_done_lines = [
        ln
        for ln in mode_text.splitlines()
        if "improvement_status" in ln and "Finish DONE" in ln and "counts as a terminal gate decision" in ln
    ]
    assert len(finish_done_lines) == 3, f"expected 3 pinned Finish DONE lines, got {len(finish_done_lines)}"

    setup_text = read_repo_text("skills/persistent-setup/SKILL.md")
    for tok in ("improve + 2", "improve + 4", "improve=2 max-rounds=6", "< improve + 2", "BLOCKED", "Accept known issues"):
        assert tok in setup_text, f"persistent-setup/SKILL.md missing token: {tok}"
    assert "2 * (1 + improve)" not in setup_text

    guide_text = read_repo_text("docs/guide.md")
    for tok in ("improve + 2", "improve + 4", "improve=2 max-rounds=6", "unconfirmed_circles", "Operator Journey Debrief"):
        assert tok in guide_text, f"docs/guide.md missing token: {tok}"
    assert "2 * (1 + improve)" not in guide_text
    assert "improve=2 max-rounds=8" not in guide_text


def test_stage4_path_a_ordering_and_stage6_wave_l_supersession_tolerance() -> None:
    # Positive 1: Path (a) exact 3-step ordering produces zero false-positive stray_edit
    allow = {"src/feature.py"}
    stray_ok = simulate_path_a_pre_wave(
        ("flush_run_artifacts", "capture_snapshot", "dispatch_workers"),
        allowlist=allow,
        worker_edits={"src/feature.py": "new-code"},
    )
    assert stray_ok == []

    # Negative 1: capturing snapshot before flushing run artifacts triggers false-positive stray_edit
    stray_bad = simulate_path_a_pre_wave(
        ("capture_snapshot", "flush_run_artifacts", "dispatch_workers"),
        allowlist=allow,
        worker_edits={"src/feature.py": "new-code"},
    )
    assert any("execution.md" in s for s in stray_bad)
    assert any("state.md" in s for s in stray_bad)

    # Positive 2: flat depth-1 supersession recorded in execution.md tolerates untouched 6-review/ & 7-retro/ links
    findings_ok = audit_wave_l_supersessions(
        superseded_entries=[
            {"old_id": "L-REQ-1", "new_id": "L-REQ-16", "narrows_elicit": False, "human_authorized": False},
            {"old_id": "L-REQ-2", "new_id": "L-REQ-17", "narrows_elicit": True, "human_authorized": True},
        ],
        execution_md_records=["L-REQ-1 -> L-REQ-16", "L-REQ-2 -> L-REQ-17"],
        cited_links=[
            ("docs/lifecycle/6-review/known-issues.md", "L-REQ-1"),
            ("docs/lifecycle/7-retro/lessons.md", "L-REQ-2"),
            ("docs/lifecycle/3-plan/requirements/new.md", "L-REQ-16"),
        ],
    )
    assert findings_ok == []

    # Negative 2: unrecorded supersession flagged MAJOR
    findings_unrec = audit_wave_l_supersessions(
        superseded_entries=[{"old_id": "L-REQ-1", "new_id": "L-REQ-16"}],
        execution_md_records=[],
        cited_links=[("docs/lifecycle/6-review/known-issues.md", "L-REQ-1")],
    )
    assert any(f["code"] == "unrecorded_supersession" and f["severity"] == "MAJOR" for f in findings_unrec)
    assert any(f["code"] == "stale_superseded_link" for f in findings_unrec)

    # Negative 3: stale superseded link in active 3-plan/, prd.md, or traversal-spoofed close-out path flagged MAJOR (F-6)
    findings_stale = audit_wave_l_supersessions(
        superseded_entries=[{"old_id": "L-REQ-1", "new_id": "L-REQ-16"}],
        execution_md_records=["L-REQ-1 -> L-REQ-16"],
        cited_links=[
            ("docs/lifecycle/3-plan/requirements/foo.md", "L-REQ-1"),
            ("docs/lifecycle/prd.md", "L-REQ-1"),
            ("docs/lifecycle/6-review/../3-plan/requirements/foo.md", "L-REQ-1"),
            ("docs/lifecycle/7-retro/../prd.md", "L-REQ-1"),
            (r"docs\lifecycle\6-review\..\3-plan\requirements\bar.md", "L-REQ-1"),
        ],
    )
    stale_findings = [f for f in findings_stale if f["code"] == "stale_superseded_link" and f["severity"] == "MAJOR"]
    assert len(stale_findings) == 5

    # Negative 4: unauthorized elicit.md narrowing flagged MAJOR (elicit_gap)
    findings_unauth = audit_wave_l_supersessions(
        superseded_entries=[{"old_id": "L-REQ-1", "new_id": "L-REQ-16", "narrows_elicit": True, "human_authorized": False}],
        execution_md_records=["L-REQ-1 -> L-REQ-16"],
        cited_links=[],
    )
    assert any(f["code"] == "unauthorized_elicit_narrowing" and f["root_cause"] == "elicit_gap" for f in findings_unauth)

    # Negative 5: nested / chained supersession rejected
    findings_nested = audit_wave_l_supersessions(
        superseded_entries=[{"old_id": "L-REQ-1", "new_id": "L-REQ-9"}],
        execution_md_records=["L-REQ-1 -> L-REQ-9", "L-REQ-9 -> L-REQ-16", "L-REQ-2 -> L-REQ-10 -> L-REQ-20"],
        cited_links=[],
    )
    assert any(f["code"] == "nested_supersession" and f["severity"] == "MAJOR" for f in findings_nested)

    # Contract assertions across all 7 Stage 4 / Stage 6 files
    contract_matrix: dict[str, tuple[str, ...]] = {
        "skills/persistent-mode/SKILL.md": (
            "Mandatory 3-step pre-wave sequence",
            "flushes `execution.md` and `state.md` to disk first",
            "captures the pre-wave workspace snapshot",
            "dispatches wave workers third",
            "flat depth-1 supersession",
            "<old-ID> -> <new-ID>",
            "explicit human authorization",
            "docs/lifecycle/6-review/",
            "docs/lifecycle/7-retro/",
        ),
        "skills/persistent-execute/SKILL.md": (
            "(1) parent flushes `execution.md` and `state.md` first",
            "(2) parent captures pre-wave workspace and `.persistent-mode/<slug>/*` snapshot second",
            "(3) parent dispatches wave workers third",
            "flat depth-1 supersession",
            "<old-ID> -> <new-ID>",
            "explicit human authorization before any supersession narrowing an `elicit.md` obligation",
        ),
        "agents/pm-execute.md": (
            "Path (a) pre-wave ordering:",
            "flush `execution.md` and `state.md` first",
            "capture the pre-wave workspace",
            "dispatch wave workers third",
            "flat depth-1 entry (`<old-ID> -> <new-ID>`)",
            "docs/lifecycle/6-review/",
            "docs/lifecycle/7-retro/",
            "explicit human authorization before any supersession narrowing an `elicit.md` obligation",
        ),
        "skills/persistent-execute/references/lifecycle-authoring.md": (
            "flat depth-1 supersession record (`<old-ID> -> <new-ID>`)",
            "docs/lifecycle/6-review/",
            "docs/lifecycle/7-retro/",
            "explicit human authorization",
        ),
        "skills/persistent-review/SKILL.md": (
            "flat depth-1 table (`<old-ID> -> <new-ID>`)",
            "docs/lifecycle/6-review/",
            "docs/lifecycle/7-retro/",
            "unrecorded supersessions",
            "narrowing an `elicit.md` obligation without explicit human authorization",
            "stale superseded links outside untouched close-out files",
        ),
        "agents/pm-review.md": (
            "flat depth-1 table (`<old-ID> -> <new-ID>`)",
            "docs/lifecycle/6-review/",
            "docs/lifecycle/7-retro/",
            "unrecorded supersessions",
            "narrowing an `elicit.md` obligation without explicit human authorization",
            "stale superseded links outside untouched close-out files",
        ),
        "skills/persistent-review/references/artifact-craft-qa.md": (
            "flat depth-1 supersession table",
            "<old-ID> -> <new-ID>",
            "docs/lifecycle/6-review/",
            "docs/lifecycle/7-retro/",
            "Unrecorded `Wave L` supersessions",
            "narrowing an `elicit.md` obligation without explicit human authorization",
            "stale superseded links outside untouched close-out files",
        ),
    }
    for rel, tokens in contract_matrix.items():
        text = read_repo_text(rel)
        for tok in tokens:
            assert tok in text, f"{rel} missing contract token: {tok}"


def test_operator_journey_debrief_retro_budget_provisional_fallback_and_readonly_try3() -> None:
    readonly_probes = [
        "python -m pytest -q",
        "git diff --stat",
        "python install.py --agent all --with-agents --dry-run",
    ]

    # Positive 1: grouped Before -> After -> Why + autonomous tradeoffs/deferred + 3 read-only probes
    full_debrief = {
        "banner": "",
        "before_after_why": [
            {
                "circle": "Initial Convergence",
                "before": "Intermediate improve passes re-confirmed every circle.",
                "after": "Single final zero-edit confirmation pass with unconfirmed_circles.",
                "why": "Eliminates redundant rounds while keeping green confirmation strict.",
            },
            {
                "circle": "Improve Circle 1",
                "before": "Coverage exclusions were unanchored.",
                "after": "Anchored strictly to depth-1 real <root>/coverage/ and <root>/htmlcov/.",
                "why": "Prevents exempting docs/lifecycle/5-verify/coverage/ or symlinks.",
            },
        ],
        "decisions_tradeoffs_deferred": [
            "Reclaimed 20+ KiB on SKILL.md via sibling delegation instead of raising byte cap; deferred remote CI refactor."
        ],
        "try3_probes": readonly_probes,
    }
    retro_ok_lines = [f"- line {i}" for i in range(1, 20)]
    assert validate_journey_debrief(full_debrief, stage7_executed=True, retro_entry_lines=retro_ok_lines) == []

    # Positive 2: improve=0 / doc-only streamlined single-entry path within <= 25-line retro.md budget
    streamlined_debrief = {
        "banner": "",
        "before_after_why": [
            {
                "circle": "Initial Convergence",
                "before": "Guide cited stale max-rounds=8.",
                "after": "Guide cites improve + 2 / improve + 4 and max-rounds=6.",
                "why": "Aligns setup docs with single final confirmation pass.",
            }
        ],
        "decisions_tradeoffs_deferred": ["Kept template structure intact; deferred extra examples."],
        "try3_probes": readonly_probes,
    }
    assert (
        validate_journey_debrief(
            streamlined_debrief,
            stage7_executed=True,
            retro_entry_lines=retro_ok_lines[:10],
            streamlined=True,
        )
        == []
    )

    # Positive 3: Stage-7-bypassed stop with [STAGE 7 BYPASSED - PROVISIONAL] fallback
    provisional_debrief = dict(streamlined_debrief)
    provisional_debrief["banner"] = "[STAGE 7 BYPASSED - PROVISIONAL]"
    provisional_debrief["synthesized_from"] = "execution.md + working-tree diff"
    assert validate_journey_debrief(provisional_debrief, stage7_executed=False) == []

    # Negative controls: missing sections, probe count != 3, mutating commands, unlabeled bypass, over-budget retro
    missing_baw = dict(full_debrief, before_after_why=[])
    assert any("Before -> After -> Why" in e for e in validate_journey_debrief(missing_baw, stage7_executed=True))

    missing_deferred = dict(full_debrief, decisions_tradeoffs_deferred=[])
    assert any("deferred" in e for e in validate_journey_debrief(missing_deferred, stage7_executed=True))

    bad_count_low = dict(full_debrief, try3_probes=readonly_probes[:2])
    assert any("exactly 3 probes" in e for e in validate_journey_debrief(bad_count_low, stage7_executed=True))

    bad_count_high = dict(full_debrief, try3_probes=[*readonly_probes, "git status -s"])
    assert any("exactly 3 probes" in e for e in validate_journey_debrief(bad_count_high, stage7_executed=True))

    for mutating_cmd in (
        "rm -rf build/",
        "git reset --hard HEAD",
        "pip install pytest",
        "sed -i 's/old/new/' README.md",
        "python scripts/check_release.py > out.txt",
        "python install.py --agent all --force",
    ):
        bad_probes = [readonly_probes[0], readonly_probes[1], mutating_cmd]
        errs = validate_try3_probes(bad_probes)
        assert any("mutating command" in e for e in errs), f"failed to reject mutating probe: {mutating_cmd}"

    unlabeled_bypass = dict(streamlined_debrief, banner="", synthesized_from="execution.md + diff")
    assert any("[STAGE 7 BYPASSED - PROVISIONAL]" in e for e in validate_journey_debrief(unlabeled_bypass, stage7_executed=False))

    over_budget_lines = [f"- line {i}" for i in range(1, RETRO_MAX_LINES_PER_ROUND + 2)]
    assert any(
        f"> {RETRO_MAX_LINES_PER_ROUND}" in e
        for e in validate_journey_debrief(full_debrief, stage7_executed=True, retro_entry_lines=over_budget_lines)
    )

    # Contract assertions across Stage 7, Stage 5, and orchestrator files
    contract_matrix: dict[str, tuple[str, ...]] = {
        "skills/persistent-mode/SKILL.md": (
            "Operator Journey Debrief",
            "Before -> After -> Why",
            "Initial Convergence",
            "Autonomous judgment calls, tradeoffs, and deferred out-of-scope items",
            "Try these 3 things",
            "streamlined single-entry path",
            "[STAGE 7 BYPASSED - PROVISIONAL]",
            "latest Stage 1-6 artifact plus current working-tree diff",
        ),
        "skills/persistent-retro/SKILL.md": (
            "<= 25",
            "Operator Journey Debrief",
            "Before -> After -> Why",
            "Autonomous judgment calls, tradeoffs, and deferred out-of-scope items",
            "Try these 3 things",
            "strictly read-only",
            "Streamlined single-entry path",
            "[STAGE 7 BYPASSED - PROVISIONAL]",
        ),
        "agents/pm-retro.md": (
            "Operator Journey Debrief",
            "<= 25",
            "Before -> After -> Why",
            "Try these 3 things",
            "strictly read-only",
            "streamlined single-entry path",
            "[STAGE 7 BYPASSED - PROVISIONAL]",
        ),
        "skills/persistent-retro/references/rca-and-known-issues.md": (
            "<= 25",
            "Operator Journey Debrief",
            "Before -> After -> Why",
            "Try these 3 things",
            "strictly read-only",
            "streamlined single-entry path",
            "[STAGE 7 BYPASSED - PROVISIONAL]",
        ),
        "skills/persistent-verify/SKILL.md": (
            "Operator Journey Debrief",
            "Try these 3 things",
            "strictly read-only",
            "zero workspace mutations",
            "<root>/coverage/",
            "<root>/htmlcov/",
            "docs/lifecycle/5-verify/coverage/",
            "packages/*/coverage/",
        ),
        "agents/pm-verify.md": (
            "Operator Journey Debrief",
            "Try these 3 things",
            "strictly read-only",
            "zero workspace mutations",
            "<root>/coverage/",
            "<root>/htmlcov/",
            "docs/lifecycle/5-verify/coverage/",
            "packages/*/coverage/",
        ),
        "skills/persistent-verify/references/test-procedures-and-vcrm.md": (
            "Operator Journey Debrief",
            "Try these 3 things",
            "strictly read-only",
            "zero workspace mutations",
            "<root>/coverage/",
            "<root>/htmlcov/",
            "docs/lifecycle/5-verify/coverage/",
            "packages/*/coverage/",
        ),
    }
    for rel, tokens in contract_matrix.items():
        text = read_repo_text(rel)
        for tok in tokens:
            assert tok in text, f"{rel} missing debrief/verify contract token: {tok}"


def test_seven_host_install_and_transform_invariant_survival(tmp_path: pathlib.Path) -> None:
    root = issue7_root()
    spec = importlib.util.spec_from_file_location("pm_install_issue7_it", root / "install.py")
    assert spec is not None and spec.loader is not None
    inst = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(inst)

    assert sorted(inst.KIT_SKILLS) == EXPECTED_SKILLS
    assert sorted(inst.KIT_AGENTS) == EXPECTED_AGENTS
    skills = inst.list_source_skills()
    assert len(skills) == 11
    ver = inst.pack_version()
    assert ver != "unknown"

    # 1. All 5 native hosts install, verify invariants, and cleanly uninstall
    for host in ("claude", "zcode", "openclaw", "copilot", "codex"):
        target = tmp_path / f"native-{host}"
        res = inst.install_native(target, skills, force=False, dry_run=False, write_release_info=False)
        assert res == (11, 0, 0, False), host
        assert not (target / "persistent-mode" / "references").exists(), host
        mode_installed = (target / "persistent-mode" / "SKILL.md").read_text(encoding="utf-8")
        assert verify_transform_invariants(mode_installed, host=host) == []
        assert inst.uninstall_for_agent(host, target, dry_run=False) == 0, host
        assert list(target.glob("*/SKILL.md")) == [], host

    # 2. Gemini TOML transform: parse with stdlib tomllib.loads and verify every invariant verbatim
    gemini_target = tmp_path / "transform-gemini"
    res_g = inst.install_transform("gemini", gemini_target, skills, force=False, dry_run=False)
    assert res_g == (11, 0, 0, False)
    gemini_mode_path = gemini_target / "persistent-mode.toml"
    assert gemini_mode_path.is_file()
    gemini_raw = gemini_mode_path.read_text(encoding="utf-8")
    if sys.version_info >= (3, 11):
        assert tomllib is not None
    if tomllib is not None:
        for toml_file in sorted(gemini_target.glob("*.toml")):
            parsed_any = tomllib.loads(toml_file.read_text(encoding="utf-8"))
            assert isinstance(parsed_any.get("description"), str) and parsed_any["description"]
            assert isinstance(parsed_any.get("prompt"), str) and parsed_any["prompt"]
        parsed_mode = tomllib.loads(gemini_raw)
        gemini_prompt = parsed_mode["prompt"]
    else:  # pragma: no cover - Python 3.9/3.10 fallback
        gemini_prompt = gemini_raw
    assert f"<!-- Pack version: {ver} -->" in gemini_prompt
    assert verify_transform_invariants(gemini_prompt, host="gemini") == []
    assert inst.uninstall_for_agent("gemini", gemini_target, dry_run=False) == 0
    assert list(gemini_target.glob("*.toml")) == []

    # 3. Cursor MDC transform: verify frontmatter and every invariant verbatim
    cursor_target = tmp_path / "transform-cursor"
    res_c = inst.install_transform("cursor", cursor_target, skills, force=False, dry_run=False)
    assert res_c == (11, 0, 0, False)
    cursor_mode_path = cursor_target / "persistent-mode.mdc"
    assert cursor_mode_path.is_file()
    cursor_mdc = cursor_mode_path.read_text(encoding="utf-8")
    assert "alwaysApply: false" in cursor_mdc
    assert f"<!-- Pack version: {ver} -->" in cursor_mdc
    assert verify_transform_invariants(cursor_mdc, host="cursor") == []
    assert inst.uninstall_for_agent("cursor", cursor_target, dry_run=False) == 0
    assert list(cursor_target.glob("*.mdc")) == []

    # 4. Seeded-violation negative controls for transform invariant checker
    dropped_inv = cursor_mdc.replace("<root>/htmlcov/", "")
    errs_missing = verify_transform_invariants(dropped_inv, host="cursor")
    assert any("<root>/htmlcov/" in e for e in errs_missing)

    inlined_ref = cursor_mdc + "\n## Appendix: references/extra.md\n"
    errs_appendix = verify_transform_invariants(inlined_ref, host="cursor")
    assert any("Appendix: references/" in e for e in errs_appendix)
