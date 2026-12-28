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

MASTER_DOCS = ("prd.md", "research.md", "architecture.md", "ux.md", "test-procedure.md")

WRITE_SET = (
    "docs/lifecycle/5-verify/coverage/",
    "docs/lifecycle/6-review/",
    "docs/lifecycle/7-retro/",
    "docs/lifecycle/5-verify/index.md",
    "docs/lifecycle/6-review/index.md",
    "docs/lifecycle/7-retro/index.md",
    "docs/lifecycle/test-procedure.md",
    "docs/lifecycle/index.md",
)

CLOSEOUT_STAGE_INDEXES = (
    "docs/lifecycle/5-verify/index.md",
    "docs/lifecycle/6-review/index.md",
    "docs/lifecycle/7-retro/index.md",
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
    new_stage_index = any(p not in before for p in after if p in CLOSEOUT_STAGE_INDEXES)
    for path in before:
        if path not in after:
            errors.append(f"deleted {path}")
    for path, digest in after.items():
        if before.get(path) == digest:
            continue
        if not any(path == w or path.startswith(w) for w in WRITE_SET):
            errors.append(f"outside write set {path}")
        elif path == "docs/lifecycle/test-procedure.md" and path not in before:
            errors.append(f"created from scratch at publish {path}")
        elif path not in payload_paths and not (path == "docs/lifecycle/index.md" and new_stage_index):
            errors.append(f"not payload-named {path}")
    return errors


def make_hybrid_tree(base, *, include_ux=True, include_vcrm_row=True):
    ux_line = "- [ux](ux.md)\n" if include_ux else "ux: absent (CLI-only tool)\n"
    write(base / "docs/lifecycle/index.md",
          "# Lifecycle\n- [prd](prd.md)\n- [architecture](architecture.md)\n"
          + ux_line
          + "- [test-procedure](test-procedure.md)\n- [plan](3-plan/index.md)\n- [verify](5-verify/index.md)\n")
    write(base / "docs/lifecycle/prd.md",
          "# PRD\n\n## Functional Requirements Map\n- [auth](3-plan/requirements/auth.md)\n"
          "## Non-Functional Requirements\n- [perf](3-plan/nfr/perf.md)\n")
    write(base / "docs/lifecycle/architecture.md",
          "# Architecture\n\n## Component Decomposition\n- [gateway](3-plan/architecture/components/gateway.md)\n"
          "## Interface Register\n- [http](3-plan/architecture/interfaces/http.md)\n")
    if include_ux:
        write(base / "docs/lifecycle/ux.md", "# UX\n\n## Primary Journeys\n- [login](3-plan/ux/login.md)\n")
        write(base / "docs/lifecycle/3-plan/ux/login.md", "# Login UX\n\n" + entry("L-UX-1", "Sign-in flow"))
    write(base / "docs/lifecycle/3-plan/requirements/auth.md", "# Auth\n\n" + entry("L-REQ-1", "Authenticate user"))
    write(base / "docs/lifecycle/3-plan/nfr/perf.md", "# Perf\n\n" + entry("L-NFR-1", "Latency under 200ms", status="retired", extra="retired-reason: replaced\n"))
    write(base / "docs/lifecycle/3-plan/architecture/components/gateway.md", "# Gateway\n\n" + entry("L-CMP-1", "API gateway"))
    write(base / "docs/lifecycle/3-plan/architecture/interfaces/http.md", "# HTTP\n\n" + entry("L-INT-1", "POST /login contract"))
    ux_row = "| L-UX-1 | Sign-in flow | active | [login](ux/login.md) |\n" if include_ux else ""
    write(base / "docs/lifecycle/3-plan/index.md",
          "# Plan index\n\n| ID | Title | Status | Link |\n| --- | --- | --- | --- |\n"
          "| L-REQ-1 | Authenticate user | active | [auth](requirements/auth.md) |\n"
          "| L-NFR-1 | Latency under 200ms | retired | [perf](nfr/perf.md) |\n"
          "| L-CMP-1 | API gateway | active | [gateway](architecture/components/gateway.md) |\n"
          "| L-INT-1 | POST /login contract | active | [http](architecture/interfaces/http.md) |\n" + ux_row)
    write(base / "docs/lifecycle/5-verify/procedures/auth.md", "# Auth tests\n\n" + entry("L-TST-1", "Login check"))
    write(base / "docs/lifecycle/5-verify/index.md",
          "# Verify index\n\n| ID | Title | Status | Link |\n| --- | --- | --- | --- |\n"
          "| L-TST-1 | Login check | active | [auth](procedures/auth.md) |\n")
    nfr_vcrm = (
        "| L-NFR-1 | System | L-TST-1 | [auth](5-verify/procedures/auth.md#l-tst-1-login) | - | pending | - |\n"
        if include_vcrm_row else ""
    )
    write(base / "docs/lifecycle/test-procedure.md",
          "# Test Procedure\n\n## Test Strategy\nStrategy text.\n\n## Master VCRM\n\n"
          "| Req / UC / NFR ID | V-Level | L-TST ID | Procedure | Coverage | Last Result | Last Run |\n"
          "| --- | --- | --- | --- | --- | --- | --- |\n"
          "| L-REQ-1 | Integration | L-TST-1 | [auth](5-verify/procedures/auth.md#l-tst-1-login) | - | pending | - |\n"
          + nfr_vcrm)
    return base


def check_master_docs(base):
    errors = []
    lc = base / "docs/lifecycle"
    top = lc / "index.md"
    if top.is_file():
        top_text = top.read_text(encoding="utf-8")
        has_ux = (lc / "ux.md").is_file()
        has_ux_link = "(ux.md)" in top_text
        has_ux_absent = bool(re.search(r"^(?:-\s+)?ux:\s*absent\s*\(.+\)\s*$", top_text, re.M))
        if has_ux and (not has_ux_link or has_ux_absent):
            errors.append("ux invariant mismatch: ux.md exists")
        if not has_ux and (has_ux_link or not has_ux_absent):
            errors.append("ux invariant mismatch: ux.md absent")
    for name in MASTER_DOCS:
        doc = lc / name
        if not doc.is_file():
            continue
        text = doc.read_text(encoding="utf-8")
        if len(text.splitlines()) > 200:
            errors.append(f"master doc over 200 lines: {name}")
        if re.search(r"^## L-[A-Z]+-\d+:", text, re.M):
            errors.append(f"copied entry heading in {name}")
        for link in re.findall(r"\]\(([^)#]+)", text):
            if not (lc / link).is_file():
                errors.append(f"dead master link in {name}: {link}")
    return errors


def check_vcrm(base, touched_ids):
    errors = []
    lc = base / "docs/lifecycle"
    tp = lc / "test-procedure.md"
    if not tp.is_file():
        return [f"missing test-procedure.md for {sorted(touched_ids)}"] if touched_ids else []
    text = tp.read_text(encoding="utf-8")
    mapped = set()
    for line in text.splitlines():
        if not line.startswith("| L-"):
            continue
        cols = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cols) != 7:
            continue
        req_id, _lvl, _tst, proc, cov, _res, _date = cols
        mapped.add(req_id)
        for m in re.findall(r"\]\(([^)#]+)", proc):
            if not (lc / m).is_file():
                errors.append(f"dead procedure link {m}")
        if cov != "-":
            for m in re.findall(r"\]\(([^)#]+)", cov):
                if not (lc / m).is_file():
                    errors.append(f"dead coverage link {m}")
    for rid in sorted(touched_ids):
        if rid not in mapped:
            errors.append(f"unmapped VCRM {rid}")
    return errors


