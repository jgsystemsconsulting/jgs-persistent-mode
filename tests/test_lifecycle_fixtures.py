"""Fixture simulations for the lifecycle document rules.

These tests simulate the spec mechanics (index integrity, ID allocation,
gate manifest comparison) on small fixture trees. They prove the rules are
coherent and give later tasks fail-first witnesses. They do not prove an
agent follows the skill prose; the integration scenario runs cover that.
"""
import hashlib
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent

WRITE_SET = (
    "docs/lifecycle/5-verify/coverage/",
    "docs/lifecycle/6-review/",
    "docs/lifecycle/7-retro/",
    "docs/lifecycle/5-verify/index.md",
    "docs/lifecycle/6-review/index.md",
    "docs/lifecycle/7-retro/index.md",
    "docs/lifecycle/index.md",
)

EXPECTED_EOL = {
    "skills/persistent-mode/SKILL.md": "LF",
    "skills/persistent-elicit/SKILL.md": "CRLF",
    "skills/persistent-research/SKILL.md": "CRLF",
    "skills/persistent-plan/SKILL.md": "CRLF",
    "skills/persistent-execute/SKILL.md": "CRLF",
    "skills/persistent-verify/SKILL.md": "CRLF",
    "skills/persistent-review/SKILL.md": "LF",
    "skills/persistent-retro/SKILL.md": "LF",
    "agents/pm-elicit.md": "CRLF",
    "agents/pm-research.md": "CRLF",
    "agents/pm-plan.md": "LF",
    "agents/pm-execute.md": "LF",
    "agents/pm-verify.md": "LF",
    "agents/pm-review.md": "CRLF",
    "agents/pm-retro.md": "LF",
    "SKILLS.md": "CRLF",
    "docs/skill-usage.md": "CRLF",
    "README.md": "LF",
    "CHANGELOG.md": "LF",
    "docs/index.html": "LF",
}


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def entry(eid, title, status="active", extra="", body="Body text."):
    return f"## {eid}: {title}\nstatus: {status}\nsource: run fixture, REQ-1, 2026-12-22\nlinks: none\n{extra}\n{body}\n"


def make_tree(base, rows_extra=""):
    write(base / "docs/lifecycle/index.md", "# Lifecycle\n- [plan](3-plan/index.md)\n")
    write(base / "docs/lifecycle/3-plan/requirements/login.md",
          "# Login\n\n" + entry("L-REQ-1", "Login with password")
          + "\n" + entry("L-REQ-2", "Session expires", status="superseded", extra="superseded-by: L-REQ-1\n"))
    write(base / "docs/lifecycle/3-plan/index.md",
          "# Plan index\n\n| ID | Title | Status | Link |\n| --- | --- | --- | --- |\n"
          "| L-REQ-1 | Login with password | active | [login](requirements/login.md) |\n"
          "| L-REQ-2 | Session expires | superseded | [login](requirements/login.md) |\n" + rows_extra)
    return base


def check_index(base):
    """Simulate the Verify index check. Returns a list of error strings."""
    errors = []
    seen = {}
    lc = base / "docs/lifecycle"
    for idx in sorted(lc.glob("*/index.md")):
        stage_ids = {}
        for topic in sorted(idx.parent.rglob("*.md")):
            if topic == idx:
                continue
            for m in re.finditer(r"^## (L-[A-Z]+-\d+): (.+)$", topic.read_text(encoding="utf-8"), re.M):
                eid, title = m.group(1), m.group(2).strip()
                status = re.search(r"^status: (\w+)", topic.read_text(encoding="utf-8")[m.end():], re.M).group(1)
                if eid in seen:
                    errors.append(f"duplicate ID {eid}")
                seen[eid] = (topic, title)
                stage_ids[eid] = (title, status)
        text = idx.read_text(encoding="utf-8")
        for link in re.findall(r"\]\(([^)#]+)", text):
            if not (idx.parent / link).is_file():
                errors.append(f"dead link {link}")
        rows = re.findall(r"^\| (L-[A-Z]+-\d+) \| ([^|]+) \| (\w+) \|", text, re.M)
        for eid, title, status in rows:
            if eid not in stage_ids:
                errors.append(f"row without entry {eid}")
            elif stage_ids[eid][0] != title.strip():
                errors.append(f"title mismatch {eid}")
            elif stage_ids[eid][1] != status:
                errors.append(f"status mismatch {eid}")
        row_ids = {r[0] for r in rows}
        for eid in stage_ids:
            if eid not in row_ids:
                errors.append(f"entry without row {eid}")
    for eid, (topic, _title) in seen.items():
        block = topic.read_text(encoding="utf-8")
        for m in re.finditer(r"^superseded-by: (L-[A-Z]+-\d+)$", block, re.M):
            if m.group(1) not in seen:
                errors.append(f"superseded target missing {m.group(1)}")
    return errors


