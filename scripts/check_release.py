# Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE.
# SPDX-License-Identifier: MPL-2.0
"""Release gate (RR-B-15 / RR-S): required files, forbidden paths, forbidden
content, git log hygiene, encoding/BOM, headers, local paths, version parity,
and SKILLS.md parity."""
import json
import pathlib
import re
import subprocess
import sys

fails: list[str] = []

EXPECTED_SKILLS = [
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
EXPECTED_AGENTS = [
    "pm-elicit",
    "pm-evolve",
    "pm-execute",
    "pm-plan",
    "pm-research",
    "pm-retro",
    "pm-review",
    "pm-verify",
]
EXPECTED_REFERENCES = [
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
SKILLS = sorted(p.parent.name for p in pathlib.Path("skills").glob("*/SKILL.md"))
if SKILLS != EXPECTED_SKILLS:
    fails.append(f"skill set mismatch: got {SKILLS}, expected {EXPECTED_SKILLS}")
AGENT_FILES = sorted(str(p).replace("\\", "/") for p in pathlib.Path("agents").rglob("*") if not p.is_dir())
EXPECTED_AGENT_FILES = [f"agents/{a}.md" for a in EXPECTED_AGENTS]
if AGENT_FILES != EXPECTED_AGENT_FILES:
    fails.append(f"agent set mismatch: got {AGENT_FILES}, expected {EXPECTED_AGENT_FILES}")
REF_FILES = sorted(str(p).replace("\\", "/") for p in pathlib.Path("skills").glob("*/references/*.md"))
if REF_FILES != EXPECTED_REFERENCES:
    fails.append(f"reference set mismatch: got {REF_FILES}, expected {EXPECTED_REFERENCES}")

REQUIRED = [
    "LICENSE", "COPYRIGHT", "NOTICE", "TRADEMARKS.md", "README.md", "CHANGELOG.md",
    "RELEASE-INFO.txt", "CITATION.cff", "SECURITY.md", "SKILLS.md",
    "CONTRIBUTING.md", "CODE_OF_CONDUCT.md", ".gitignore",
    "install.py", "install.sh", "install.ps1",
    "scripts/check_release.py",
    ".ael/kcl.mod", ".ael/system.k", ".ael/ael.pins", ".ael/.gitignore",
    "docs/guide.md", "docs/skill-usage.md", "docs/other-agents.md", "docs/DISTRIBUTION.md",
    "docs/index.html",
    ".claude-plugin/marketplace.json", ".claude-plugin/plugin.json",
    ".cursor-plugin/marketplace.json", ".cursor-plugin/plugin.json",
    ".agents/plugins/marketplace.json", "gemini-extension.json",
    ".github/ISSUE_TEMPLATE/bug_report.yml",
    ".github/ISSUE_TEMPLATE/improvement.yml",
    ".github/ISSUE_TEMPLATE/config.yml",
    ".github/pull_request_template.md",
    ".github/workflows/validate.yml",
] + [f"skills/{s}/SKILL.md" for s in EXPECTED_SKILLS] + [f"agents/{a}.md" for a in EXPECTED_AGENTS] + EXPECTED_REFERENCES

for f in REQUIRED:
    if not pathlib.Path(f).is_file():
        fails.append(f"required file missing: {f}")

tracked = [
    p for p in subprocess.run(
        ["git", "-c", "core.quotePath=false", "ls-files", "-z"],
        capture_output=True, check=True,
    ).stdout.decode("utf-8", errors="surrogateescape").split("\0") if p
]
for rec in subprocess.run(
    ["git", "-c", "core.quotePath=false", "ls-files", "-s", "-z"],
    capture_output=True, check=True,
).stdout.decode("utf-8", errors="surrogateescape").split("\0"):
    if not rec:
        continue
    mode = rec.split(" ", 1)[0]
    if mode not in ("100644", "100755"):
        fails.append(f"non-regular git mode {mode} forbidden: {rec.split(chr(9), 1)[-1]}")
ignored_tracked = [
    p for p in subprocess.run(
        ["git", "-c", "core.quotePath=false", "ls-files", "-i", "-c", "--exclude-standard", "-z"],
        capture_output=True, check=True,
    ).stdout.decode("utf-8", errors="surrogateescape").split("\0") if p
]
for f in ignored_tracked:
    fails.append(f"gitignored file tracked: {f}")
tracked_agents = sorted(f for f in tracked if f.startswith("agents/"))
if tracked_agents != EXPECTED_AGENT_FILES:
    fails.append(f"tracked agent set mismatch: got {tracked_agents}, expected {EXPECTED_AGENT_FILES}")
tracked_refs = sorted(f for f in tracked if "/references/" in f and f.startswith("skills/"))
if tracked_refs != EXPECTED_REFERENCES:
    fails.append(f"tracked reference set mismatch: got {tracked_refs}, expected {EXPECTED_REFERENCES}")

FORBIDDEN_PARTS = {"__pycache__", ".venv", ".worktrees", ".pytest_cache", ".ruff_cache"}
NEVER_TRACK = (
    ".zcode/",
    ".superpowers/",
    "docs/superpowers/",
    "brainstorms/",
    ".persistent-mode/",
    ".playwright-mcp/",
)
for f in tracked:
    parts = pathlib.Path(f).parts
    is_secret_env = any(
        p == ".env"
        or (p.endswith(".env") and p not in (".env.example", ".env.sample"))
        or (p.startswith(".env.") and p not in (".env.example", ".env.sample"))
        for p in parts
    )
    if any(p in FORBIDDEN_PARTS for p in parts) or is_secret_env or f.endswith(".bak"):
        fails.append(f"forbidden tracked path: {f}")
    if f.startswith(NEVER_TRACK):
        fails.append(f"internal artifact tracked (RR-B-37): {f}")
    if f.startswith(".ael/.gen/"):
        fails.append(f"generated AEL artifact tracked: {f}")

_gi = pathlib.Path(".gitignore")
_gi_lines = (
    {ln.strip() for ln in _gi.read_text(encoding="utf-8").splitlines() if not ln.lstrip().startswith("#")}
    if _gi.is_file()
    else set()
)
for rule in (*NEVER_TRACK, ".env*", "!.env.example", "!.env.sample"):
    if rule not in _gi_lines:
        fails.append(f".gitignore missing rule: {rule}")

RX_PRIV_KEY = re.compile("BEGIN [A-Z ]*PRI" + "VATE KEY")
RX_SECRETS = re.compile(
    "|".join([
        "gh" + r"p_[A-Za-z0-9]{20,}",
        "github" + r"_pat_[A-Za-z0-9_]{20,}",
        r"(?<![A-Za-z0-9])" + "sk" + r"-(?:proj-|ant-|live-)?[A-Za-z0-9_-]{20,}",
        "AK" + r"IA[0-9A-Z]{16}",
        "xo" + r"x[baprs]-[A-Za-z0-9-]{10,}",
    ])
)
RX_CONFID = re.compile("CONFI" + r"DENTIAL\s+[-\u2014]\s+Not for external distribution")
RX_TOOLS = re.compile(
    r"\b(?:"
    + "|".join([
        "9router-web-" + "search",
        "9router-web-" + "fetch",
        "sdd-executor-" + "standard",
        "ivl-" + "behavior",
        "rrl-" + "defect",
        "rrl-" + "guard",
        "subagent-driven-" + "development",
    ])
    + r")\b"
)
LOCAL_PATHS = [
    re.compile(r"[A-Za-z]:\\+Users\\+[^\\\s\"']+", re.I),
    re.compile(r"[A-Za-z]:/+Users/+[^/\s\"']+", re.I),
    re.compile(r"(?:^|[\s\"'(=])[\\/]Users[\\/][^\\/\s\"']+", re.I),
    re.compile(r"file:///[A-Za-z]:/", re.I),
    re.compile(r"/(?:c|Users|home)/[A-Za-z0-9._-]+(?:/|$)", re.I),
    re.compile(r"(?<![A-Za-z0-9:/])[A-Za-z]:[\\/]+[^\\/\s\"'`]+", re.I),
    re.compile(r"(?<![A-Za-z0-9:/])/[a-z]/[^/\s\"'`]+", re.I),
    re.compile(r"/mnt/[a-z]/", re.I),
]
BINARY_EXTS = {".png", ".jpg", ".jpeg", ".webp", ".ico", ".woff", ".woff2", ".pdf", ".zip"}
for f in tracked:
    path = pathlib.Path(f)
    if path.is_symlink():
        fails.append(f"tracked symlink forbidden: {f}")
        continue
    if not path.is_file() or path.suffix.lower() in BINARY_EXTS:
        continue
    raw = path.read_bytes()
    if raw.startswith(b"\xef\xbb\xbf"):
        fails.append(f"UTF-8 BOM in {f}")
    if raw.startswith((b"\xff\xfe", b"\xfe\xff")) or b"\x00" in raw:
        fails.append(f"UTF-16/NUL binary bytes in text file {f}")
        continue
    text = raw.decode("utf-8", errors="ignore")
    for rx in LOCAL_PATHS:
        if rx.search(text):
            fails.append(f"machine-local path in {f}: {rx.pattern}")
    if f != ".github/workflows/validate.yml" and RX_PRIV_KEY.search(text):
        fails.append(f"forbidden content in {f}: private key header")
    if RX_CONFID.search(text):
        fails.append(f"forbidden content in {f}: confidential banner")
    if RX_TOOLS.search(text):
        fails.append(f"forbidden content in {f}: internal tool name")
    if RX_SECRETS.search(text):
        fails.append(f"forbidden content in {f}: secret token")

# Scan all branch commit messages and annotated tag messages
log_text = subprocess.run(
    ["git", "log", "--all", "--format=%s%n%b"], capture_output=True, text=True, check=True
).stdout
tag_text = subprocess.run(
    ["git", "for-each-ref", "--format=%(contents)", "refs/tags"], capture_output=True, text=True, check=True
).stdout
for label, rx in (("private key", RX_PRIV_KEY), ("confidential", RX_CONFID), ("internal tool name", RX_TOOLS), ("secret token", RX_SECRETS)):
    if rx.search(log_text):
        fails.append(f"forbidden content in git log: {label}")
    if rx.search(tag_text):
        fails.append(f"forbidden content in tag message: {label}")

# Copyright + SPDX headers (RR-B-03 / RR-B-04)
HEADER_ORG = "Copyright (c) 2026 JG Systems Consulting Ltd"
SPDX_SENTINEL = "SPDX-License-Identifier: MPL-2.0"
for path in [
    pathlib.Path("install.py"), pathlib.Path("install.sh"), pathlib.Path("install.ps1"),
    *sorted(pathlib.Path("scripts").glob("*.py")),
]:
    if not path.is_file():
        fails.append(f"missing header target: {path}")
        continue
    head = path.read_text(encoding="utf-8", errors="ignore")[:300]
    if HEADER_ORG not in head or SPDX_SENTINEL not in head:
        fails.append(f"header/SPDX missing in {path}")
for path in [
    pathlib.Path("README.md"), pathlib.Path("CHANGELOG.md"), pathlib.Path("CONTRIBUTING.md"),
    pathlib.Path("SECURITY.md"), pathlib.Path("SKILLS.md"), pathlib.Path("TRADEMARKS.md"),
    *sorted(pathlib.Path("docs").glob("*.md")),
    *sorted(pathlib.Path("skills").glob("*/SKILL.md")),
    *sorted(pathlib.Path("skills").glob("*/references/*.md")),
    *sorted(pathlib.Path("agents").glob("*.md")),
]:
    if not path.is_file():
        fails.append(f"missing header target: {path}")
        continue
    head = path.read_text(encoding="utf-8", errors="ignore")[:1024]
    if HEADER_ORG not in head or SPDX_SENTINEL not in head:
        fails.append(f"header/SPDX missing in {path}")

# SKILLS.md parity + frontmatter + RR-S-13 body checks
sm_text = pathlib.Path("SKILLS.md").read_text(encoding="utf-8") if pathlib.Path("SKILLS.md").is_file() else ""
for s in EXPECTED_SKILLS:
    md = pathlib.Path(f"skills/{s}/SKILL.md")
    if not md.is_file():
        continue
    text = md.read_text(encoding="utf-8")
    parts = text.split("---")
    if len(parts) < 3:
        fails.append(f"{md}: no frontmatter")
        continue
    fm = parts[1]
    body = "---".join(parts[2:])
    name = next((l.split(":", 1)[1].strip() for l in fm.splitlines() if l.strip().startswith("name:")), "")
    desc = next((l.split(":", 1)[1].strip() for l in fm.splitlines() if l.strip().startswith("description:")), "")
    if name != s:
        fails.append(f"{md}: name '{name}' != '{s}'")
    if re.match(r"^[a-z][a-z0-9-]*$", name or "") is None:
        fails.append(f"{md}: name not kebab-case")
    if not desc:
        fails.append(f"{md}: missing description")
    if "\u2014" in text:
        fails.append(f"{md}: literal U+2014 em dash forbidden")
    if "## When to use" not in body or "## Prerequisites" not in body:
        fails.append(f"{md}: missing RR-S-13 headings")
    if f"[`{s}`](skills/{s}/SKILL.md)" not in sm_text:
        fails.append(f"SKILLS.md missing index entry for {s}")


for a in EXPECTED_AGENTS:
    md = pathlib.Path(f"agents/{a}.md")
    if not md.is_file():
        continue
    lines = md.read_text(encoding="utf-8").splitlines()
    end = next((i for i in range(1, len(lines)) if lines[i].strip() == "---"), None) if lines and lines[0].strip() == "---" else None
    if end is None:
        fails.append(f"{md}: no line-anchored frontmatter")
        continue
    fm_lines = lines[1:end]
    fm = "\n".join(fm_lines)
    keys = [ln.split(":", 1)[0].strip() for ln in fm_lines if ln.strip() and not ln.strip().startswith("#") and ":" in ln]
    extra = set(keys) - {"name", "description", "tools"}
    if extra:
        fails.append(f"{md}: disallowed frontmatter keys {sorted(extra)}")
    name = next((l.split(":", 1)[1].strip() for l in fm_lines if l.strip().startswith("name:")), "")
    desc = next((l.split(":", 1)[1].strip() for l in fm_lines if l.strip().startswith("description:")), "")
    tools_val = next((l.split(":", 1)[1].strip() for l in fm_lines if l.strip().startswith("tools:")), "")
    tools_norm = re.sub(r"\s+", "", re.sub(r"#.*$", "", tools_val).strip().strip("\"'"))
    if name != a:
        fails.append(f"{md}: name '{name}' != '{a}'")
    if not desc:
        fails.append(f"{md}: missing description")
    if "tools" not in keys or not tools_norm or tools_norm == "[]":
        fails.append(f"{md}: missing or empty tools")
    for banned in ("model:", "mcp:", "hooks:", "permissionMode:", "mcp__"):
        if banned in fm:
            fails.append(f"{md}: banned frontmatter token {banned}")

RX_JOINT_ISO = re.compile(r"\b(?:ISO/IEC/IEEE|ISO/IEC|IEC/IEEE|IEEE/ISO)\b")
REQUIRED_REF_HEADINGS = (
    "## Purpose and Load Trigger",
    "## Quality Rules",
    "## Minimal Skeleton",
    "## Anti-Patterns and Reviewer Triggers",
)
for ref in EXPECTED_REFERENCES:
    md = pathlib.Path(ref)
    if not md.is_file():
        continue
    raw = md.read_bytes()
    if raw.startswith(b"\xef\xbb\xbf"):
        fails.append(f"{md}: UTF-8 BOM forbidden")
    if b"\r" in raw:
        fails.append(f"{md}: CRLF forbidden (must be LF)")
    text = raw.decode("utf-8")
    lines = text.splitlines()
    if len(lines) > 85:
        fails.append(f"{md}: {len(lines)} lines exceeds 85-line cap")
    if "\u2014" in text:
        fails.append(f"{md}: literal U+2014 em dash forbidden")
    if RX_JOINT_ISO.search(text):
        fails.append(f"{md}: joint ISO prefix forbidden")
    for heading in REQUIRED_REF_HEADINGS:
        if re.search(rf"^{re.escape(heading)}\s*$", text, re.M) is None:
            fails.append(f"{md}: missing required heading {heading}")

# Version consistency (RR-S-11)
ri = pathlib.Path("RELEASE-INFO.txt")
if ri.is_file():
    ri_txt = ri.read_text(encoding="utf-8")
    m = re.search(r"^Version:\s*(\S+)", ri_txt, re.M)
    if not m:
        fails.append("RELEASE-INFO.txt missing 'Version:' line")
    else:
        ver = m.group(1)
        if not re.search(rf"^Tag:\s*v{re.escape(ver)}\b", ri_txt, re.M):
            fails.append(f"RELEASE-INFO.txt missing Tag: v{ver}")
        for jp in (".claude-plugin/plugin.json", ".cursor-plugin/plugin.json", "gemini-extension.json"):
            jpath = pathlib.Path(jp)
            if not jpath.is_file():
                fails.append(f"missing manifest: {jp}")
                continue
            if json.loads(jpath.read_text(encoding="utf-8")).get("version") != ver:
                fails.append(f"version mismatch in {jp}")
        for tf, pat in (
            ("CHANGELOG.md", rf"## \[{re.escape(ver)}\]"),
            ("CITATION.cff", rf"^version:\s*{re.escape(ver)}\b"),
            ("README.md", rf"v{re.escape(ver)}\b"),
            ("docs/index.html", rf'"softwareVersion":\s*"{re.escape(ver)}"'),
            ("docs/index.html", rf"REV: <b>{re.escape(ver)}</b>"),
        ):
            tpath = pathlib.Path(tf)
            if not tpath.is_file():
                fails.append(f"missing version target: {tf}")
                continue
            if not re.search(pat, tpath.read_text(encoding="utf-8"), re.M):
                fails.append(f"version {ver} missing in {tf}")

if fails:
    print("RELEASE GATE FAILED:")
    for f in fails:
        print(f"  - {f}")
    sys.exit(1)
print("release gate: PASS")