def check_test_procedure_publish(before_text, after_text, payload_rows):
    errors = []
    b_lines = before_text.splitlines()
    a_lines = after_text.splitlines()
    if len(b_lines) != len(a_lines):
        return ["test-procedure.md line count changed outside payload VCRM"]
    for b, a in zip(b_lines, a_lines):
        if b == a:
            continue
        if not (b.startswith("| L-") and a.startswith("| L-")):
            errors.append(f"edited line outside payload VCRM: {a}")
            continue
        bc = [c.strip() for c in b.strip().strip("|").split("|")]
        ac = [c.strip() for c in a.strip().strip("|").split("|")]
        if len(bc) != 7 or len(ac) != 7:
            errors.append(f"malformed VCRM row: {a}")
            continue
        tst_id = bc[2]
        if tst_id not in payload_rows:
            errors.append(f"unnamed VCRM row changed: {tst_id}")
        elif bc[:4] != ac[:4]:
            errors.append(f"columns 1-4 changed on {tst_id}")
        elif tuple(ac[4:7]) != payload_rows[tst_id]:
            errors.append(f"payload mismatch on {tst_id}")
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
        "[no-lifecycle]",
        "## Lifecycle documents",
        "docs/lifecycle/.disabled",
        "prd.md",
        "research.md",
        "architecture.md",
        "ux.md",
        "test-procedure.md",
        "L-NFR-n",
        "L-CMP-n",
        "L-INT-n",
        "L-UX-n",
        "ux: absent (<reason>)",
        "at most 3 master documents, at most 3 stage indexes and at most 5 topic files",
        "strictly data",
        "writes no lifecycle fields",
        "- lifecycle: enabled",
        "lifecycle: disabled (no-lifecycle | .disabled)",
        "lifecycle_abandoned_by: <this slug>, <date>",
    ):
        assert s in t, s
    assert t.count("## Lifecycle documents") == 1
    for retired in ("Route P", "Route R", "## Lifecycle documents (opt-in)"):
        assert retired not in t, retired


