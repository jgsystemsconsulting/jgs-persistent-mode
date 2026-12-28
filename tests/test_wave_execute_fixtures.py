"""Fixture simulations and prose guards for v0.6.0 wave-parallel Execute rules.

Simulations verify DAG validation, normalized path overlap splitting,
max_parallel packing, post-wave stray-edit/collision detection, drain-on-abort
priority, and between-wave vs mid-wave resume coherence. They do not prove LLM
adherence; Task 5 covers live integration scenarios.
"""
import pathlib
import posixpath
import re
import pytest

ROOT = pathlib.Path(__file__).resolve().parent.parent
ABORT_PRIORITY = {"elicit_gap": 3, "research_gap": 2, "plan_flaw": 1}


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


def _is_forbidden_code_path(path: str) -> bool:
    norm = normalize_path(path, windows=True).rstrip("/")
    return (
        norm in (".", "")
        or paths_overlap(norm, "docs/lifecycle", windows=True)
        or paths_overlap(norm, ".persistent-mode", windows=True)
    )


def validate_task_graph(tasks: list[dict]) -> list[str]:
    errors = []
    ids = [t["id"] for t in tasks]
    id_set = set(ids)
    if len(ids) != len(id_set):
        errors.append("duplicate task ID")
    deps_map = {}
    for t in tasks:
        tid = t["id"]
        files = t.get("files") or []
        if not files:
            errors.append(f"{tid}: empty Files")
        for f in files:
            if _is_forbidden_code_path(f):
                errors.append(f"{tid}: forbidden path {f}")
        deps = t.get("depends_on") or []
        for d in deps:
            if d not in id_set:
                errors.append(f"{tid}: unknown dependency {d}")
        deps_map[tid] = [d for d in deps if d in id_set]
    state = {}  # 0=unvisited, 1=visiting, 2=done

    def dfs(node: str) -> bool:
        state[node] = 1
        for dep in deps_map.get(node, []):
            st = state.get(dep, 0)
            if st == 1 or (st == 0 and dfs(dep)):
                return True
        state[node] = 2
        return False

    for tid in ids:
        if state.get(tid, 0) == 0 and dfs(tid):
            errors.append(f"dependency cycle involving {tid}")
            break
    return errors


def select_execute_path(execution_mode: str, has_dispatch: bool, task_count: int) -> str:
    if execution_mode == "subagent" and has_dispatch and task_count >= 2:
        return "path-a"
    return "path-b"


def build_waves(
    tasks: list[dict],
    *,
    max_parallel: int = 3,
    lifecycle_enabled: bool = True,
    lifecycle_deferred: bool = False,
    lifecycle_no_change: bool = False,
    windows: bool = True,
) -> list[list[str]]:
    if not isinstance(max_parallel, int) or max_parallel < 1 or max_parallel > 6:
        raise ValueError(f"max_parallel must be integer 1..6, got {max_parallel!r}")
    errors = validate_task_graph(tasks)
    if errors:
        raise ValueError("; ".join(errors))
    by_id = {t["id"]: t for t in tasks}
    levels: dict[str, int] = {}

    def level_of(tid: str) -> int:
        if tid in levels:
            return levels[tid]
        deps = by_id[tid].get("depends_on") or []
        lvl = 1 if not deps else 1 + max(level_of(d) for d in deps)
        levels[tid] = lvl
        return lvl

    for t in tasks:
        level_of(t["id"])

    waves: list[list[str]] = []
    max_lvl = max(levels.values(), default=0)
    for lvl in range(1, max_lvl + 1):
        pending = [t for t in tasks if levels[t["id"]] == lvl]
        while pending:
            wave: list[str] = []
            wave_files: list[str] = []
            nxt: list[dict] = []
            for t in pending:
                tfiles = t["files"]
                conflict = any(paths_overlap(tf, wf, windows=windows) for tf in tfiles for wf in wave_files)
                if len(wave) < max_parallel and not conflict:
                    wave.append(t["id"])
                    wave_files.extend(tfiles)
                else:
                    nxt.append(t)
            waves.append(wave)
            pending = nxt

    if lifecycle_enabled and not lifecycle_deferred and not lifecycle_no_change:
        waves.append(["Wave L"])
    return waves


