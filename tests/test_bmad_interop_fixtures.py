# Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE.
# SPDX-License-Identifier: MPL-2.0
"""Fixture simulations and prose guards for v0.7.0 BMAD interoperability rules."""
from __future__ import annotations

import pathlib
import posixpath


ROOT = pathlib.Path(__file__).resolve().parent.parent


def skill_text(rel: str) -> str:
    return (ROOT / rel).read_bytes().decode("utf-8")


def normalize_path(path: str, *, windows: bool = True) -> str:
    cleaned = path.strip().replace("\\", "/")
    had_trailing = cleaned.endswith("/")
    norm = posixpath.normpath(cleaned)
    if norm.startswith("./"):
        norm = norm[2:]
    if windows:
        norm = norm.casefold()
    if had_trailing and norm != ".":
        norm += "/"
    return norm


def paths_overlap(a: str, b: str, *, windows: bool = True) -> bool:
    na = normalize_path(a, windows=windows).rstrip("/")
    nb = normalize_path(b, windows=windows).rstrip("/")
    if na == nb:
        return True
    return na.startswith(nb + "/") or nb.startswith(na + "/")


def detect_bmad_and_lifecycle(
    root: pathlib.Path,
    *,
    no_bmad: bool = False,
    no_lifecycle: bool = False,
    with_lifecycle: bool = False,
) -> dict[str, str]:
    has_bmad = (root / "_bmad").is_dir() and (
        root / "_bmad-output" / "planning-artifacts"
    ).is_dir()
    if no_bmad:
        bmad_mode = "disabled (no-bmad)"
    elif has_bmad:
        bmad_mode = "enabled"
    else:
        bmad_mode = "disabled"

    has_disabled_file = (root / "docs" / "lifecycle" / ".disabled").is_file()
    if no_lifecycle:
        lifecycle = "disabled (no-lifecycle)"
    elif has_disabled_file:
        lifecycle = "disabled (.disabled)"
    elif bmad_mode == "enabled" and not with_lifecycle:
        lifecycle = "disabled (bmad-managed)"
    else:
        lifecycle = "enabled"

    return {"bmad_mode": bmad_mode, "lifecycle": lifecycle}


def is_forbidden_stage4_code_path(path: str, *, bmad_mode: bool) -> bool:
    norm = normalize_path(path, windows=True).rstrip("/")
    if norm in (".", ""):
        return True
    if paths_overlap(norm, "docs/lifecycle", windows=True):
        return True
    if paths_overlap(norm, ".persistent-mode", windows=True):
        return True
    if bmad_mode and paths_overlap(
        norm, "_bmad-output/planning-artifacts", windows=True
    ):
        return True
    return False


def evaluate_bmad_prereq_gate(bmad_mode: str, bmad_prereq: str) -> str:
    if bmad_mode != "enabled":
        return "PROCEED"
    if bmad_prereq.strip().lower() in ("", "none"):
        return "PROCEED"
    return "BLOCKED:bmad_prereq"


def test_bmad_detection_and_shadow_lifecycle_suppression(tmp_path: pathlib.Path):
    # Non-BMAD repo stays default-on for lifecycle
    plain = tmp_path / "plain"
    plain.mkdir()
    assert detect_bmad_and_lifecycle(plain) == {
        "bmad_mode": "disabled",
        "lifecycle": "enabled",
    }

    # BMAD repo auto-enables bmad_mode and auto-disables shadow docs/lifecycle/
    bmad_repo = tmp_path / "bmad_repo"
    (bmad_repo / "_bmad").mkdir(parents=True)
    (bmad_repo / "_bmad-output" / "planning-artifacts").mkdir(parents=True)
    assert detect_bmad_and_lifecycle(bmad_repo) == {
        "bmad_mode": "enabled",
        "lifecycle": "disabled (bmad-managed)",
    }

    # Explicit with-lifecycle opt-in overrides auto-disable
    assert detect_bmad_and_lifecycle(bmad_repo, with_lifecycle=True) == {
        "bmad_mode": "enabled",
        "lifecycle": "enabled",
    }

    # Explicit no-bmad disables BMAD mode and restores default lifecycle
    assert detect_bmad_and_lifecycle(bmad_repo, no_bmad=True) == {
        "bmad_mode": "disabled (no-bmad)",
        "lifecycle": "enabled",
    }