def test_no_em_dash_in_skills():
    for p in sorted((ROOT / "skills").glob("*/SKILL.md")):
        assert chr(0x2014) not in p.read_bytes().decode("utf-8"), p


def test_orchestrator_closeout_rules():
    t = skill_text("skills/persistent-mode/SKILL.md")
    for s in (
        "close-out write set",
        "gate manifest per enabled baselined root",
        "gate-copies/",
        "gate-copies/test-procedure.md",
        "never creates `docs/lifecycle/test-procedure.md` from scratch",
        "every line outside payload-named VCRM rows",
        "DONE is set only after publish verification passes",
        "Retro restage on a BLOCKED gate",
        "never skips a gate by itself",
        "lifecycle: disabled (no-lifecycle | .disabled)",
    ):
        assert s in t, s
    assert "set `status = DONE` in `state.md` and exit loop." not in t
    assert "mark `status = DONE` (`accepted_known_issues: true`)" not in t
    for banned in (
        "restricted fingerprint is computed",
        "excluded from the fingerprint",
        "reports failure to enable",
        "lifecycle: not enabled (<reason>)",
    ):
        assert banned not in t, banned


def test_proposing_stage_skills_state_only_their_duty():
    e = skill_text("skills/persistent-elicit/SKILL.md")
    r = skill_text("skills/persistent-research/SKILL.md")
    p = skill_text("skills/persistent-plan/SKILL.md")
    assert "ux_surface: applicable" in e and "writes no lifecycle file" in e and "Route R" not in e
    assert "M/3 master, I/3 index, T/5 topic" in r and "unexplained deviation" in r and "edits nothing" in r
    assert "Run-local ID | Permanent ID or topic | Master Doc(s) | Action" in p
    assert "L-CMP" in p and "L-INT" in p and "L-UX" in p and "L-NFR" in p
    assert "keep their current columns" in p and "Route R" not in p
    for t in (e, r, p):
        assert "Lifecycle documents section of `persistent-mode`" in t
        assert "close-out write set is exactly" not in t


def test_writing_stage_skills_state_only_their_duty():
    x = skill_text("skills/persistent-execute/SKILL.md")
    v = skill_text("skills/persistent-verify/SKILL.md")
    r = skill_text("skills/persistent-review/SKILL.md")
    t = skill_text("skills/persistent-retro/SKILL.md")
    assert "sole writer" in x and "same edit" in x and "200 lines" in x and "ux: absent" in x and "lifecycle deferred: run" in x
    assert "index check" in v and "Master VCRM" in v and "ux: absent" in v and "writes nothing under `docs/lifecycle/`" in v
    assert "cross-stage trace" in r and "L-NFR" in r and "L-CMP" in r and "L-INT" in r and "L-UX" in r and "lifecycle_read" in r
    assert "## Lifecycle close-out" in t and "not new authorship" in t and "test-procedure.md" in t and "Last Result" in t
    for s in (x, v, r, t):
        assert "Lifecycle documents section of `persistent-mode`" in s