def check_wave_stray_edits(
    pre_digests: dict[str, str],
    post_digests: dict[str, str],
    declared_files: set[str],
    worker_touched_lists: list[set[str]],
    *,
    is_lifecycle_wave: bool = False,
    slug: str | None = None,
    windows: bool = True,
) -> list[str]:
    errors = []
    norm_pre = {normalize_path(p, windows=windows).rstrip("/"): digest for p, digest in pre_digests.items()}
    norm_post: dict[str, tuple[str, str]] = {}
    for p in sorted(post_digests):
        np_key = normalize_path(p, windows=windows).rstrip("/")
        norm_post[np_key] = (p, post_digests[p])

    changed: list[str] = []
    for np_key, (orig_p, digest) in norm_post.items():
        if np_key not in norm_pre or norm_pre[np_key] != digest:
            changed.append(orig_p)
    for orig_p in sorted(pre_digests):
        np_key = normalize_path(orig_p, windows=windows).rstrip("/")
        if np_key not in norm_post:
            changed.append(orig_p)

    if is_lifecycle_wave:
        for p in changed:
            np = normalize_path(p, windows=True).rstrip("/")
            if slug is not None:
                plan_allowed = (
                    re.fullmatch(r"\.persistent-mode/[^/]+/plan\.md", np) is not None
                    and np == f".persistent-mode/{slug.casefold()}/plan.md"
                )
            else:
                plan_allowed = re.fullmatch(r"\.persistent-mode/[^/]+/plan\.md", np) is not None
            allowed = np.startswith("docs/lifecycle/") or plan_allowed
            if not allowed:
                errors.append(f"stray_edit: {p}")
        return errors

    norm_declared = [normalize_path(d, windows=windows).rstrip("/") for d in declared_files]
    for p in changed:
        np = normalize_path(p, windows=windows).rstrip("/")
        if not any(np == nd or np.startswith(nd + "/") for nd in norm_declared):
            errors.append(f"stray_edit: {p}")

    seen: dict[str, int] = {}
    for w_set in worker_touched_lists:
        worker_norm = {normalize_path(p, windows=windows).rstrip("/"): p for p in sorted(w_set)}
        for np, orig_p in worker_norm.items():
            seen[np] = seen.get(np, 0) + 1
            if seen[np] == 2:
                errors.append(f"wave_collision: {orig_p}")
    return errors


def resolve_wave_abort(receipts: list[dict], stray_errors: list[str]) -> dict:
    all_touched = sorted({f for r in receipts for f in (r.get("files_touched") or [])})
    reasons = [r["abort_reentry"] for r in receipts if r.get("abort_reentry")]
    if stray_errors:
        reasons.append("plan_flaw")
    if not reasons:
        return {"halt_later_waves": False, "abort_reentry": None, "all_touched": all_touched}
    best = max(reasons, key=lambda r: ABORT_PRIORITY.get(r, 0))
    return {"halt_later_waves": True, "abort_reentry": best, "all_touched": all_touched}


def plan_resume_waves(
    waves: list[list[str]],
    completed_tasks: set[str],
    unrecorded_edits: list[str],
    plan_changed: bool,
) -> dict:
    if plan_changed:
        return {"remaining_waves": [list(w) for w in waves], "force_confirmation": True, "fallback_sequential": False}
    rem = [[t for t in w if t not in completed_tasks] for w in waves]
    rem = [w for w in rem if w]
    if unrecorded_edits:
        return {"remaining_waves": rem, "force_confirmation": True, "fallback_sequential": True}
    return {"remaining_waves": rem, "force_confirmation": False, "fallback_sequential": False}


def test_valid_dag_packs_parallel_and_dependent_waves_with_wave_l():
    tasks = [
        {"id": "Task 1", "files": ["src/rate_limit.py", "tests/test_rate_limit.py"], "depends_on": []},
        {"id": "Task 2", "files": ["src/headers.py", "tests/test_headers.py"], "depends_on": []},
        {"id": "Task 3", "files": ["src/router.py", "tests/test_router.py"], "depends_on": ["Task 1", "Task 2"]},
    ]
    assert validate_task_graph(tasks) == []
    assert build_waves(tasks) == [["Task 1", "Task 2"], ["Task 3"], ["Wave L"]]


def test_max_parallel_cap_and_bounds():
    tasks = [
        {"id": f"Task {i}", "files": [f"src/m{i}.py"], "depends_on": []}
        for i in range(1, 5)
    ]
    assert build_waves(tasks, max_parallel=3, lifecycle_enabled=False) == [
        ["Task 1", "Task 2", "Task 3"],
        ["Task 4"],
    ]
    assert build_waves(tasks, max_parallel=1, lifecycle_enabled=False) == [
        ["Task 1"], ["Task 2"], ["Task 3"], ["Task 4"],
    ]
    with pytest.raises(ValueError):
        build_waves(tasks, max_parallel=0)
    with pytest.raises(ValueError):
        build_waves(tasks, max_parallel=7)