def next_id(index_text, prefix):
    nums = [int(n) for n in re.findall(rf"\| {re.escape(prefix)}-(\d+) \|", index_text)]
    return f"{prefix}-{(max(nums) + 1) if nums else 1}"


def manifest(base):
    out = {}
    for p in sorted(base.rglob("*")):
        if p.is_file() and ".persistent-mode" not in p.parts:
            out[p.relative_to(base).as_posix()] = hashlib.sha256(p.read_bytes()).hexdigest()
    return out


def publish_errors(before, after, payload_paths):
    errors = []
    new_stage_index = any(p not in before for p in after if p in WRITE_SET and p != "docs/lifecycle/index.md")
    for path in before:
        if path not in after:
            errors.append(f"deleted {path}")
    for path, digest in after.items():
        if before.get(path) == digest:
            continue
        if not any(path == w or path.startswith(w) for w in WRITE_SET):
            errors.append(f"outside write set {path}")
        elif path not in payload_paths and not (path == "docs/lifecycle/index.md" and new_stage_index):
            errors.append(f"not payload-named {path}")
    return errors


def test_clean_fixture_passes_index_check(tmp_path):
    assert check_index(make_tree(tmp_path)) == []


def test_broken_row_fails_index_check(tmp_path):
    errors = check_index(make_tree(tmp_path, "| L-REQ-9 | Ghost | active | [x](requirements/login.md) |\n"))
    assert any("L-REQ-9" in e for e in errors)


def test_duplicate_id_fails(tmp_path):
    base = make_tree(tmp_path)
    write(base / "docs/lifecycle/3-plan/requirements/other.md", "# Other\n\n" + entry("L-REQ-1", "Copy"))
    assert any("duplicate" in e for e in check_index(base))


def test_allocation_never_reuses_retired_number(tmp_path):
    base = make_tree(tmp_path)
    text = (base / "docs/lifecycle/3-plan/index.md").read_text(encoding="utf-8")
    assert next_id(text, "L-REQ") == "L-REQ-3"
    assert next_id(text, "L-DEC") == "L-DEC-1"


def test_publish_outside_write_set_fails(tmp_path):
    base = make_tree(tmp_path)
    before = manifest(base)
    write(base / "docs/lifecycle/3-plan/requirements/login.md", "# Changed\n")
    after = manifest(base)
    errors = publish_errors(before, after, set())
    assert any("outside write set" in e for e in errors)


def test_publish_deletion_fails(tmp_path):
    base = make_tree(tmp_path)
    before = manifest(base)
    (base / "docs/lifecycle/6-review").mkdir(parents=True, exist_ok=True)
    (base / "docs/lifecycle/index.md").unlink()
    after = manifest(base)
    assert any("deleted" in e for e in publish_errors(before, after, set()))


def test_publish_payload_named_closeout_passes(tmp_path):
    base = make_tree(tmp_path)
    before = manifest(base)
    target = "docs/lifecycle/6-review/risks.md"
    write(base / target, "# Risks\n\n" + entry("L-KI-1", "Slow login"))
    after = manifest(base)
    assert publish_errors(before, after, {target}) == []


def test_edit_targets_keep_line_endings():
    for rel, want in EXPECTED_EOL.items():
        raw = (ROOT / rel).read_bytes()
        got = "CRLF" if b"\r\n" in raw else "LF"
        assert got == want, f"{rel}: {got} != {want}"
        assert raw.count(b"\r") == raw.count(b"\r\n"), f"{rel}: mixed endings"
        assert got == "LF" or raw.count(b"\n") == raw.count(b"\r\n"), f"{rel}: mixed endings"


def skill_text(rel):
    return (ROOT / rel).read_bytes().decode("utf-8")