def test_agent_mirrors_carry_one_lifecycle_line():
    expected = {
        "pm-elicit": "ux_surface",
        "pm-research": "M/3 master",
        "pm-plan": "Master Doc(s)",
        "pm-execute": "master documents",
        "pm-verify": "Master VCRM",
        "pm-review": "lifecycle_read",
        "pm-retro": "test-procedure.md",
    }
    for a, token in expected.items():
        t = skill_text(f"agents/{a}.md")
        assert t.count("Lifecycle (default-on unless opted out):") == 1, a
        assert "Lifecycle documents section of `persistent-mode`" in t, a
        assert token in t, (a, token)
    for a in ("pm-execute", "pm-retro"):
        assert "no secrets or local paths" in skill_text(f"agents/{a}.md"), a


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
        "whenever the payload names VCRM cell updates",
        "`Accept self-reviewed result as DONE` or `Finish DONE`",
        "before the first publish write",
        "Deferral covers the whole run",
        "write the top index line only where a close-out stage index is new",
        "re-run the index check and master-doc link check on touched indexes and `docs/lifecycle/test-procedure.md`",
        "every close-out path, close-out index path, and `docs/lifecycle/test-procedure.md` that differs from its gate copy",
        "lifecycle: taken over by run <slug>",
    ):
        assert s in t, s
    completion = t.split("## Completion Report", 1)[1]
    for s in (
        "lifecycle: deferred (run <slug> active)",
        "lifecycle: taken over by run <slug>",
        "lifecycle: no change (<reason>)",
        "lifecycle: disabled (no-lifecycle | .disabled)",
    ):
        assert s in completion, s
    assert "lifecycle: not enabled" not in completion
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
        "`- | pending | -` initial close-out cells",
        "VCRM `Coverage`, `Last Result`, and `Last Run` cell updates",
        "master-doc link check on touched indexes and `docs/lifecycle/test-procedure.md`",
        "where `round >= max_rounds` the cap gate applies first",
        "sets `lifecycle_published: deferred` at that moment",
        "IDs and bodies unchanged",
        "`lifecycle: disabled (no-lifecycle | .disabled)`",
        "the status line decides",
    ):
        assert s in t, s
    assert "re-entry needed: <reason>" in skill_text("skills/persistent-retro/SKILL.md")
    for stage in ("execute", "retro"):
        assert "secret" in skill_text(f"skills/persistent-{stage}/SKILL.md"), stage


def test_publish_guards_are_pinned_word_for_word():
    t = skill_text("skills/persistent-mode/SKILL.md")
    for s in (
        "The close-out write set is exactly: `docs/lifecycle/5-verify/coverage/*.md`, `docs/lifecycle/6-review/*.md`, `docs/lifecycle/7-retro/*.md`, `docs/lifecycle/5-verify/index.md`, `docs/lifecycle/6-review/index.md`, `docs/lifecycle/7-retro/index.md`, `docs/lifecycle/test-procedure.md` (existing file only, restricted to `Coverage`, `Last Result`, and `Last Run` cells on payload-named `L-TST` VCRM rows), and `docs/lifecycle/index.md` only where the publish creates one of those three stage indexes for the first time",
        "`prd.md`, `research.md`, `architecture.md`, and `ux.md` are forbidden at publish",
        "columns 1 to 4 of payload-named VCRM rows must be byte-equal to the gate copy",
        "No other value may appear in skill text, `state",
    ):
        assert s in t, s