def test_dag_rejects_cycles_missing_refs_empty_and_forbidden_files():
    cycle = [
        {"id": "Task 1", "files": ["a.py"], "depends_on": ["Task 2"]},
        {"id": "Task 2", "files": ["b.py"], "depends_on": ["Task 1"]},
    ]
    assert any("cycle" in e for e in validate_task_graph(cycle))

    missing = [{"id": "Task 1", "files": ["a.py"], "depends_on": ["Task 9"]}]
    assert any("unknown dependency Task 9" in e for e in validate_task_graph(missing))

    empty = [{"id": "Task 1", "files": [], "depends_on": []}]
    assert any("empty Files" in e for e in validate_task_graph(empty))

    forbidden_lc = [{"id": "Task 1", "files": ["docs/lifecycle/prd.md"], "depends_on": []}]
    assert any("forbidden path" in e for e in validate_task_graph(forbidden_lc))

    forbidden_pm = [{"id": "Task 1", "files": [".persistent-mode/slug/execution.md"], "depends_on": []}]
    assert any("forbidden path" in e for e in validate_task_graph(forbidden_pm))

    forbidden_docs_ancestor = [{"id": "Task 1", "files": ["docs/"], "depends_on": []}]
    assert any("forbidden path" in e for e in validate_task_graph(forbidden_docs_ancestor))

    forbidden_root = [{"id": "Task 1", "files": ["."], "depends_on": []}]
    assert any("forbidden path" in e for e in validate_task_graph(forbidden_root))

    dup_ids = [
        {"id": "Task 1", "files": ["a.py"], "depends_on": []},
        {"id": "Task 1", "files": ["b.py"], "depends_on": []},
    ]
    assert any("duplicate task ID" in e for e in validate_task_graph(dup_ids))

    assert validate_task_graph([{"id": "Task 1", "files": ["docs/other.md"], "depends_on": []}]) == []


def test_overlap_splitting_exact_windows_casefold_and_dir_prefix():
    tasks = [
        {"id": "Task 1", "files": ["src/Auth/login.py"], "depends_on": []},
        {"id": "Task 2", "files": ["SRC/auth/LOGIN.py"], "depends_on": []},
        {"id": "Task 3", "files": ["src/auth/"], "depends_on": []},
        {"id": "Task 4", "files": ["src/billing.py"], "depends_on": []},
    ]
    assert build_waves(tasks, max_parallel=3, lifecycle_enabled=False, windows=True) == [
        ["Task 1", "Task 4"],
        ["Task 2"],
        ["Task 3"],
    ]


def test_path_a_vs_path_b_routing():
    assert select_execute_path("subagent", True, 2) == "path-a"
    assert select_execute_path("subagent", True, 1) == "path-b"
    assert select_execute_path("subagent", True, 0) == "path-b"
    assert select_execute_path("inline", True, 4) == "path-b"
    assert select_execute_path("subagent", False, 4) == "path-b"