def test_orchestrator_carries_lifecycle_section_and_fields():
    t = skill_text("skills/persistent-mode/SKILL.md")
    for s in (
        "## Lifecycle documents (opt-in)",
        "Route P",
        "Route R",
        "- lifecycle_published: none",
        "lifecycle_abandoned_by: <this slug>, <date>",
        "at most 3 stage indexes and at most 5 topic files",
        "strictly data",
        "writes no lifecycle fields",
        "never conclude disabled from the missing index alone",
    ):
        assert s in t, s
    assert t.count("## Lifecycle documents (opt-in)") == 1


def test_no_em_dash_in_skills():
    for p in sorted((ROOT / "skills").glob("*/SKILL.md")):
        assert chr(0x2014) not in p.read_bytes().decode("utf-8"), p


def test_orchestrator_closeout_rules():
    t = skill_text("skills/persistent-mode/SKILL.md")
    for s in (
        "close-out write set",
        "gate manifest per enabled baselined root",
        "gate-copies/",
        "DONE is set only after publish verification passes",
        "Retro restage on a BLOCKED gate",
        "never skips a gate by itself",
        "no lifecycle line",
    ):
        assert s in t, s
    assert "set `status = DONE` in `state.md` and exit loop." not in t
    assert "mark `status = DONE` (`accepted_known_issues: true`)" not in t
    for banned in ("restricted fingerprint is computed", "excluded from the fingerprint"):
        assert banned not in t


def test_proposing_stage_skills_state_only_their_duty():
    e = skill_text("skills/persistent-elicit/SKILL.md")
    r = skill_text("skills/persistent-research/SKILL.md")
    p = skill_text("skills/persistent-plan/SKILL.md")
    assert "Route R" in e and "writes no lifecycle file" in e
    assert "unexplained deviation" in r and "edits nothing" in r
    assert "lifecycle mapping table" in p and "keep their current columns" in p
    for t in (e, r, p):
        assert "Lifecycle documents section of `persistent-mode`" in t
        assert "close-out write set is exactly" not in t


def test_writing_stage_skills_state_only_their_duty():
    x = skill_text("skills/persistent-execute/SKILL.md")
    v = skill_text("skills/persistent-verify/SKILL.md")
    r = skill_text("skills/persistent-review/SKILL.md")
    t = skill_text("skills/persistent-retro/SKILL.md")
    assert "sole writer" in x and "same edit" in x and "lifecycle deferred: run" in x
    assert "index check" in v and "writes nothing under `docs/lifecycle/`" in v
    assert "cross-stage trace" in r and "same severity scheme as code" in r
    assert "## Lifecycle close-out" in t and "not new authorship" in t
    for s in (x, v, r, t):
        assert "Lifecycle documents section of `persistent-mode`" in s


def test_agent_mirrors_carry_one_lifecycle_line():
    for a in ("pm-elicit", "pm-research", "pm-plan", "pm-execute", "pm-verify", "pm-review", "pm-retro"):
        t = skill_text(f"agents/{a}.md")
        assert t.count("Lifecycle (enabled runs only):") == 1, a
        assert "Lifecycle documents section of `persistent-mode`" in t, a


def test_every_finish_done_option_publishes_first():
    t = skill_text("skills/persistent-mode/SKILL.md")
    lines = [l for l in t.splitlines() if "improvement_status" in l and "Finish DONE" in l]
    assert len(lines) == 3
    for l in lines:
        assert "counts as a terminal gate decision" in l, l[:80]


def test_closeout_edge_rules():
    t = skill_text("skills/persistent-mode/SKILL.md")
    for s in (
        "run the lifecycle Phase 0 checks",
        "Coverage and strategy files carry no ID",
        "-after.txt",
        "absent.txt",
        "`Accept self-reviewed result as DONE` or `Finish DONE`",
        "before the first publish write",
        "Deferral covers the whole run",
        "reports failure to enable",
        "write the top index line only where a close-out stage index is new",
        "lifecycle: taken over by run <slug>",
    ):
        assert s in t, s
    assert "names its root" in skill_text("skills/persistent-retro/SKILL.md")


def test_publish_new_stage_index_may_add_top_index_line(tmp_path):
    base = make_tree(tmp_path)
    before = manifest(base)
    risks, index = "docs/lifecycle/6-review/risks.md", "docs/lifecycle/6-review/index.md"
    write(base / risks, "# Risks\n\n" + entry("L-KI-1", "Slow login"))
    write(base / index, "# Review index\n\n| L-KI-1 | Slow login | active | [risks](risks.md) |\n")
    write(base / "docs/lifecycle/index.md", "# Lifecycle\n- [plan](3-plan/index.md)\n- [review](6-review/index.md)\n")
    assert publish_errors(before, manifest(base), {risks, index}) == []