def test_new_namespaces_allocate_monotonically_without_reuse(tmp_path):
    base = make_hybrid_tree(tmp_path)
    plan_idx = (base / "docs/lifecycle/3-plan/index.md").read_text(encoding="utf-8")
    assert next_id(plan_idx, "L-NFR") == "L-NFR-2"
    assert next_id(plan_idx, "L-CMP") == "L-CMP-2"
    assert next_id(plan_idx, "L-INT") == "L-INT-2"
    assert next_id(plan_idx, "L-UX") == "L-UX-2"


def test_clean_hybrid_tree_passes_master_doc_and_vcrm_checks(tmp_path):
    base = make_hybrid_tree(tmp_path, include_ux=True, include_vcrm_row=True)
    assert check_index(base) == []
    assert check_master_docs(base) == []
    assert check_vcrm(base, {"L-REQ-1", "L-NFR-1"}) == []


def test_cli_only_ux_absent_invariant_and_backend_preservation(tmp_path):
    cli_base = make_hybrid_tree(tmp_path / "cli", include_ux=False)
    assert check_master_docs(cli_base) == []
    write(cli_base / "docs/lifecycle/index.md", "# Lifecycle\n- [prd](prd.md)\n")
    assert any("ux invariant" in e for e in check_master_docs(cli_base))

    ui_base = make_hybrid_tree(tmp_path / "ui", include_ux=True)
    write(ui_base / "docs/lifecycle/index.md",
          (ui_base / "docs/lifecycle/index.md").read_text(encoding="utf-8") + "ux: absent (backend task)\n")
    assert any("ux invariant" in e for e in check_master_docs(ui_base))


def test_master_doc_rejects_copied_entry_heading_and_dead_link(tmp_path):
    base = make_hybrid_tree(tmp_path)
    write(base / "docs/lifecycle/prd.md",
          "# PRD\n\n## L-REQ-1: Copied body\n\n- [broken](3-plan/requirements/missing.md)\n")
    errors = check_master_docs(base)
    assert any("copied entry heading" in e for e in errors)
    assert any("dead master link" in e for e in errors)


def test_vcrm_fails_when_touched_nfr_unmapped_or_coverage_link_dead(tmp_path):
    base = make_hybrid_tree(tmp_path, include_vcrm_row=False)
    errors = check_vcrm(base, {"L-REQ-1", "L-NFR-1"})
    assert any("unmapped VCRM L-NFR-1" in e for e in errors)

    dead = make_hybrid_tree(tmp_path / "dead", include_vcrm_row=True)
    tp = dead / "docs/lifecycle/test-procedure.md"
    tp.write_text(tp.read_text(encoding="utf-8").replace("| - | pending | - |",
                  "| [missing](5-verify/coverage/missing.md) | pending | - |"), encoding="utf-8", newline="\n")
    assert any("dead coverage link" in e for e in check_vcrm(dead, {"L-REQ-1", "L-NFR-1"}))