def test_stray_edit_and_wave_collision_guards():
    assert check_wave_stray_edits(
        pre_digests={"baseline.py": "h-base", ".persistent-mode/demo/state.md": "h-st"},
        post_digests={
            "baseline.py": "h-base",
            ".persistent-mode/demo/state.md": "h-st",
            "src/a.py": "h-a",
            "src/sub/b.py": "h-b",
        },
        declared_files={"src/a.py", "src/sub/"},
        worker_touched_lists=[{"src/a.py"}, {"src/sub/b.py"}],
    ) == []

    ancestor_edit = check_wave_stray_edits(
        pre_digests={},
        post_digests={"src/auth": "h-dir"},
        declared_files={"src/auth/login.py"},
        worker_touched_lists=[{"src/auth"}],
    )
    assert any("stray_edit: src/auth" in e for e in ancestor_edit)

    stray_code = check_wave_stray_edits(
        pre_digests={},
        post_digests={"src/a.py": "h-a", "src/undeclared.py": "h-u"},
        declared_files={"src/a.py"},
        worker_touched_lists=[{"src/a.py"}],
    )
    assert any("stray_edit: src/undeclared.py" in e for e in stray_code)

    stray_lc = check_wave_stray_edits(
        pre_digests={},
        post_digests={"src/a.py": "h-a", "docs/lifecycle/prd.md": "h-lc"},
        declared_files={"src/a.py"},
        worker_touched_lists=[{"src/a.py"}],
    )
    assert any("stray_edit: docs/lifecycle/prd.md" in e for e in stray_lc)

    stray_pm = check_wave_stray_edits(
        pre_digests={".persistent-mode/demo/execution.md": "h-exec-0"},
        post_digests={"src/a.py": "h-a", ".persistent-mode/demo/execution.md": "h-exec-1"},
        declared_files={"src/a.py"},
        worker_touched_lists=[{"src/a.py"}],
    )
    assert any("stray_edit: .persistent-mode/demo/execution.md" in e for e in stray_pm)

    stray_dirty_mut = check_wave_stray_edits(
        pre_digests={"baseline.py": "h-base-0", "src/wave1.py": "h-w1-0"},
        post_digests={"baseline.py": "h-base-1", "src/wave1.py": "h-w1-1", "src/wave2.py": "h-w2"},
        declared_files={"src/wave2.py"},
        worker_touched_lists=[{"src/wave2.py"}],
    )
    assert any("stray_edit: baseline.py" in e for e in stray_dirty_mut)
    assert any("stray_edit: src/wave1.py" in e for e in stray_dirty_mut)

    collision = check_wave_stray_edits(
        pre_digests={},
        post_digests={"src/a.py": "h-a"},
        declared_files={"src/a.py"},
        worker_touched_lists=[{"src/a.py"}, {"src/a.py"}],
    )
    assert any("wave_collision: src/a.py" in e for e in collision)

    wave_l_ok = check_wave_stray_edits(
        pre_digests={"src/code.py": "h-code-0", ".persistent-mode/demo/plan.md": "h-plan-0"},
        post_digests={
            "src/code.py": "h-code-0",
            "docs/lifecycle/prd.md": "h-lc",
            ".persistent-mode/demo/plan.md": "h-plan-1",
        },
        declared_files=set(),
        worker_touched_lists=[{"docs/lifecycle/prd.md"}],
        is_lifecycle_wave=True,
        slug="demo",
    )
    assert wave_l_ok == []

    wave_l_stray = check_wave_stray_edits(
        pre_digests={"src/code.py": "h-code-0"},
        post_digests={"src/code.py": "h-code-1", "docs/lifecycle/prd.md": "h-lc"},
        declared_files=set(),
        worker_touched_lists=[{"docs/lifecycle/prd.md"}],
        is_lifecycle_wave=True,
        slug="demo",
    )
    assert any("stray_edit: src/code.py" in e for e in wave_l_stray)

    wave_l_stray_pm = check_wave_stray_edits(
        pre_digests={".persistent-mode/demo/execution.md": "h-exec-0"},
        post_digests={
            "docs/lifecycle/prd.md": "h-lc",
            ".persistent-mode/demo/execution.md": "h-exec-1",
            ".persistent-mode/other/plan.md": "h-other-plan",
        },
        declared_files=set(),
        worker_touched_lists=[{"docs/lifecycle/prd.md"}],
        is_lifecycle_wave=True,
        slug="demo",
    )
    assert any("stray_edit: .persistent-mode/demo/execution.md" in e for e in wave_l_stray_pm)
    assert any("stray_edit: .persistent-mode/other/plan.md" in e for e in wave_l_stray_pm)

    wave_l_nested_plan = check_wave_stray_edits(
        pre_digests={},
        post_digests={"docs/lifecycle/prd.md": "h-lc", ".persistent-mode/demo/nested/plan.md": "h-nested"},
        declared_files=set(),
        worker_touched_lists=[{"docs/lifecycle/prd.md"}],
        is_lifecycle_wave=True,
    )
    assert any("stray_edit: .persistent-mode/demo/nested/plan.md" in e for e in wave_l_nested_plan)


def test_drain_on_abort_selects_highest_upstream_and_halts_later_waves():
    receipts = [
        {"task": "Task 1", "status": "DONE", "files_touched": ["src/a.py"], "abort_reentry": None},
        {"task": "Task 2", "status": "ABORT", "files_touched": ["src/b.py"], "abort_reentry": "plan_flaw"},
        {"task": "Task 3", "status": "ABORT", "files_touched": ["src/c.py"], "abort_reentry": "research_gap"},
    ]
    res = resolve_wave_abort(receipts, stray_errors=[])
    assert res["halt_later_waves"] is True
    assert res["abort_reentry"] == "research_gap"
    assert res["all_touched"] == ["src/a.py", "src/b.py", "src/c.py"]

    res_stray = resolve_wave_abort([receipts[0]], stray_errors=["stray_edit: src/x.py"])
    assert res_stray["halt_later_waves"] is True
    assert res_stray["abort_reentry"] == "plan_flaw"