def test_publish_top_index_change_without_new_stage_index_fails(tmp_path):
    base = make_tree(tmp_path)
    before = manifest(base)
    write(base / "docs/lifecycle/index.md", "# Changed\n")
    assert publish_errors(before, manifest(base), set()) == ["not payload-named docs/lifecycle/index.md"]


def test_dead_link_and_status_mismatch_fail_index_check(tmp_path):
    base = make_tree(tmp_path)
    idx = base / "docs/lifecycle/3-plan/index.md"
    text = idx.read_text(encoding="utf-8")
    write(idx, text.replace("| active | [login](requirements/login.md)", "| retired | [login](requirements/gone.md)"))
    errors = check_index(base)
    assert "status mismatch L-REQ-1" in errors
    assert "dead link requirements/gone.md" in errors


def test_coverage_row_without_id_passes_index_check(tmp_path):
    base = make_tree(tmp_path)
    write(base / "docs/lifecycle/5-verify/coverage/login.md", "# Login coverage\n")
    write(base / "docs/lifecycle/5-verify/index.md",
          "# Verify index\n\n| - | Login coverage | active | [login](coverage/login.md#login-coverage) |\n")
    assert check_index(base) == []


def test_trial_run_rules():
    t = skill_text("skills/persistent-mode/SKILL.md")
    phase0 = [l for l in t.splitlines() if "run the lifecycle Phase 0 checks" in l]
    assert len(phase0) == 1 and "open no other file under `docs/lifecycle/`" in phase0[0]
    for s in (
        "do not count toward the cap",
        "re-reads its own `state.md` before each lifecycle write and before publish step 1",
        "replaces the value of `lifecycle_abandoned_by`",
        "the taken-over line wins",
        "whatever `next_stage` says",
        "whether the answer comes at once or on resume",
    ):
        assert s in t, s
    r = skill_text("skills/persistent-research/SKILL.md")
    assert "never by listing, searching or printing the whole folder" in r
    assert "left open by user decision" in r


def test_every_done_option_names_the_publish_steps():
    lines = skill_text("skills/persistent-mode/SKILL.md").splitlines()
    for key in ("2. `Accept known issues`:", "(2) `Accept self-reviewed result as DONE`", "- If `improvement_status == saturated`:"):
        hit = [l for l in lines if key in l]
        assert len(hit) == 1 and "close-out publish steps" in hit[0], key


def test_publish_and_writer_rules_stay_in_the_text():
    t = skill_text("skills/persistent-mode/SKILL.md")
    for s in (
        "(4) capture the second manifest", "(5) compare gate copies", "(6) re-run the index check",
        "Publish failure handling:", "`lifecycle_published` transitions.", "gains no exclusion of any kind",
        "Writer table.", "Single writer per root.", "never writes under `docs/project/`",
        "where `round >= max_rounds` the cap gate applies first",
        "sets `lifecycle_published: deferred` at that moment",
        "IDs and bodies unchanged",
        "`lifecycle: not enabled (<reason>)`",
        "the status line decides",
    ):
        assert s in t, s
    assert "re-entry needed: <reason>" in skill_text("skills/persistent-retro/SKILL.md")
    for stage in ("execute", "retro"):
        assert "secret" in skill_text(f"skills/persistent-{stage}/SKILL.md"), stage


def test_publish_guards_are_pinned_word_for_word():
    t = skill_text("skills/persistent-mode/SKILL.md")
    for s in (
        "(4) capture the second manifest per enabled root and fail publish on any added or changed path outside the close-out write set, any added or changed path not named in the payload (the stage index of a payload entry, and the top index where step 3 added its line, count as named), or any deleted path;",
        "(5) compare gate copies so entries and index rows outside the payload are byte-equal and payload entries match their staged bodies and named fields;",
        "The close-out write set is exactly: `docs/lifecycle/5-verify/coverage/*.md`, `docs/lifecycle/6-review/*.md`, `docs/lifecycle/7-retro/*.md`, `docs/lifecycle/5-verify/index.md`, `docs/lifecycle/6-review/index.md`, `docs/lifecycle/7-retro/index.md`, and `docs/lifecycle/index.md` only where the publish creates one of those three stage indexes for the first time",
        "No other value may appear in skill text, `state",
    ):
        assert s in t, s