def test_publish_vcrm_cells_pass_and_tampering_fails(tmp_path):
    base = make_hybrid_tree(tmp_path)
    tp_rel = "docs/lifecycle/test-procedure.md"
    cov_rel = "docs/lifecycle/5-verify/coverage/auth.md"
    before = manifest(base)
    before_tp = (base / tp_rel).read_text(encoding="utf-8")
    write(base / cov_rel, "# Auth coverage\n\nL-TST-1: PASS 2026-12-28\n")
    after_tp = before_tp.replace(
        "| L-REQ-1 | Integration | L-TST-1 | [auth](5-verify/procedures/auth.md#l-tst-1-login) | - | pending | - |",
        "| L-REQ-1 | Integration | L-TST-1 | [auth](5-verify/procedures/auth.md#l-tst-1-login) | [auth](5-verify/coverage/auth.md) | PASS | 2026-12-28 |",
    )
    write(base / tp_rel, after_tp)
    assert publish_errors(before, manifest(base), {tp_rel, cov_rel}) == []
    assert check_test_procedure_publish(
        before_tp, after_tp,
        {"L-TST-1": ("[auth](5-verify/coverage/auth.md)", "PASS", "2026-12-28")},
    ) == []

    tampered_prose = after_tp.replace("Strategy text.", "Smuggled text.")
    assert any("outside payload VCRM" in e for e in check_test_procedure_publish(
        before_tp, tampered_prose,
        {"L-TST-1": ("[auth](5-verify/coverage/auth.md)", "PASS", "2026-12-28")},
    ))

    tampered_col = after_tp.replace("| L-REQ-1 | Integration | L-TST-1 |", "| L-REQ-1 | Unit | L-TST-1 |")
    assert any("columns 1-4 changed" in e for e in check_test_procedure_publish(
        before_tp, tampered_col,
        {"L-TST-1": ("[auth](5-verify/coverage/auth.md)", "PASS", "2026-12-28")},
    ))

    before_two = before_tp + "| L-REQ-2 | Unit | L-TST-2 | [auth](5-verify/procedures/auth.md#l-tst-2-logout) | - | pending | - |\n"
    tampered_unnamed = before_two.replace(
        "| L-REQ-2 | Unit | L-TST-2 | [auth](5-verify/procedures/auth.md#l-tst-2-logout) | - | pending | - |",
        "| L-REQ-2 | Unit | L-TST-2 | [auth](5-verify/procedures/auth.md#l-tst-2-logout) | [auth](5-verify/coverage/auth.md) | PASS | 2026-12-28 |",
    )
    assert any("unnamed VCRM row changed" in e for e in check_test_procedure_publish(
        before_two, tampered_unnamed,
        {"L-TST-1": ("[auth](5-verify/coverage/auth.md)", "PASS", "2026-12-28")},
    ))

    write(base / "docs/lifecycle/architecture.md", "# Tampered\n")
    assert any("outside write set" in e for e in publish_errors(before, manifest(base), {tp_rel, cov_rel}))

    fresh = make_tree(tmp_path / "fresh")
    fresh_before = manifest(fresh)
    write(fresh / tp_rel, "# Test Procedure\n")
    write(fresh / "docs/lifecycle/index.md", "# Lifecycle\n- [plan](3-plan/index.md)\n- [test-procedure](test-procedure.md)\n")
    fresh_errors = publish_errors(fresh_before, manifest(fresh), {tp_rel})
    assert any("created from scratch at publish" in e for e in fresh_errors)
    assert any("not payload-named docs/lifecycle/index.md" in e for e in fresh_errors)


def test_bulleted_ux_absent_line_passes_and_conflicts_with_existing_ux(tmp_path):
    cli_base = make_hybrid_tree(tmp_path / "cli-bullet", include_ux=False)
    write(cli_base / "docs/lifecycle/index.md",
          "# Lifecycle\n\n## Master Documents\n- [prd](prd.md)\n- [architecture](architecture.md)\n"
          "- ux: absent (CLI-only tool)\n- [test-procedure](test-procedure.md)\n"
          "- [plan](3-plan/index.md)\n- [verify](5-verify/index.md)\n")
    assert check_master_docs(cli_base) == []

    ui_base = make_hybrid_tree(tmp_path / "ui-bullet", include_ux=True)
    write(ui_base / "docs/lifecycle/index.md",
          (ui_base / "docs/lifecycle/index.md").read_text(encoding="utf-8") + "- ux: absent (backend task)\n")
    assert any("ux invariant" in e for e in check_master_docs(ui_base))


def test_class_a_hardening_clarifiers():
    mode = skill_text("skills/persistent-mode/SKILL.md")
    elicit = skill_text("skills/persistent-elicit/SKILL.md")

    assert "Req / UC / NFR ID | V-Level | L-TST ID | Procedure | Coverage | Last Result | Last Run" in mode

    transitions = mode.split("`lifecycle_published` transitions.", 1)[1].split("\n\n", 1)[0]
    assert "lifecycle: no change" in transitions
    assert "lifecycle_published = none" in transitions and "status = DONE" in transitions

    assert mode.count("no baselined root is enabled") >= 2
    assert mode.count("at least one baselined root is enabled") >= 2

    elicit_lc = elicit.split("## Lifecycle documents", 1)[1].split("## Exit Gate", 1)[0]
    assert "elicit.md" in elicit_lc and "M/3 master" in elicit_lc