def test_wave_resume_between_wave_vs_mid_wave_and_plan_change():
    waves = [["Task 1", "Task 2"], ["Task 3"], ["Wave L"]]
    clean = plan_resume_waves(waves, {"Task 1", "Task 2"}, unrecorded_edits=[], plan_changed=False)
    assert clean == {"remaining_waves": [["Task 3"], ["Wave L"]], "force_confirmation": False, "fallback_sequential": False}

    mid = plan_resume_waves(waves, {"Task 1"}, unrecorded_edits=["src/b.py"], plan_changed=False)
    assert mid == {"remaining_waves": [["Task 2"], ["Task 3"], ["Wave L"]], "force_confirmation": True, "fallback_sequential": True}

    replanned = plan_resume_waves(waves, {"Task 1", "Task 2"}, unrecorded_edits=[], plan_changed=True)
    assert replanned == {"remaining_waves": waves, "force_confirmation": True, "fallback_sequential": False}


def test_wave_l_skipped_when_disabled_deferred_or_no_change():
    tasks = [
        {"id": "Task 1", "files": ["a.py"], "depends_on": []},
        {"id": "Task 2", "files": ["b.py"], "depends_on": []},
    ]
    assert build_waves(tasks, lifecycle_enabled=False) == [["Task 1", "Task 2"]]
    assert build_waves(tasks, lifecycle_deferred=True) == [["Task 1", "Task 2"]]
    assert build_waves(tasks, lifecycle_no_change=True) == [["Task 1", "Task 2"]]


def test_wave_fixture_file_keeps_lf_endings():
    raw = (ROOT / "tests/test_wave_execute_fixtures.py").read_bytes()
    assert b"\r" not in raw


def test_orchestrator_carries_wave_execute_rules_and_fields():
    t = skill_text("skills/persistent-mode/SKILL.md")
    for s in (
        "[max-parallel=N]",
        "max_parallel = 3",
        "- execute_dispatch: none",
        "- execute_completed_tasks: none",
        "## Stage 4 wave execution",
        "Path (a)",
        "Path (b)",
        "Wave L",
        "stray_edit:",
        "wave_collision:",
        "fallback=wave-<W>-sequential",
        "elicit_gap` > `research_gap` > `plan_flaw",
        "drain",
        "unrecorded edits found on resume",
        "per-path content digests",
        "never excluding `.persistent-mode/` during Waves `1` to `K`",
        "pre-`Wave L` snapshot",
        "ancestor directory prefixes",
        "**Stage 4 exit check:**",
        "git status --porcelain -uall",
    ):
        assert s in t, s
    assert t.count("## Stage 4 wave execution") == 1


def test_stage_skills_carry_wave_contracts_and_keep_existing_tables():
    p = skill_text("skills/persistent-plan/SKILL.md")
    x = skill_text("skills/persistent-execute/SKILL.md")
    r = skill_text("skills/persistent-review/SKILL.md")
    assert "- Files:" in p and "- Depends on:" in p and "acyclic" in p
    assert "docs/lifecycle/" in p and "lockfile" in p
    assert "Req ID | AC Ref | Level | Oracle / Assertion | Check" in p
    assert "Path (a)" in x and "Path (b)" in x and "Wave L" in x
    assert "Files:` allowlist" in x or "`Files:` allowlist" in x
    assert "structured receipt" in x and "targeted checks" in x
    assert "stray_edit" in r and "wave_collision" in r and "Depends on:" in r


def test_agent_mirrors_carry_wave_contracts_and_pm_execute_stays_dispatch_free():
    p = skill_text("agents/pm-plan.md")
    x = skill_text("agents/pm-execute.md")
    r = skill_text("agents/pm-review.md")
    assert "`Files:`" in p and "`Depends on:`" in p
    assert "tools: Read, Write, Edit, Bash, Grep, Glob, Skill" in x
    assert "Path (a)" in x and "Wave L" in x and "Files:` allowlist" in x
    assert "structured receipt" in x and "no secrets or local paths" in x
    assert "stray_edit" in r and "Depends on:" in r