def test_bmad_planning_artifacts_forbidden_in_stage4_files_allowlist():
    for forbidden in (
        "_bmad-output/planning-artifacts/prd.md",
        "_bmad-output/planning-artifacts/version-roadmap.md",
        "_bmad-output/planning-artifacts/",
        "_bmad-output/",
        "_BMAD-OUTPUT\\Planning-Artifacts\\epics.md",
    ):
        assert is_forbidden_stage4_code_path(forbidden, bmad_mode=True), forbidden

    # Implementation artifacts (explicit closeout task) and app code remain allowed
    assert not is_forbidden_stage4_code_path(
        "_bmad-output/implementation-artifacts/sprint-status.yaml", bmad_mode=True
    )
    assert not is_forbidden_stage4_code_path("apps/web/src/app/page.tsx", bmad_mode=True)

    # Non-BMAD repos do not ban arbitrary _bmad-output paths
    assert not is_forbidden_stage4_code_path(
        "_bmad-output/planning-artifacts/prd.md", bmad_mode=False
    )


def test_bmad_prereq_gate_pauses_before_stage4():
    assert evaluate_bmad_prereq_gate("enabled", "none") == "PROCEED"
    assert (
        evaluate_bmad_prereq_gate(
            "enabled", "bmad-prd (reconcile launch pricing quote quota)"
        )
        == "BLOCKED:bmad_prereq"
    )
    assert (
        evaluate_bmad_prereq_gate("disabled", "bmad-prd (ignored when disabled)")
        == "PROCEED"
    )


def test_bmad_interop_fixture_file_keeps_lf_endings():
    raw = (ROOT / "tests/test_bmad_interop_fixtures.py").read_bytes()
    assert b"\r" not in raw


def test_orchestrator_carries_bmad_interop_rules_and_fields():
    t = skill_text("skills/persistent-mode/SKILL.md")
    for token in (
        "[no-lifecycle|with-lifecycle]",
        "[no-bmad]",
        "- bmad_mode:",
        "- bmad_prereq: none",
        "- bmad_closeout: none",
        "lifecycle: disabled (bmad-managed)",
        "## BMAD interoperability",
        "_bmad-output/planning-artifacts/",
        "blocked_by: bmad_prereq",
        "## BMAD Closeout Handoff",
    ):
        assert token in t, token
    assert t.count("## BMAD interoperability") == 1


def test_stage_skills_and_agent_mirrors_carry_bmad_interop_contracts():
    skill_expectations = {
        "skills/persistent-elicit/SKILL.md": ("## BMAD interoperability", "bmad_prereq:"),
        "skills/persistent-research/SKILL.md": (
            "## BMAD interoperability",
            "_bmad/_config/bmad-help.csv",
            "## BMAD Context Read",
        ),
        "skills/persistent-plan/SKILL.md": (
            "## BMAD interoperability",
            "_bmad-output/planning-artifacts/",
        ),
        "skills/persistent-execute/SKILL.md": (
            "## BMAD interoperability",
            "abort_reentry: elicit_gap (bmad_prereq required)",
        ),
        "skills/persistent-verify/SKILL.md": (
            "## BMAD interoperability",
            "BMAD Boundary Check",
        ),
        "skills/persistent-review/SKILL.md": (
            "BMAD governance check",
            "_bmad-output/planning-artifacts/",
            "bmad_prereq",
        ),
        "skills/persistent-retro/SKILL.md": (
            "## BMAD interoperability",
            "## BMAD Closeout Handoff",
            "bmad-retrospective",
        ),
    }
    for rel, tokens in skill_expectations.items():
        text = skill_text(rel)
        assert "\u2014" not in text, f"U+2014 found in {rel}"
        for tok in tokens:
            assert tok in text, f"{tok} missing in {rel}"

    for agent in (
        "agents/pm-elicit.md",
        "agents/pm-research.md",
        "agents/pm-plan.md",
        "agents/pm-execute.md",
        "agents/pm-verify.md",
        "agents/pm-review.md",
        "agents/pm-retro.md",
    ):
        text = skill_text(agent)
        assert "BMAD interoperability" in text, f"BMAD interoperability missing in {agent}"
