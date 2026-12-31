# Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE.
# SPDX-License-Identifier: MPL-2.0
"""Deterministic fixture simulations and contract checks for v0.8.0 persistent-evolve."""
from __future__ import annotations

import ast
import hashlib
import importlib.util
import json
import os
import pathlib
import posixpath
import re
import shutil
import stat
import subprocess
import sys
from unittest import mock

import pytest

DEFAULT_ROOT = pathlib.Path(__file__).resolve().parent.parent

ARCHETYPES = (
    "web/mobile app",
    "CLI",
    "API/service",
    "library/SDK",
    "MCP server",
    "skill pack",
    "hybrid",
)
LENS_NAMES = ("outcome", "depth", "leverage", "experience", "enabler")
TRACK_MULTIPLIERS = {"[ENHANCE]": 1.20, "[CONNECT]": 1.15, "[NEW]": 1.00}
TRACK_ORDER = {"[ENHANCE]": 0, "[CONNECT]": 1, "[NEW]": 2}
PRIORITY_TIERS = ("Now", "Next", "Later", "Deferred/Killed")
TIER_ORDER = {"Now": 0, "Next": 1, "Later": 2, "Deferred/Killed": 3}
RX_CLEARED_BMAD_PREREQ = re.compile(
    r"^cleared\s*\(\s*([a-z][a-z0-9-]+)\s*,\s*([^\s,()]+)\s*\)$", re.I
)
EVOLVE_ZERO_ARG_FLAGS = frozenset(
    {"recursive", "--with-market", "no-lifecycle", "with-lifecycle", "no-bmad"}
)
EVOLVE_VALUE_FLAGS = frozenset({"--focus", "--out"})
BACKLOG_STATUSES = (
    "PROPOSED",
    "APPROVED",
    "IN_PROGRESS",
    "DONE",
    "BLOCKED",
    "DEFERRED",
    "KILLED",
)
MARKET_DEFAULT_ENABLED = False
MARKET_LIMITS = {"queries": 6, "sources": 4, "proposals": 3}
LIFECYCLE_READ_CAPS = {"master": 3, "index": 3, "topic": 5}
PROTECTED_OUT_PREFIXES = (
    "docs/lifecycle",
    "_bmad-output/planning-artifacts",
    ".ael",
    ".git",
)
EXPECTED_SKILLS_V080 = [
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
EXPECTED_AGENTS_V080 = [
    "pm-elicit",
    "pm-evolve",
    "pm-execute",
    "pm-plan",
    "pm-research",
    "pm-retro",
    "pm-review",
    "pm-verify",
]
FALLBACK_STDLIB_39 = frozenset(
    {
        "__future__",
        "ast",
        "hashlib",
        "importlib",
        "json",
        "os",
        "pathlib",
        "posixpath",
        "re",
        "shutil",
        "stat",
        "subprocess",
        "sys",
        "tempfile",
        "unittest",
    }
)
RX_BANNED_TOOLS = re.compile(
    r"\b(?:"
    + "|".join(
        [
            "9router-web-" + "search",
            "9router-web-" + "fetch",
            "sdd-executor-" + "standard",
            "ivl-" + "behavior",
            "rrl-" + "defect",
            "rrl-" + "guard",
            "subagent-driven-" + "development",
        ]
    )
    + r")\b"
)
RX_LOCAL_PATHS = [
    re.compile(r"[A-Za-z]:\\+Users\\+[^\\\s\"']+", re.I),
    re.compile(r"[A-Za-z]:/+Users/+[^/\s\"']+", re.I),
    re.compile(r"(?:^|[\s\"'(=])[\\/]Users[\\/][^\\/\s\"']+", re.I),
    re.compile(r"file:///[A-Za-z]:/", re.I),
    re.compile(r"/(?:c|Users|home)/[A-Za-z0-9._-]+(?:/|$)", re.I),
    re.compile(r"(?<![A-Za-z0-9:/])[A-Za-z]:[\\/]+[^\\/\s\"'`]+", re.I),
    re.compile(r"(?<![A-Za-z0-9:/])/[a-z]/[^/\s\"'`]+", re.I),
    re.compile(r"/mnt/[a-z]/", re.I),
]
RX_JOINT_ISO_15288 = re.compile(r"\b(?:ISO/IEC/IEEE|ISO/IEC|IEC/IEEE)\s+15288\b")
V080_EXPECTED_EOL = {
    "skills/persistent-mode/SKILL.md": "LF",
    "skills/persistent-evolve/SKILL.md": "LF",
    "agents/pm-evolve.md": "LF",
    "README.md": "LF",
    "CHANGELOG.md": "LF",
    "docs/index.html": "LF",
    "docs/other-agents.md": "LF",
    "scripts/check_release.py": "LF",
    ".github/workflows/validate.yml": "LF",
    "tests/test_evolve_fixtures.py": "LF",
    "install.py": "CRLF",
    "SKILLS.md": "CRLF",
    "docs/skill-usage.md": "CRLF",
}


def repo_root() -> pathlib.Path:
    override = os.environ.get("PM_EVOLVE_ROOT")
    if override:
        return pathlib.Path(override).resolve()
    return DEFAULT_ROOT


def read_repo_bytes(rel: str) -> bytes:
    return (repo_root() / rel).read_bytes()


def read_repo_text(rel: str) -> str:
    return read_repo_bytes(rel).decode("utf-8")


def parse_frontmatter(text: str) -> tuple[dict[str, str], list[str], str]:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        raise ValueError("missing opening line-anchored frontmatter delimiter")
    end = next((i for i in range(1, len(lines)) if lines[i].strip() == "---"), None)
    if end is None:
        raise ValueError("missing closing frontmatter delimiter")
    fm_lines = lines[1:end]
    keys: list[str] = []
    values: dict[str, str] = {}
    for ln in fm_lines:
        stripped = ln.strip()
        if not stripped or stripped.startswith("#") or ":" not in ln:
            continue
        k, v = ln.split(":", 1)
        key = k.strip()
        keys.append(key)
        values[key] = v.strip().strip("\"'")
    body = "\n".join(lines[end + 1 :])
    return values, keys, body


def normalize_rel_path(path: str, *, windows: bool = True) -> str:
    cleaned = path.strip().replace("\\", "/")
    norm = posixpath.normpath(cleaned)
    if norm.startswith("./"):
        norm = norm[2:]
    if windows:
        norm = norm.casefold()
    return norm


def paths_overlap(a: str, b: str, *, windows: bool = True) -> bool:
    na = normalize_rel_path(a, windows=windows).rstrip("/")
    nb = normalize_rel_path(b, windows=windows).rstrip("/")
    if na == nb:
        return True
    return na.startswith(nb + "/") or nb.startswith(na + "/")


def _is_link_or_junction(path: pathlib.Path) -> bool:
    try:
        if path.is_symlink():
            return True
    except FileNotFoundError:
        return False
    except OSError:
        return True
    try:
        is_junc = getattr(path, "is_junction", None)
        if callable(is_junc) and is_junc():
            return True
    except FileNotFoundError:
        return False
    except OSError:
        return True
    try:
        os_is_junc = getattr(os.path, "isjunction", None)
        if callable(os_is_junc) and os_is_junc(path):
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
            if reparse_tag and reparse_tag == mount_point:
                return True
            file_attrs = getattr(st, "st_file_attributes", 0)
            reparse_attr = getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0x0400)
            if file_attrs and (file_attrs & reparse_attr):
                return True
        except FileNotFoundError:
            return False
        except OSError:
            return True
    return False


def _has_link_ancestor(path: pathlib.Path) -> bool:
    for parent in path.absolute().parents:
        if _is_link_or_junction(parent):
            return True
    return False


def validate_out_path(raw_path: str, root: pathlib.Path | None = None) -> tuple[bool, str]:
    raw = raw_path.strip()
    if not raw:
        return False, "empty --out path refused"
    if raw.startswith("\\\\") or raw.startswith("//"):
        return False, f"UNC --out path refused: {raw_path}"
    cleaned = raw.replace("\\", "/")
    if cleaned.startswith("/") or re.match(r"^[A-Za-z]:", cleaned):
        return False, f"absolute --out path refused: {raw_path}"

    # Check repo root/ancestors and every RAW path segment BEFORE normalizing
    # so intermediate symlink/junction traversal (e.g. reports/symlink_dir/../escape.md)
    # cannot bypass detection.
    if root is not None:
        if _is_link_or_junction(root) or _has_link_ancestor(root):
            return False, f"symlink/junction in --out root/ancestor refused: {raw_path}"
        cur = root
        for seg in cleaned.split("/"):
            if not seg or seg == ".":
                continue
            if seg == "..":
                cur = cur.parent
                if _is_link_or_junction(cur):
                    return False, f"symlink/junction in --out path refused: {raw_path}"
                continue
            cur = cur / seg
            if _is_link_or_junction(cur):
                return False, f"symlink/junction in --out path refused: {raw_path}"

    norm_rel = posixpath.normpath(cleaned)
    if norm_rel.startswith("./"):
        norm_rel = norm_rel[2:]
    norm_fold = norm_rel.casefold().rstrip("/")
    if norm_fold in ("", ".") or norm_fold == ".." or norm_fold.startswith("../"):
        return False, f"root or traversal --out path refused: {raw_path}"
    for protected in PROTECTED_OUT_PREFIXES:
        if paths_overlap(norm_fold, protected, windows=True):
            return False, f"protected boundary refused ({protected}): {raw_path}"

    if root is not None:
        cur = root
        for part in pathlib.PurePosixPath(norm_rel).parts:
            cur = cur / part
            if _is_link_or_junction(cur):
                return False, f"symlink/junction in --out path refused: {raw_path}"
    return True, norm_rel


def route_persistent_mode_invocation(invocation: str) -> str:
    tokens = invocation.strip().split()
    if tokens and tokens[0] == "/persistent-mode":
        tokens = tokens[1:]
    if not tokens or tokens[0] not in ("evolve", "recursive"):
        return "phase_0"
    rest = tokens[1:]
    if "force" in rest:
        return "phase_0"
    idx = 0
    while idx < len(rest):
        tok = rest[idx]
        if tok in EVOLVE_ZERO_ARG_FLAGS:
            idx += 1
        elif tok in EVOLVE_VALUE_FLAGS:
            if idx + 1 >= len(rest) or not rest[idx + 1] or rest[idx + 1].startswith("--"):
                return "phase_0"
            idx += 2
        else:
            return "phase_0"
    return "persistent-evolve"


def detect_archetypes(repo: pathlib.Path) -> list[str]:
    found: list[str] = []
    pkg_json: dict = {}
    pkg_path = repo / "package.json"
    if pkg_path.is_file():
        pkg_json = json.loads(pkg_path.read_text(encoding="utf-8"))
    pyproj_text = (
        (repo / "pyproject.toml").read_text(encoding="utf-8")
        if (repo / "pyproject.toml").is_file()
        else ""
    )
    deps = {
        **pkg_json.get("dependencies", {}),
        **pkg_json.get("devDependencies", {}),
    }

    if list(repo.glob("skills/*/SKILL.md")) or list(repo.glob("agents/*.md")):
        found.append("skill pack")

    if (
        (repo / "mcp.json").is_file()
        or (repo / "mcp_server.py").is_file()
        or "@modelcontextprotocol/sdk" in deps
        or re.search(r'["\'](?:fastmcp|mcp)["\']', pyproj_text)
    ):
        found.append("MCP server")

    if (
        (repo / "app.config.ts").is_file()
        or (repo / "next.config.mjs").is_file()
        or (repo / "src" / "app" / "page.tsx").is_file()
        or any(k in deps for k in ("react", "next", "expo", "vue", "svelte"))
    ):
        found.append("web/mobile app")

    has_cli_script = bool(pkg_json.get("bin")) or "[project.scripts]" in pyproj_text
    if not has_cli_script and (repo / "install.py").is_file():
        has_cli_script = "argparse" in (repo / "install.py").read_text(encoding="utf-8", errors="ignore")
    if has_cli_script or (repo / "cli.py").is_file():
        found.append("CLI")

    if (
        (repo / "openapi.yaml").is_file()
        or (repo / "openapi.json").is_file()
        or (repo / "routes").is_dir()
        or (repo / "supabase" / "functions").is_dir()
    ):
        found.append("API/service")

    if (
        bool(pkg_json.get("exports"))
        or bool(pkg_json.get("types"))
        or (
            "[build-system]" in pyproj_text
            and not any(k in found for k in ("CLI", "MCP server", "API/service"))
        )
    ):
        found.append("library/SDK")

    if len(found) >= 2:
        found.append("hybrid")
    return found


def verify_citation_on_disk(repo: pathlib.Path, citation: str) -> tuple[bool, str]:
    m = re.fullmatch(r"([^:\s]+):(\d+)(?:-(\d+))?", citation.strip())
    if not m:
        return False, f"malformed citation: {citation}"
    rel, start_s, end_s = m.group(1), m.group(2), m.group(3)
    if "\\" in rel or rel.startswith("/") or ".." in pathlib.PurePosixPath(rel).parts:
        return False, f"non-relative citation path: {citation}"
    target = repo / rel
    if not target.is_file():
        return False, f"missing cited file: {citation}"
    lines = target.read_text(encoding="utf-8").splitlines()
    start = int(start_s)
    end = int(end_s) if end_s is not None else start
    if start < 1 or end < start or end > len(lines):
        return False, f"out-of-range citation lines ({len(lines)} max): {citation}"
    return True, "ok"


def validate_capability_inventory(repo: pathlib.Path, capabilities: list[dict]) -> list[str]:
    errors: list[str] = []
    if not capabilities:
        return ["empty capability inventory"]
    seen_ids: set[str] = set()
    for idx, cap in enumerate(capabilities, start=1):
        expected_id = f"CAP-{idx}"
        cid = cap.get("id", "")
        if cid in seen_ids:
            errors.append(f"duplicate capability ID: {cid}")
        seen_ids.add(cid)
        if cid != expected_id:
            errors.append(f"non-sequential capability ID: got {cid}, expected {expected_id}")
        if not str(cap.get("summary", "")).strip():
            errors.append(f"{cid}: empty summary")
        archs = cap.get("archetypes") or []
        if not archs or any(a not in ARCHETYPES for a in archs):
            errors.append(f"{cid}: invalid archetypes {archs!r}")
        cites = cap.get("citations") or []
        if not cites:
            errors.append(f"{cid}: missing citations")
        for cite in cites:
            ok, msg = verify_citation_on_disk(repo, cite)
            if not ok:
                errors.append(f"{cid}: {msg}")
    return errors


def select_audit_mode(*, has_parallel_dispatch: bool, via_pm_evolve: bool) -> str:
    if has_parallel_dispatch:
        return "parallel_subagents"
    if via_pm_evolve:
        return "single_subagent"
    return "inline"


def validate_lens_payload(payload: dict) -> list[str]:
    errors: list[str] = []
    lens = payload.get("lens")
    if lens not in LENS_NAMES:
        errors.append(f"invalid lens name: {lens!r}")
    proposals = payload.get("proposals")
    if not isinstance(proposals, list):
        return errors + ["proposals must be a list"]
    if len(proposals) == 0:
        reason = payload.get("honest_zero_reason")
        if not isinstance(reason, str) or not reason.strip():
            errors.append(f"{lens}: empty proposals requires non-empty honest_zero_reason")
        return errors
    required_keys = (
        "id_hint",
        "capability",
        "scope_signature",
        "track",
        "title",
        "why",
        "citations",
        "impact",
        "confidence",
        "effort",
        "blast_radius",
        "depends_on",
        "bmad_prereq",
    )
    for idx, prop in enumerate(proposals):
        for key in required_keys:
            if key not in prop:
                errors.append(f"{lens}[{idx}]: missing key {key}")
        cap = str(prop.get("capability", ""))
        if cap != "CROSS-CAP" and not re.fullmatch(r"CAP-\d+", cap):
            errors.append(f"{lens}[{idx}]: invalid capability {cap!r}")
        if prop.get("track") not in TRACK_MULTIPLIERS:
            errors.append(f"{lens}[{idx}]: invalid track {prop.get('track')!r}")
        if not prop.get("citations"):
            errors.append(f"{lens}[{idx}]: empty citations")
        impact = prop.get("impact")
        conf = prop.get("confidence")
        effort = prop.get("effort")
        if not (isinstance(impact, int) and 1 <= impact <= 5):
            errors.append(f"{lens}[{idx}]: invalid impact {impact!r}")
        if not (isinstance(conf, int) and 1 <= conf <= 3):
            errors.append(f"{lens}[{idx}]: invalid confidence {conf!r}")
        if not (isinstance(effort, int) and 1 <= effort <= 5):
            errors.append(f"{lens}[{idx}]: invalid effort {effort!r}")
    return errors


def validate_market_pass(
    *,
    with_market: bool = MARKET_DEFAULT_ENABLED,
    queries: list[str] | tuple[str, ...] = (),
    sources: list[str] | tuple[str, ...] = (),
    proposals: list[dict] | tuple[dict, ...] = (),
) -> list[str]:
    errors: list[str] = []
    if not with_market:
        if queries or sources or proposals:
            errors.append("market pass executed while --with-market is OFF")
        return errors
    if len(queries) > MARKET_LIMITS["queries"]:
        errors.append(f"market query cap exceeded: {len(queries)} > {MARKET_LIMITS['queries']}")
    if len(sources) > MARKET_LIMITS["sources"]:
        errors.append(f"market source cap exceeded: {len(sources)} > {MARKET_LIMITS['sources']}")
    if len(proposals) > MARKET_LIMITS["proposals"]:
        errors.append(f"market proposal cap exceeded: {len(proposals)} > {MARKET_LIMITS['proposals']}")
    for idx, prop in enumerate(proposals):
        urls = prop.get("urls") or []
        if not urls or not all(str(u).startswith(("https://", "http://")) for u in urls):
            errors.append(f"market[{idx}]: missing valid URL citation")
        if not prop.get("citations"):
            errors.append(f"market[{idx}]: missing repository file:line citation")
    return errors


def validate_market_payload(payload: dict) -> list[str]:
    errors: list[str] = []
    if payload.get("lens") != "market":
        errors.append(f"invalid market lens name: {payload.get('lens')!r}")
    proposals = payload.get("proposals")
    if not isinstance(proposals, list):
        return errors + ["proposals must be a list"]
    if len(proposals) == 0:
        reason = payload.get("honest_zero_reason")
        if not isinstance(reason, str) or not reason.strip():
            errors.append("market: empty proposals requires non-empty honest_zero_reason")
        return errors
    if len(proposals) > MARKET_LIMITS["proposals"]:
        errors.append(
            f"market proposal cap exceeded: {len(proposals)} > {MARKET_LIMITS['proposals']}"
        )
    required_keys = (
        "id_hint",
        "capability",
        "scope_signature",
        "track",
        "title",
        "why",
        "citations",
        "urls",
        "impact",
        "confidence",
        "effort",
        "blast_radius",
        "depends_on",
        "bmad_prereq",
    )
    for idx, prop in enumerate(proposals):
        for key in required_keys:
            if key not in prop:
                errors.append(f"market[{idx}]: missing key {key}")
        urls = prop.get("urls") or []
        if not isinstance(urls, list) or not urls or not all(
            str(u).startswith(("https://", "http://")) for u in urls
        ):
            errors.append(f"market[{idx}]: missing valid URL citation")
        cap = str(prop.get("capability", ""))
        if cap != "CROSS-CAP" and not re.fullmatch(r"CAP-\d+", cap):
            errors.append(f"market[{idx}]: invalid capability {cap!r}")
        if prop.get("track") not in TRACK_MULTIPLIERS:
            errors.append(f"market[{idx}]: invalid track {prop.get('track')!r}")
        if not prop.get("citations"):
            errors.append(f"market[{idx}]: empty citations")
        impact = prop.get("impact")
        conf = prop.get("confidence")
        effort = prop.get("effort")
        if not (isinstance(impact, int) and 1 <= impact <= 5):
            errors.append(f"market[{idx}]: invalid impact {impact!r}")
        if not (isinstance(conf, int) and 1 <= conf <= 3):
            errors.append(f"market[{idx}]: invalid confidence {conf!r}")
        if not (isinstance(effort, int) and 1 <= effort <= 5):
            errors.append(f"market[{idx}]: invalid effort {effort!r}")
    return errors


def run_challenger(
    repo: pathlib.Path,
    lens_payloads: list[dict],
    *,
    non_goals: set[str] | frozenset[str] = frozenset(),
    market_proposals: list[dict] = (),
) -> dict:
    survivors_by_key: dict[tuple[str, str], dict] = {}
    ledger: list[dict] = []

    candidates: list[tuple[str, dict]] = []
    for payload in lens_payloads:
        for prop in payload.get("proposals", []):
            candidates.append((payload["lens"], dict(prop)))
    for prop in market_proposals:
        candidates.append(("market", dict(prop)))

    for source_lens, cand in candidates:
        cites = cand.get("citations") or []
        bad_cite = next((msg for c in cites for ok, msg in [verify_citation_on_disk(repo, c)] if not ok), None)
        if not cites or bad_cite is not None:
            ledger.append(
                {
                    "lens": source_lens,
                    "title": cand.get("title", ""),
                    "disposition": "KILLED",
                    "reason": "unverified_citation",
                }
            )
            continue
        if cand.get("speculative_bloat") or not str(cand.get("why", "")).strip():
            ledger.append(
                {
                    "lens": source_lens,
                    "title": cand.get("title", ""),
                    "disposition": "KILLED",
                    "reason": "speculative_bloat",
                }
            )
            continue
        if cand.get("churn_without_outcome"):
            ledger.append(
                {
                    "lens": source_lens,
                    "title": cand.get("title", ""),
                    "disposition": "KILLED",
                    "reason": "churn_without_outcome",
                }
            )
            continue
        sig = str(cand.get("scope_signature", "")).strip().casefold()
        if sig in {ng.casefold() for ng in non_goals}:
            ledger.append(
                {
                    "lens": source_lens,
                    "title": cand.get("title", ""),
                    "disposition": "KILLED",
                    "reason": "non_goal_conflict",
                }
            )
            continue

        track = cand["track"]
        if track == "[NEW]" and not cand.get("new_scope_justified", True):
            downgrade = cand.get("downgrade_track")
            if downgrade in ("[ENHANCE]", "[CONNECT]"):
                cand["track"] = downgrade
                cand["track_adjusted_from"] = "[NEW]"
                track = downgrade
            else:
                ledger.append(
                    {
                        "lens": source_lens,
                        "title": cand.get("title", ""),
                        "disposition": "KILLED",
                        "reason": "unjustified_new_scope",
                    }
                )
                continue

        dedupe_key = (str(cand["capability"]), sig)
        if dedupe_key in survivors_by_key:
            existing = survivors_by_key[dedupe_key]
            existing["citations"] = sorted(set(existing["citations"]) | set(cites))
            if source_lens not in existing["lenses"]:
                existing["lenses"].append(source_lens)
            existing["leverage"] = min(3, max(existing["leverage"], len(existing["lenses"])))
            ledger.append(
                {
                    "lens": source_lens,
                    "title": cand.get("title", ""),
                    "disposition": "MERGED",
                    "reason": "merged_duplicate",
                }
            )
            continue

        cand["lenses"] = [source_lens]
        cand["leverage"] = min(3, max(1, int(cand.get("leverage", 1))))
        cand["scope_expansion"] = track == "[NEW]"
        survivors_by_key[dedupe_key] = cand

    return {"survivors": list(survivors_by_key.values()), "ledger": ledger}


def score_proposal(
    impact: int, leverage: int, confidence: int, effort: int, track: str
) -> float:
    if track not in TRACK_MULTIPLIERS:
        raise ValueError(f"invalid track: {track}")
    if not (
        isinstance(impact, int)
        and 1 <= impact <= 5
        and isinstance(leverage, int)
        and 1 <= leverage <= 3
        and isinstance(confidence, int)
        and 1 <= confidence <= 3
        and isinstance(effort, int)
        and 1 <= effort <= 5
    ):
        raise ValueError("scoring inputs out of bounds")
    return round((impact * leverage * confidence * TRACK_MULTIPLIERS[track]) / effort, 2)


def validate_track_and_scope_flag(item: dict) -> list[str]:
    errors: list[str] = []
    track = item.get("track")
    if track not in TRACK_MULTIPLIERS:
        return [f"invalid track tag: {track!r}"]
    if track == "[NEW]" and item.get("scope_expansion") is not True:
        errors.append("[NEW] proposal must declare scope_expansion: True")
    if track != "[NEW]" and item.get("scope_expansion") is True:
        errors.append(f"{track} proposal must not declare scope_expansion: True")
    return errors


def classify_tier(
    *,
    survived: bool,
    score: float,
    impact: int,
    confidence: int,
    unresolved_prereq: bool = False,
) -> tuple[str, str]:
    if not survived:
        return "Deferred/Killed", "KILLED"
    if score < 1.5:
        return "Deferred/Killed", "DEFERRED"
    if score >= 8.0 and impact >= 3 and confidence >= 2 and not unresolved_prereq:
        return "Now", "PROPOSED"
    if score >= 4.0:
        return "Next", "PROPOSED"
    return "Later", "PROPOSED"


def proposal_rank_key(item: dict) -> tuple:
    evo_num = int(str(item["evo_id"]).split("-")[1])
    tier = item.get("tier")
    if tier not in TIER_ORDER:
        raise ValueError(f"missing or invalid tier for {item.get('evo_id')}: {tier!r}")
    return (
        TIER_ORDER[tier],
        -float(item["score"]),
        TRACK_ORDER[item["track"]],
        -int(item["impact"]),
        int(item["effort"]),
        -int(item["confidence"]),
        evo_num,
    )


def build_evo_waves(items: list[dict]) -> list[list[str]]:
    by_id = {item["evo_id"]: item for item in items}
    if len(by_id) != len(items):
        raise ValueError("duplicate EVO-n IDs in dependency graph")
    for item in items:
        for dep in item.get("depends_on") or []:
            if dep not in by_id:
                raise ValueError(f"{item['evo_id']}: unknown dependency {dep}")

    visit: dict[str, int] = {}

    def dfs(eid: str) -> None:
        visit[eid] = 1
        for dep in by_id[eid].get("depends_on") or []:
            st = visit.get(dep, 0)
            if st == 1:
                raise ValueError(f"dependency cycle involving {eid} -> {dep}")
            if st == 0:
                dfs(dep)
        visit[eid] = 2

    for eid in by_id:
        if visit.get(eid, 0) == 0:
            dfs(eid)

    levels: dict[str, int] = {}

    def level_of(eid: str) -> int:
        if eid in levels:
            return levels[eid]
        deps = by_id[eid].get("depends_on") or []
        lvl = 1 if not deps else 1 + max(level_of(d) for d in deps)
        levels[eid] = lvl
        return lvl

    for eid in by_id:
        level_of(eid)

    waves: list[list[str]] = []
    max_lvl = max(levels.values(), default=0)
    for lvl in range(1, max_lvl + 1):
        lvl_items = [item for item in items if levels[item["evo_id"]] == lvl]
        lvl_items.sort(key=proposal_rank_key)
        waves.append([item["evo_id"] for item in lvl_items])
    return waves


def merge_backlog(
    existing_rows: list[dict],
    new_proposals: list[dict],
    *,
    killed_keys: set[tuple[str, str]] | frozenset[tuple[str, str]] = frozenset(),
    round_num: int = 2,
) -> list[dict]:
    def _norm_key(row: dict) -> tuple[str, str] | None:
        cap = str(row.get("capability", "")).strip()
        sig = str(row.get("scope_signature", "")).strip().casefold()
        if cap and sig:
            return (cap, sig)
        return None

    merged: list[dict] = []
    max_num = 0
    reconcilable_idx: dict[tuple[str, str], int] = {}
    for row in existing_rows:
        status = row["status"]
        if status not in BACKLOG_STATUSES:
            raise ValueError(f"invalid backlog status: {status}")
        num = int(row["evo_id"].split("-")[1])
        max_num = max(max_num, num)
        copied = dict(row)
        idx = len(merged)
        merged.append(copied)
        if status in ("PROPOSED", "APPROVED"):
            key = _norm_key(copied)
            if key is not None:
                reconcilable_idx[key] = idx

    if round_num > 1 and killed_keys:
        norm_kills = {(c.strip(), s.strip().casefold()) for c, s in killed_keys}
        for key in norm_kills:
            if key in reconcilable_idx:
                merged[reconcilable_idx[key]]["status"] = "KILLED"
                del reconcilable_idx[key]

    existing_ids = {r["evo_id"] for r in merged}
    for prop in new_proposals:
        status = prop["status"]
        if status not in BACKLOG_STATUSES:
            raise ValueError(f"invalid backlog status: {status}")
        if round_num == 1 and status == "KILLED":
            raise ValueError(
                "Round-1 Challenger kills are ledger-only and must not consume EVO-n IDs"
            )
        key = _norm_key(prop)
        if round_num > 1 and key is not None and key in reconcilable_idx:
            target = merged[reconcilable_idx[key]]
            preserved_id = target["evo_id"]
            preserved_status = target["status"]
            for field in (
                "title",
                "track",
                "tier",
                "score",
                "impact",
                "leverage",
                "confidence",
                "effort",
                "citations",
                "bmad_prereq",
                "wave",
                "notes",
            ):
                if field in prop:
                    target[field] = prop[field]
            target["evo_id"] = preserved_id
            target["status"] = (
                "DEFERRED"
                if status == "DEFERRED" and preserved_status == "PROPOSED"
                else preserved_status
            )
            continue

        eid = prop.get("evo_id")
        if not eid or eid in existing_ids:
            max_num += 1
            eid = f"EVO-{max_num}"
        else:
            max_num = max(max_num, int(eid.split("-")[1]))
        existing_ids.add(eid)
        row = dict(prop)
        row["evo_id"] = eid
        merged.append(row)
    return merged


def emit_evolve_artifacts(
    root: pathlib.Path,
    slug: str,
    *,
    round_num: int,
    date_str: str,
    state: dict,
    caps: list[dict],
    proposals: list[dict],
    waves: list[list[str]],
    ledger: list[dict],
    lens_payloads: list[dict],
    backlog_rows: list[dict],
    out_path: str | None = None,
) -> pathlib.Path:
    evolve_dir = root / ".persistent-mode" / "evolve" / slug
    evolve_dir.mkdir(parents=True, exist_ok=True)

    for payload in lens_payloads:
        lens_file = evolve_dir / f"lens-{payload['lens']}.md"
        lens_file.write_text(
            f"# Lens: {payload['lens']}\n\n```json\n{json.dumps(payload, indent=2)}\n```\n",
            encoding="utf-8",
            newline="\n",
        )

    state_lines = ["# Persistent Evolve State"] + [
        f"- {k}: {v}" for k, v in state.items()
    ]
    (evolve_dir / "state.md").write_text(
        "\n".join(state_lines) + "\n", encoding="utf-8", newline="\n"
    )

    cap_rows = [
        f"| {c['id']} | {c['title']} | {', '.join(c['archetypes'])} | {', '.join(c['citations'])} |"
        for c in caps
    ]
    prop_rows = [
        f"| {p['evo_id']} | {p['track']} | {str(p['scope_expansion']).lower()} | {p['tier']} | "
        f"{p['score']:.2f} | {p['impact']} | {p['leverage']} | {p['confidence']} | {p['effort']} | "
        f"{p['capability']} | Wave {p['wave']} | {p['bmad_prereq']} | {p['status']} | {p['title']} |"
        for p in proposals
    ]
    wave_lines = [
        f"- Wave {idx}: {', '.join(wave)}" for idx, wave in enumerate(waves, start=1)
    ]
    cards: list[str] = []
    for p in proposals:
        cards.append(
            "\n".join(
                [
                    f"### {p['evo_id']}: {p['title']}",
                    f"- Track: {p['track']} (scope_expansion: {str(p['scope_expansion']).lower()})",
                    f"- Tier: {p['tier']} | Score: {p['score']:.2f}",
                    f"- WHY / Expected User Outcome: {p['why']}",
                    f"- Grounded Citations: {', '.join(p['citations'])}",
                    f"- Effort Sizing & Blast Radius: {p['effort_size']} ({p['blast_radius']})",
                    f"- Dependencies & Wave: {', '.join(p.get('depends_on') or ['none'])} (Wave {p['wave']})",
                    f"- BMAD Prerequisite: {p['bmad_prereq']}",
                    f"- Handoff Prompt: /persistent-mode {p['title']}",
                ]
            )
        )
    ledger_rows = [
        f"| {r['lens']} | {r['title']} | {r['disposition']} | {r['reason']} |"
        for r in ledger
    ]
    report_text = "\n\n".join(
        [
            f"# Capability Evolution Report ({slug}, Round {round_num})",
            "## Capability Inventory\n" + "\n".join(cap_rows),
            "## Prioritized Proposals\n" + "\n".join(prop_rows),
            "## Dependency DAG and Implementation Waves\n" + "\n".join(wave_lines),
            "## Planning Cards\n\n" + "\n\n".join(cards),
            "## Killed and Merged Ledger\n" + "\n".join(ledger_rows),
        ]
    ) + "\n"

    (evolve_dir / "report.md").write_text(report_text, encoding="utf-8", newline="\n")
    (evolve_dir / f"report-{date_str}-r{round_num}.md").write_text(
        report_text, encoding="utf-8", newline="\n"
    )

    bl_lines = [
        "# Persistent Evolve Backlog",
        "",
        "| EVO-n | Status | Track | Tier | Score | CAP | BMAD Prereq | Inner Run Slug | Last Updated | Notes |",
        "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for row in backlog_rows:
        if row["status"] not in BACKLOG_STATUSES:
            raise ValueError(f"invalid backlog status: {row['status']}")
        bl_lines.append(
            f"| {row['evo_id']} | {row['status']} | {row['track']} | {row['tier']} | "
            f"{row['score']:.2f} | {row['capability']} | {row['bmad_prereq']} | "
            f"{row.get('inner_slug', '-')} | {date_str} | {row.get('notes', '-')} |"
        )
    (evolve_dir / "backlog.md").write_text(
        "\n".join(bl_lines) + "\n", encoding="utf-8", newline="\n"
    )

    if out_path is not None:
        ok, normalized_or_reason = validate_out_path(out_path, root=root)
        if not ok:
            raise ValueError(normalized_or_reason)
        dst = root / pathlib.PurePosixPath(normalized_or_reason)
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_text(report_text, encoding="utf-8", newline="\n")
    return evolve_dir


def detect_evolve_interop(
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
        lifecycle_status = "disabled (no-lifecycle)"
    elif has_disabled_file:
        lifecycle_status = "disabled (.disabled)"
    elif bmad_mode == "enabled" and not with_lifecycle:
        lifecycle_status = "disabled (bmad-managed)"
    else:
        lifecycle_status = "enabled"
    return {"bmad_mode": bmad_mode, "lifecycle_status": lifecycle_status}


def enforce_lifecycle_audit_read(
    reads: dict[str, list[str]], lifecycle_writes: list[str]
) -> list[str]:
    errors: list[str] = []
    if lifecycle_writes:
        errors.append(f"audit wrote under docs/lifecycle/: {lifecycle_writes}")
    for bucket, cap in LIFECYCLE_READ_CAPS.items():
        count = len(reads.get(bucket, []))
        if count > cap:
            errors.append(f"lifecycle read cap exceeded for {bucket}: {count} > {cap}")
    return errors


def evaluate_evolve_bmad_gate(
    bmad_mode: str,
    track: str,
    bmad_prereq: str,
    *,
    policy_change: bool = False,
) -> str:
    if bmad_mode != "enabled":
        return "PROCEED"
    prereq = bmad_prereq.strip()
    if prereq.lower() in ("", "none"):
        if track == "[NEW]" or policy_change:
            return "MISSING:bmad_prereq"
        return "PROCEED"
    if RX_CLEARED_BMAD_PREREQ.fullmatch(prereq):
        return "PROCEED"
    return "BLOCKED:bmad_prereq"


def validate_recursive_approval(
    selected_ids: list[str],
    backlog_by_id: dict[str, dict],
    *,
    bmad_mode: str = "disabled",
) -> tuple[list[str], str | None]:
    if not selected_ids:
        return [], "empty selection refused; provide exact EVO-n IDs"
    deduped: list[str] = []
    for raw in selected_ids:
        eid = raw.strip()
        if not re.fullmatch(r"EVO-\d+", eid):
            return [], f"invalid EVO-n token refused: {raw!r}"
        if eid not in backlog_by_id:
            return [], f"unknown EVO-n ID: {eid}"
        st = backlog_by_id[eid]["status"]
        if st in ("KILLED", "DONE"):
            return [], f"{eid} cannot be executed from status {st}"
        if eid not in deduped:
            deduped.append(eid)

    selected_set = set(deduped)
    for eid in deduped:
        item = backlog_by_id[eid]
        for dep in item.get("depends_on") or []:
            dep_item = backlog_by_id.get(dep)
            if dep_item is None:
                return [], f"{eid} depends on unknown {dep}"
            if dep_item["status"] != "DONE" and dep not in selected_set:
                return [], f"{eid} missing dependency {dep} in approved batch"
        gate = evaluate_evolve_bmad_gate(
            bmad_mode,
            item["track"],
            item.get("bmad_prereq", "none"),
            policy_change=bool(item.get("policy_change", False)),
        )
        if gate != "PROCEED":
            return [], f"{eid}: {gate}"

    subset = [
        {
            **backlog_by_id[eid],
            "depends_on": [
                d for d in (backlog_by_id[eid].get("depends_on") or []) if d in selected_set
            ],
        }
        for eid in deduped
    ]
    ordered = [eid for wave in build_evo_waves(subset) for eid in wave]
    return ordered, None


def run_recursive_batch(
    evolve_dir: pathlib.Path,
    state: dict,
    backlog_by_id: dict[str, dict],
    selected_ids: list[str],
    executor,
    *,
    bmad_mode: str = "disabled",
) -> dict:
    ordered, err = validate_recursive_approval(
        selected_ids, backlog_by_id, bmad_mode=bmad_mode
    )
    if err is not None:
        return {"accepted": False, "error": err, "executed": [], "state": state}

    def flush() -> None:
        state_lines = ["# Persistent Evolve State"] + [
            f"- {k}: {v}" for k, v in state.items()
        ]
        (evolve_dir / "state.md").write_text(
            "\n".join(state_lines) + "\n", encoding="utf-8", newline="\n"
        )
        bl_lines = ["# Persistent Evolve Backlog"] + [
            f"| {eid} | {row['status']} | {row['track']} |"
            for eid, row in sorted(
                backlog_by_id.items(), key=lambda kv: int(kv[0].split("-")[1])
            )
        ]
        (evolve_dir / "backlog.md").write_text(
            "\n".join(bl_lines) + "\n", encoding="utf-8", newline="\n"
        )

    for eid in ordered:
        backlog_by_id[eid]["status"] = "APPROVED"
    state["approved_batch"] = ", ".join(ordered)
    flush()

    executed: list[str] = []
    for eid in ordered:
        backlog_by_id[eid]["status"] = "IN_PROGRESS"
        state["status"] = "IN_PROGRESS"
        state["current_evo"] = eid
        flush()
        outcome = executor(eid)
        executed.append(eid)
        if outcome == "DONE":
            backlog_by_id[eid]["status"] = "DONE"
            state["current_evo"] = "none"
            flush()
        elif outcome == "BLOCKED":
            backlog_by_id[eid]["status"] = "BLOCKED"
            state["status"] = "BLOCKED"
            state["blocked_reason"] = f"{eid} inner run BLOCKED"
            flush()
            return {"accepted": True, "error": None, "executed": executed, "state": state}
        elif outcome == "USER_STOP":
            backlog_by_id[eid]["status"] = "BLOCKED"
            state["status"] = "STOPPED"
            state["blocked_reason"] = f"operator stop during {eid}"
            flush()
            return {"accepted": True, "error": None, "executed": executed, "state": state}
        else:
            raise ValueError(f"unexpected executor outcome: {outcome!r}")

    state["approved_batch"] = "none"
    state["current_evo"] = "none"
    state["re_audit_pending"] = True
    state["status"] = "AWAITING_APPROVAL"
    flush()
    return {"accepted": True, "error": None, "executed": executed, "state": state}


def start_reaudit_round(state: dict, *, human_confirmed: bool) -> str:
    if not state.get("re_audit_pending"):
        return "NO_REAUDIT_PENDING"
    if not human_confirmed:
        return "AWAITING_CONFIRMATION"
    state["round"] = int(state["round"]) + 1
    state["re_audit_pending"] = False
    state["status"] = "IN_PROGRESS"
    return "STARTED"


def hash_files(root: pathlib.Path, rel_paths: list[str]) -> dict[str, str]:
    return {
        rel: hashlib.sha256((root / rel).read_bytes()).hexdigest()
        for rel in rel_paths
    }


def extract_assigned_list(source_text: str, var_name: str) -> list[str]:
    tree = ast.parse(source_text)
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name) and target.id == var_name:
                    val = ast.literal_eval(node.value)
                    if isinstance(val, list):
                        return val
    raise AssertionError(f"list assignment {var_name!r} not found")


def extract_validate_yml_python(yml_text: str) -> str:
    m = re.search(r"python3 -I - <<'PY'\n(.*?)\n\s+PY\b", yml_text, re.S)
    assert m is not None, "inline python3 -I heredoc missing in validate.yml"
    lines = m.group(1).splitlines()
    non_empty = [ln for ln in lines if ln.strip()]
    indent = min(len(ln) - len(ln.lstrip(" ")) for ln in non_empty)
    return "\n".join(ln[indent:] if len(ln) >= indent else "" for ln in lines)


# ---------------------------------------------------------------------------
# 11 Verification Matrix tests (REQ-1..REQ-12)
# ---------------------------------------------------------------------------


def test_evolve_skill_frontmatter_and_hygiene_contract():
    raw = read_repo_bytes("skills/persistent-evolve/SKILL.md")
    assert not raw.startswith(b"\xef\xbb\xbf"), "UTF-8 BOM forbidden"
    assert b"\r" not in raw, "LF endings required"
    text = raw.decode("utf-8")
    assert "\u2014" not in text, "literal U+2014 em dash forbidden"
    assert "Copyright (c) 2026 JG Systems Consulting Ltd" in text[:1024]
    assert "SPDX-License-Identifier: MPL-2.0" in text[:1024]
    assert RX_BANNED_TOOLS.search(text) is None, "banned internal tool name found"
    for rx in RX_LOCAL_PATHS:
        assert rx.search(text) is None, f"machine-local path matched {rx.pattern}"

    fm, _keys, body = parse_frontmatter(text)
    assert fm.get("name") == "persistent-evolve"
    assert re.fullmatch(r"[a-z][a-z0-9-]*", fm["name"]) is not None
    assert fm.get("description", "").strip() != ""
    hint = fm.get("argument-hint", "")
    for token in ("recursive", "--focus", "--with-market", "--out", "no-lifecycle|with-lifecycle", "no-bmad"):
        assert token in hint, f"argument-hint missing {token}"

    for heading in (
        "## When to use",
        "## Prerequisites",
        "## Phase 1: Archetype Detection and Capability Inventory",
        "## Phase 2: Five Read-Only Specialist Lenses and Optional Market Pass",
        "## Phase 3: Independent Adversarial Challenger",
        "## Phase 4: Elevate-First Scoring, Priority Tiers, and Dependency DAG",
        "## Phase 5: Planning-Ready Report, Persistent Backlog, and Guarded",
        "## Phase 6: Report-Only Exit vs Batch-Approved Recursive Loop",
        "## Lifecycle and BMAD Interoperability",
        "## Exit Gate",
    ):
        assert heading in body, f"missing normative section: {heading}"


def test_persistent_mode_thin_hook_contract():
    raw = read_repo_bytes("skills/persistent-mode/SKILL.md")
    assert not raw.startswith(b"\xef\xbb\xbf")
    assert b"\r" not in raw, "skills/persistent-mode/SKILL.md must remain LF"
    assert len(raw) < 76_800, f"file size {len(raw)} >= 76800 bytes (75 KiB cap)"
    text = raw.decode("utf-8")
    assert "\u2014" not in text

    fm, _keys, body = parse_frontmatter(text)
    assert "evolve [flags] | recursive [flags] | " in fm.get("argument-hint", "")

    status_marker = "**Read-only status (before Phase 0):**"
    trivial_marker = "1. **Trivial skip:**"
    hook_marker = "**Opt-in capability evolution (before Phase 0):**"
    assert status_marker in body and trivial_marker in body
    after_status = body.split(status_marker, 1)[1]
    between = after_status.split(trivial_marker, 1)[0]
    assert hook_marker in between, "thin hook must sit between status branch and 1. Trivial skip"

    hook_block = between.split(hook_marker, 1)[1]
    hook_lines = [ln for ln in (hook_marker + hook_block).splitlines() if ln.strip()]
    assert 1 <= len(hook_lines) <= 5, f"thin hook has {len(hook_lines)} non-empty lines (> 5)"

    hook_text = "\n".join(hook_lines)
    for tok in (
        "evolve",
        "recursive",
        "persistent-evolve",
        "force",
        "Phase 0 steps 1-6",
        "mirroring `status` precedence rules",
        "ONLY when the first argument token is `evolve` or `recursive`",
        "recognized `persistent-evolve` flag",
        "--focus <area>",
        "--with-market",
        "--out <path>",
        "no-lifecycle",
        "with-lifecycle",
        "no-bmad",
        "ordinary non-flag task text",
        "/persistent-mode recursive descent parser",
        "/persistent-mode evolve auth schema",
        "falls through to Phase 0 as an ordinary task",
    ):
        assert tok in hook_text, f"thin hook missing {tok}"

    # Pre-Phase-0 dispatch routing simulation (F-5)
    for routed in (
        "/persistent-mode evolve",
        "/persistent-mode recursive",
        "/persistent-mode evolve --with-market",
        "/persistent-mode evolve --focus api --with-market",
        "/persistent-mode recursive --out reports/evolve.md",
        "/persistent-mode evolve recursive --focus billing no-lifecycle no-bmad",
    ):
        assert route_persistent_mode_invocation(routed) == "persistent-evolve", routed
    for fallthrough in (
        "/persistent-mode recursive descent parser",
        "/persistent-mode evolve auth schema",
        "/persistent-mode evolve force",
        "/persistent-mode recursive --with-market force",
        "/persistent-mode fix recursive parser bug",
        "/persistent-mode add evolve endpoint",
        "/persistent-mode evolve --focus",
        "/persistent-mode status all",
    ):
        assert route_persistent_mode_invocation(fallthrough) == "phase_0", fallthrough

    # Default Stage 1-7 contracts remain untouched
    for contract in (
        "## Stage Skills (7-Stage Circle)",
        "## Stage 4 wave execution",
        "## Lifecycle documents",
        "## BMAD interoperability",
    ):
        assert contract in body, contract


def test_archetype_detection_and_capability_inventory_contract(tmp_path: pathlib.Path):
    skill_md = read_repo_text("skills/persistent-evolve/SKILL.md")
    for arch in ARCHETYPES:
        assert f"`{arch}`" in skill_md, f"archetype `{arch}` missing from SKILL.md"
    for token in ("`CAP-1`", "`file:line`", "`file:start-end`"):
        assert token in skill_md, token

    # 1. web/mobile app
    web_repo = tmp_path / "web_app"
    web_repo.mkdir()
    (web_repo / "package.json").write_text(json.dumps({"dependencies": {"expo": "52.0.0"}}), encoding="utf-8")
    (web_repo / "app.config.ts").write_text("export default { name: 'demo' };\n", encoding="utf-8")
    assert detect_archetypes(web_repo) == ["web/mobile app"]

    # 2. CLI
    cli_repo = tmp_path / "cli_tool"
    cli_repo.mkdir()
    (cli_repo / "pyproject.toml").write_text('[project.scripts]\nmytool = "mytool:main"\n', encoding="utf-8")
    assert detect_archetypes(cli_repo) == ["CLI"]

    # 3. API/service
    api_repo = tmp_path / "api_svc"
    (api_repo / "routes").mkdir(parents=True)
    (api_repo / "openapi.yaml").write_text("openapi: 3.1.0\n", encoding="utf-8")
    assert detect_archetypes(api_repo) == ["API/service"]

    # 4. library/SDK
    sdk_repo = tmp_path / "lib_sdk"
    sdk_repo.mkdir()
    (sdk_repo / "package.json").write_text(
        json.dumps({"name": "demo-sdk", "exports": {".": "./dist/index.js"}}), encoding="utf-8"
    )
    assert detect_archetypes(sdk_repo) == ["library/SDK"]

    # 5. MCP server
    mcp_repo = tmp_path / "mcp_srv"
    mcp_repo.mkdir()
    (mcp_repo / "mcp_server.py").write_text("def serve(): pass\n", encoding="utf-8")
    assert detect_archetypes(mcp_repo) == ["MCP server"]

    # 6. skill pack
    pack_repo = tmp_path / "skill_pack"
    (pack_repo / "skills" / "demo").mkdir(parents=True)
    (pack_repo / "skills" / "demo" / "SKILL.md").write_text("---\nname: demo\n---\n", encoding="utf-8")
    assert detect_archetypes(pack_repo) == ["skill pack"]

    # 7. hybrid (CLI + skill pack)
    hybrid_repo = tmp_path / "hybrid_repo"
    (hybrid_repo / "skills" / "demo").mkdir(parents=True)
    (hybrid_repo / "skills" / "demo" / "SKILL.md").write_text("---\nname: demo\n---\n", encoding="utf-8")
    (hybrid_repo / "install.py").write_text("import argparse\n", encoding="utf-8")
    hybrid_detected = detect_archetypes(hybrid_repo)
    assert "hybrid" in hybrid_detected and "CLI" in hybrid_detected and "skill pack" in hybrid_detected

    # Live repository detects as hybrid (CLI + skill pack)
    live_arch = detect_archetypes(repo_root())
    assert "hybrid" in live_arch and "skill pack" in live_arch and "CLI" in live_arch

    # Grounded CAP-n inventory validation
    (cli_repo / "mytool.py").write_text("def main():\n    return 0\n", encoding="utf-8")
    valid_caps = [
        {
            "id": "CAP-1",
            "title": "CLI entrypoint",
            "summary": "Runs the main command.",
            "archetypes": ["CLI"],
            "citations": ["mytool.py:1-2"],
        }
    ]
    assert validate_capability_inventory(cli_repo, valid_caps) == []

    # Rejects missing file, out-of-range lines, empty citations, and uncited capabilities
    bad_caps = [
        {
            "id": "CAP-1",
            "title": "Phantom",
            "summary": "Broken lines.",
            "archetypes": ["CLI"],
            "citations": ["mytool.py:1-99", "missing.py:1"],
        },
        {
            "id": "CAP-2",
            "title": "Uncited",
            "summary": "No anchors.",
            "archetypes": ["CLI"],
            "citations": [],
        },
    ]
    errs = validate_capability_inventory(cli_repo, bad_caps)
    assert any("out-of-range" in e for e in errs)
    assert any("missing cited file" in e for e in errs)
    assert any("missing citations" in e for e in errs)


def test_lenses_challenger_and_bounded_market_contract(tmp_path: pathlib.Path):
    skill_md = read_repo_text("skills/persistent-evolve/SKILL.md")
    for tok in (
        "`outcome`",
        "`depth`",
        "`leverage`",
        "`experience`",
        "`enabler`",
        "honest_zero_reason",
        "parallel_subagents",
        "single_subagent",
        "inline",
        "lens-<name>.md",
        "(capability, scope_signature)",
        "--with-market",
        "<= 6",
        "<= 4",
        "<= 3",
        "lens-market.md",
        '"lens": "market"',
        '"urls"',
    ):
        assert tok in skill_md, tok

    # Path (a) vs Path (b) audit_mode
    assert select_audit_mode(has_parallel_dispatch=True, via_pm_evolve=False) == "parallel_subagents"
    assert select_audit_mode(has_parallel_dispatch=False, via_pm_evolve=True) == "single_subagent"
    assert select_audit_mode(has_parallel_dispatch=False, via_pm_evolve=False) == "inline"

    # Seed repo files for disk citation verification
    (tmp_path / "src").mkdir()
    (tmp_path / "src" / "billing.py").write_text(
        "def charge(amount):\n    return amount\n\ndef refund(amount):\n    return -amount\n",
        encoding="utf-8",
    )

    # Lens JSON schema + honest-zero checks
    honest_zero = {"lens": "experience", "honest_zero_reason": "CLI ergonomics already verified", "proposals": []}
    assert validate_lens_payload(honest_zero) == []
    bad_zero = {"lens": "experience", "honest_zero_reason": None, "proposals": []}
    assert any("honest_zero_reason" in e for e in validate_lens_payload(bad_zero))
    bad_lens = {"lens": "invented", "honest_zero_reason": "n/a", "proposals": []}
    assert any("invalid lens name" in e for e in validate_lens_payload(bad_lens))

    # Build 5-lens payloads exercising dedupe, phantom kill, bloat kill, churn kill, upgrade-vs-new
    payloads = [
        {
            "lens": "outcome",
            "honest_zero_reason": None,
            "proposals": [
                {
                    "id_hint": "OUT-1",
                    "capability": "CAP-1",
                    "scope_signature": "billing-idempotency",
                    "track": "[ENHANCE]",
                    "title": "Add idempotency key to charge()",
                    "why": "Prevents duplicate charges on retry",
                    "citations": ["src/billing.py:1-2"],
                    "impact": 4,
                    "confidence": 3,
                    "effort": 2,
                    "blast_radius": "src/billing.py",
                    "depends_on": [],
                    "bmad_prereq": "none",
                },
                {
                    "id_hint": "OUT-2",
                    "capability": "CAP-1",
                    "scope_signature": "phantom-ref",
                    "track": "[ENHANCE]",
                    "title": "Fix nonexistent module",
                    "why": "Invalid citation test",
                    "citations": ["src/does_not_exist.py:10"],
                    "impact": 4,
                    "confidence": 2,
                    "effort": 2,
                    "blast_radius": "none",
                    "depends_on": [],
                    "bmad_prereq": "none",
                },
            ],
        },
        {
            "lens": "depth",
            "honest_zero_reason": None,
            "proposals": [
                {
                    "id_hint": "DEP-1",
                    "capability": "CAP-1",
                    "scope_signature": "billing-idempotency",
                    "track": "[ENHANCE]",
                    "title": "Guard charge retries with idempotency store",
                    "why": "Eliminates double-billing edge case",
                    "citations": ["src/billing.py:1-5"],
                    "impact": 4,
                    "confidence": 3,
                    "effort": 2,
                    "blast_radius": "src/billing.py",
                    "depends_on": [],
                    "bmad_prereq": "none",
                },
                {
                    "id_hint": "DEP-2",
                    "capability": "CAP-1",
                    "scope_signature": "bloat-wrapper",
                    "track": "[NEW]",
                    "title": "Abstract factory hierarchy",
                    "why": "Speculative abstraction",
                    "citations": ["src/billing.py:1"],
                    "impact": 2,
                    "confidence": 1,
                    "effort": 4,
                    "blast_radius": "src/billing.py",
                    "depends_on": [],
                    "bmad_prereq": "none",
                    "speculative_bloat": True,
                },
            ],
        },
        {
            "lens": "leverage",
            "honest_zero_reason": None,
            "proposals": [
                {
                    "id_hint": "LEV-1",
                    "capability": "CAP-1",
                    "scope_signature": "refund-audit-hook",
                    "track": "[NEW]",
                    "title": "New audit service for refunds",
                    "why": "Can extend existing refund() directly",
                    "citations": ["src/billing.py:4-5"],
                    "impact": 3,
                    "confidence": 2,
                    "effort": 2,
                    "blast_radius": "src/billing.py",
                    "depends_on": [],
                    "bmad_prereq": "none",
                    "new_scope_justified": False,
                    "downgrade_track": "[CONNECT]",
                },
            ],
        },
        honest_zero,
        {
            "lens": "enabler",
            "honest_zero_reason": None,
            "proposals": [
                {
                    "id_hint": "ENA-1",
                    "capability": "CAP-1",
                    "scope_signature": "rename-locals",
                    "track": "[ENHANCE]",
                    "title": "Rename local variables cosmetically",
                    "why": "Style preference only",
                    "citations": ["src/billing.py:2"],
                    "impact": 1,
                    "confidence": 3,
                    "effort": 1,
                    "blast_radius": "src/billing.py",
                    "depends_on": [],
                    "bmad_prereq": "none",
                    "churn_without_outcome": True,
                },
            ],
        },
    ]
    for p in payloads:
        assert validate_lens_payload(p) == [], p["lens"]

    # Bounded --with-market checks (OFF by default)
    assert MARKET_DEFAULT_ENABLED is False
    assert validate_market_pass() == []
    assert any("OFF" in e for e in validate_market_pass(queries=["q1"]))
    valid_market = [
        {
            "id_hint": "MKT-1",
            "capability": "CAP-1",
            "scope_signature": "stripe-idempotency-header",
            "track": "[ENHANCE]",
            "title": "Adopt standard idempotency header format",
            "why": "Matches industry retry contract",
            "citations": ["src/billing.py:1-2"],
            "urls": ["https://example.org/idempotency"],
            "impact": 3,
            "confidence": 2,
            "effort": 2,
            "blast_radius": "src/billing.py",
            "depends_on": [],
            "bmad_prereq": "none",
        }
    ]
    assert (
        validate_market_pass(
            with_market=True,
            queries=[f"q{i}" for i in range(6)],
            sources=[f"https://example.org/s{i}" for i in range(4)],
            proposals=valid_market,
        )
        == []
    )
    assert any(
        "query cap" in e
        for e in validate_market_pass(with_market=True, queries=[f"q{i}" for i in range(7)])
    )
    assert any(
        "source cap" in e
        for e in validate_market_pass(
            with_market=True, sources=[f"https://example.org/s{i}" for i in range(5)]
        )
    )
    assert any(
        "proposal cap" in e
        for e in validate_market_pass(with_market=True, proposals=valid_market * 4)
    )
    assert any(
        "URL citation" in e
        for e in validate_market_pass(
            with_market=True,
            proposals=[{**valid_market[0], "urls": []}],
        )
    )

    # lens-market.md JSON payload schema checks (F-12)
    valid_market_payload = {
        "lens": "market",
        "honest_zero_reason": None,
        "proposals": valid_market,
    }
    assert validate_market_payload(valid_market_payload) == []
    assert validate_market_payload(
        {"lens": "market", "honest_zero_reason": "No grounded external gap found", "proposals": []}
    ) == []
    assert any(
        "invalid market lens" in e
        for e in validate_market_payload({"lens": "outcome", "honest_zero_reason": None, "proposals": valid_market})
    )
    assert any(
        "URL citation" in e
        for e in validate_market_payload(
            {
                "lens": "market",
                "honest_zero_reason": None,
                "proposals": [{**valid_market[0], "urls": []}],
            }
        )
    )
    assert any(
        "URL citation" in e
        for e in validate_market_payload(
            {
                "lens": "market",
                "honest_zero_reason": None,
                "proposals": [{**valid_market[0], "urls": ["ftp://example.org/bad"]}],
            }
        )
    )
    assert any(
        "proposal cap" in e
        for e in validate_market_payload(
            {"lens": "market", "honest_zero_reason": None, "proposals": valid_market * 4}
        )
    )

    result = run_challenger(tmp_path, payloads, market_proposals=valid_market)
    survivors = {s["scope_signature"]: s for s in result["survivors"]}
    ledger_reasons = {(r["disposition"], r["reason"]) for r in result["ledger"]}

    assert "billing-idempotency" in survivors
    assert survivors["billing-idempotency"]["leverage"] == 2  # corroborated by outcome + depth
    assert sorted(survivors["billing-idempotency"]["lenses"]) == ["depth", "outcome"]
    assert survivors["refund-audit-hook"]["track"] == "[CONNECT]"
    assert survivors["refund-audit-hook"]["scope_expansion"] is False
    assert "stripe-idempotency-header" in survivors
    assert "phantom-ref" not in survivors
    assert "bloat-wrapper" not in survivors
    assert "rename-locals" not in survivors

    assert ("KILLED", "unverified_citation") in ledger_reasons
    assert ("KILLED", "speculative_bloat") in ledger_reasons
    assert ("KILLED", "churn_without_outcome") in ledger_reasons
    assert ("MERGED", "merged_duplicate") in ledger_reasons


def test_track_tags_scoring_tiebreakers_and_tiers():
    skill_md = read_repo_text("skills/persistent-evolve/SKILL.md")
    for tok in (
        "`[ENHANCE]`",
        "`[CONNECT]`",
        "`[NEW]`",
        "1.20",
        "1.15",
        "1.00",
        "score = round((I * L * C * T) / E, 2)",
        "`Now`",
        "`Next`",
        "`Later`",
        "`Deferred/Killed`",
        "Rank surviving proposals by priority tier first (`Now` > `Next` > `Later` > `Deferred/Killed`), then descending `score` within each tier.",
    ):
        assert tok in skill_md, tok

    # Exact elevate-first multiplier assertions
    assert TRACK_MULTIPLIERS == {"[ENHANCE]": 1.20, "[CONNECT]": 1.15, "[NEW]": 1.00}
    assert score_proposal(4, 2, 2, 2, "[ENHANCE]") == 9.60
    assert score_proposal(4, 2, 2, 2, "[CONNECT]") == 9.20
    assert score_proposal(4, 2, 2, 2, "[NEW]") == 8.00
    assert score_proposal(5, 3, 3, 2, "[NEW]") == 22.50

    with pytest.raises(ValueError):
        score_proposal(4, 2, 2, 2, "[INVALID]")
    with pytest.raises(ValueError):
        score_proposal(6, 2, 2, 2, "[ENHANCE]")

    # Track tag + scope_expansion flag rules
    assert validate_track_and_scope_flag({"track": "[ENHANCE]", "scope_expansion": False}) == []
    assert validate_track_and_scope_flag({"track": "[CONNECT]", "scope_expansion": False}) == []
    assert validate_track_and_scope_flag({"track": "[NEW]", "scope_expansion": True}) == []
    assert validate_track_and_scope_flag({"track": "[NEW]", "scope_expansion": False}) != []
    assert validate_track_and_scope_flag({"track": "[ENHANCE]", "scope_expansion": True}) != []

    # Elevate-first beats equal-raw [NEW]
    assert score_proposal(4, 2, 2, 2, "[ENHANCE]") > score_proposal(4, 2, 2, 2, "[CONNECT]") > score_proposal(4, 2, 2, 2, "[NEW]")

    # 5-step deterministic tie-breakers at equal score within the same tier
    # 1) Track priority: [ENHANCE] > [CONNECT] > [NEW]
    track_ties = [
        {"evo_id": "EVO-1", "tier": "Next", "score": 6.00, "track": "[NEW]", "impact": 3, "effort": 1, "confidence": 2},
        {"evo_id": "EVO-2", "tier": "Next", "score": 6.00, "track": "[CONNECT]", "impact": 3, "effort": 1, "confidence": 2},
        {"evo_id": "EVO-3", "tier": "Next", "score": 6.00, "track": "[ENHANCE]", "impact": 3, "effort": 1, "confidence": 2},
    ]
    assert [x["evo_id"] for x in sorted(track_ties, key=proposal_rank_key)] == [
        "EVO-3",
        "EVO-2",
        "EVO-1",
    ]
    # Real formula equal-score tie: [ENHANCE](5,1,1,1)=6.00 vs [NEW](3,2,1,1)=6.00
    enh_six = score_proposal(5, 1, 1, 1, "[ENHANCE]")
    new_six = score_proposal(3, 2, 1, 1, "[NEW]")
    assert enh_six == new_six == 6.00
    real_tie = [
        {"evo_id": "EVO-1", "tier": "Next", "score": new_six, "track": "[NEW]", "impact": 3, "effort": 1, "confidence": 1},
        {"evo_id": "EVO-2", "tier": "Next", "score": enh_six, "track": "[ENHANCE]", "impact": 5, "effort": 1, "confidence": 1},
    ]
    assert [x["evo_id"] for x in sorted(real_tie, key=proposal_rank_key)] == ["EVO-2", "EVO-1"]

    # 2) Higher I, 3) Lower E, 4) Higher C, 5) Lower numeric EVO-n (EVO-2 < EVO-10)
    stat_ties = [
        {"evo_id": "EVO-10", "tier": "Next", "score": 4.80, "track": "[ENHANCE]", "impact": 4, "effort": 2, "confidence": 2},
        {"evo_id": "EVO-2", "tier": "Next", "score": 4.80, "track": "[ENHANCE]", "impact": 4, "effort": 2, "confidence": 2},
        {"evo_id": "EVO-5", "tier": "Next", "score": 4.80, "track": "[ENHANCE]", "impact": 4, "effort": 2, "confidence": 3},
        {"evo_id": "EVO-6", "tier": "Next", "score": 4.80, "track": "[ENHANCE]", "impact": 4, "effort": 1, "confidence": 1},
        {"evo_id": "EVO-7", "tier": "Next", "score": 4.80, "track": "[ENHANCE]", "impact": 2, "effort": 1, "confidence": 3},
    ]
    assert [x["evo_id"] for x in sorted(stat_ties, key=proposal_rank_key)] == [
        "EVO-6",  # same track, I=4, lower E=1
        "EVO-5",  # I=4, E=2, higher C=3
        "EVO-2",  # I=4, E=2, C=2, numeric 2 < 10
        "EVO-10",
        "EVO-7",  # lower I=2
    ]

    # TIER_ORDER precedes -score (F-7): higher-score Next (9.0, C==1) sorts BEHIND Now (8.0, I=4, C=2)
    next_high_score = score_proposal(5, 3, 1, 2, "[ENHANCE]")
    now_lower_score = score_proposal(4, 2, 2, 2, "[NEW]")
    assert next_high_score == 9.00 and now_lower_score == 8.00
    next_tier, _ = classify_tier(survived=True, score=next_high_score, impact=5, confidence=1)
    now_tier, _ = classify_tier(survived=True, score=now_lower_score, impact=4, confidence=2)
    assert next_tier == "Next" and now_tier == "Now"
    tier_precedence = [
        {
            "evo_id": "EVO-1",
            "tier": next_tier,
            "score": next_high_score,
            "track": "[ENHANCE]",
            "impact": 5,
            "effort": 2,
            "confidence": 1,
            "depends_on": [],
        },
        {
            "evo_id": "EVO-2",
            "tier": now_tier,
            "score": now_lower_score,
            "track": "[NEW]",
            "impact": 4,
            "effort": 2,
            "confidence": 2,
            "depends_on": [],
        },
    ]
    assert [x["evo_id"] for x in sorted(tier_precedence, key=proposal_rank_key)] == [
        "EVO-2",
        "EVO-1",
    ]
    assert build_evo_waves(tier_precedence) == [["EVO-2", "EVO-1"]]

    all_four_tiers = [
        {"evo_id": "EVO-1", "tier": "Deferred/Killed", "score": 12.00, "track": "[ENHANCE]", "impact": 5, "effort": 1, "confidence": 3},
        {"evo_id": "EVO-2", "tier": "Later", "score": 3.50, "track": "[ENHANCE]", "impact": 3, "effort": 1, "confidence": 3},
        {"evo_id": "EVO-3", "tier": "Next", "score": 10.00, "track": "[ENHANCE]", "impact": 5, "effort": 1, "confidence": 1},
        {"evo_id": "EVO-4", "tier": "Now", "score": 8.00, "track": "[NEW]", "impact": 4, "effort": 2, "confidence": 2},
    ]
    assert [x["evo_id"] for x in sorted(all_four_tiers, key=proposal_rank_key)] == [
        "EVO-4",
        "EVO-3",
        "EVO-2",
        "EVO-1",
    ]

    # Priority tiers
    assert classify_tier(survived=True, score=22.50, impact=5, confidence=3) == ("Now", "PROPOSED")
    assert classify_tier(survived=True, score=9.60, impact=4, confidence=2) == ("Now", "PROPOSED")
    assert classify_tier(survived=True, score=9.60, impact=4, confidence=1) == ("Next", "PROPOSED")
    assert classify_tier(survived=True, score=8.40, impact=2, confidence=3) == ("Next", "PROPOSED")
    assert classify_tier(survived=True, score=9.60, impact=4, confidence=3, unresolved_prereq=True) == ("Next", "PROPOSED")
    assert classify_tier(survived=True, score=5.40, impact=3, confidence=2) == ("Next", "PROPOSED")
    assert classify_tier(survived=True, score=2.40, impact=2, confidence=2) == ("Later", "PROPOSED")
    assert classify_tier(survived=True, score=1.20, impact=1, confidence=1) == ("Deferred/Killed", "DEFERRED")
    assert classify_tier(survived=False, score=9.60, impact=4, confidence=3) == ("Deferred/Killed", "KILLED")


def test_evolve_artifacts_dag_waves_and_out_path_guard(tmp_path: pathlib.Path):
    skill_md = read_repo_text("skills/persistent-evolve/SKILL.md")
    agent_md = read_repo_text("agents/pm-evolve.md")
    for tok in (
        ".persistent-mode/evolve/<slug>/",
        "report-<YYYY-MM-DD>-r<N>.md",
        "backlog.md",
        "## Planning Cards",
        "## Killed and Merged Ledger",
        *BACKLOG_STATUSES,
        # F-4 & F-8: direct SKILL.md --out guard clauses
        "repository-relative paths only",
        "POSIX absolute paths",
        "Windows drive-letter paths",
        "UNC paths",
        "every raw path segment",
        "BEFORE normalizing",
        "Windows junction",
        "reports/link_dir/../escape.md",
        "parent traversal escaping the repository root",
        "`.git/`",
        "`docs/lifecycle/`",
        "`_bmad-output/planning-artifacts/`",
        "`.ael/`",
        "ONLY to the normalized repository-relative path",
        # F-11: Round-1 ledger-only kills vs re-audit KILLED and R > 1 reconciliation
        "Round-1 Challenger kills land ONLY in `## Killed and Merged Ledger` and consume zero `EVO-n` IDs",
        "Backlog status `KILLED` applies to previously registered `EVO-n` rows invalidated or killed during a re-audit round (`R > 1`)",
        "Reconcile surviving round-`R` proposals against existing `PROPOSED` and `APPROVED` rows by normalized `(capability, scope_signature)`",
        # F-12: .persistent-mode/evolve/ scan exclusion & lens-market.md schema
        "non-lifecycle-writing audit state excluded from `persistent-mode` Phase 0 single-writer `.persistent-mode/` scans and `/persistent-mode status all` run scans",
        "lens-market.md",
        '"lens": "market"',
        '"urls"',
    ):
        assert tok in skill_md, f"SKILL.md missing: {tok}"

    for tok in (
        "repository-relative `--out <path>`",
        "absolute paths",
        "UNC",
        "parent traversal escaping the repository root",
        "`.git/`",
        "`docs/lifecycle/`",
        "`_bmad-output/planning-artifacts/`",
        "`.ael/`",
        "Windows junctions",
        "every raw path segment",
        "BEFORE normalizing",
        "writing ONLY to the normalized repository-relative path",
    ):
        assert tok in agent_md, f"agents/pm-evolve.md missing: {tok}"

    # Acyclic DAG + topological waves
    items = [
        {
            "evo_id": "EVO-1",
            "title": "Harden billing retries",
            "track": "[ENHANCE]",
            "scope_expansion": False,
            "tier": "Now",
            "score": 9.60,
            "impact": 4,
            "leverage": 2,
            "confidence": 2,
            "effort": 2,
            "effort_size": "S",
            "capability": "CAP-1",
            "why": "Stop duplicate charges",
            "citations": ["src/billing.py:1-2"],
            "blast_radius": "src/billing.py",
            "depends_on": [],
            "bmad_prereq": "none",
            "status": "PROPOSED",
        },
        {
            "evo_id": "EVO-2",
            "title": "Connect billing retries to alerts",
            "track": "[CONNECT]",
            "scope_expansion": False,
            "tier": "Next",
            "score": 6.90,
            "impact": 3,
            "leverage": 2,
            "confidence": 2,
            "effort": 2,
            "effort_size": "S",
            "capability": "CROSS-CAP",
            "why": "Surface retry storms immediately",
            "citations": ["src/billing.py:1-2"],
            "blast_radius": "src/billing.py, src/alerts.py",
            "depends_on": ["EVO-1"],
            "bmad_prereq": "none",
            "status": "PROPOSED",
        },
    ]
    waves = build_evo_waves(items)
    assert waves == [["EVO-1"], ["EVO-2"]]
    items[0]["wave"] = 1
    items[1]["wave"] = 2

    # Cycle rejection and unknown dependency rejection
    cyclic = [
        {**items[0], "depends_on": ["EVO-2"]},
        {**items[1], "depends_on": ["EVO-1"]},
    ]
    with pytest.raises(ValueError, match="cycle"):
        build_evo_waves(cyclic)
    with pytest.raises(ValueError, match="unknown dependency"):
        build_evo_waves([{**items[0], "depends_on": ["EVO-99"]}])

    # Emit round 1 artifacts + validated --out export
    evolve_dir = emit_evolve_artifacts(
        tmp_path,
        "billing",
        round_num=1,
        date_str="2026-12-29",
        state={
            "slug": "billing",
            "mode": "report-only",
            "round": 1,
            "status": "REPORT_READY",
        },
        caps=[
            {
                "id": "CAP-1",
                "title": "Billing",
                "archetypes": ["API/service"],
                "citations": ["src/billing.py:1-2"],
            }
        ],
        proposals=items,
        waves=waves,
        ledger=[
            {
                "lens": "depth",
                "title": "Abstract factory hierarchy",
                "disposition": "KILLED",
                "reason": "speculative_bloat",
            }
        ],
        lens_payloads=[{"lens": name, "honest_zero_reason": "ok", "proposals": []} for name in LENS_NAMES],
        backlog_rows=items,
        out_path="reports/evolve-billing.md",
    )
    for expected_file in (
        "state.md",
        "report.md",
        "report-2026-12-29-r1.md",
        "backlog.md",
        *(f"lens-{n}.md" for n in LENS_NAMES),
    ):
        assert (evolve_dir / expected_file).is_file(), expected_file
    report_txt = (evolve_dir / "report.md").read_text(encoding="utf-8")
    for field in (
        "## Capability Inventory",
        "## Prioritized Proposals",
        "## Dependency DAG and Implementation Waves",
        "## Planning Cards",
        "WHY / Expected User Outcome:",
        "Grounded Citations:",
        "Effort Sizing & Blast Radius:",
        "Dependencies & Wave:",
        "BMAD Prerequisite:",
        "Handoff Prompt:",
        "## Killed and Merged Ledger",
    ):
        assert field in report_txt, field
    assert (tmp_path / "reports" / "evolve-billing.md").read_text(encoding="utf-8") == report_txt

    # Round-1 Challenger kills stay ledger-only (zero EVO-n IDs consumed; F-11)
    r1_survivor = {
        **items[0],
        "evo_id": None,
        "scope_signature": "harden-billing-retries",
        "status": "PROPOSED",
    }
    r1_only = merge_backlog([], [r1_survivor], round_num=1)
    assert [(r["evo_id"], r["status"]) for r in r1_only] == [("EVO-1", "PROPOSED")]
    with pytest.raises(ValueError, match="ledger-only"):
        merge_backlog([], [{**r1_survivor, "status": "KILLED"}], round_num=1)

    # Round 2 backlog preserves DONE/KILLED rows, reconciles PROPOSED/APPROVED by
    # normalized (capability, scope_signature) without minting duplicates, transitions
    # previously registered re-audit kills to KILLED without renumbering, and allocates
    # fresh monotonic IDs only for genuinely new candidates (F-11)
    r1_backlog = [
        {**items[0], "evo_id": "EVO-1", "scope_signature": "harden-retries", "status": "DONE"},
        {**items[1], "evo_id": "EVO-2", "scope_signature": "retry-alerts", "status": "PROPOSED"},
        {
            **items[0],
            "evo_id": "EVO-3",
            "capability": "CAP-2",
            "scope_signature": "export-json",
            "status": "APPROVED",
            "score": 8.00,
            "tier": "Now",
        },
        {
            **items[1],
            "evo_id": "EVO-4",
            "capability": "CAP-2",
            "scope_signature": "obsolete-hook",
            "status": "PROPOSED",
        },
    ]
    r2_merged = merge_backlog(
        r1_backlog,
        [
            {
                **items[1],
                "evo_id": None,
                "scope_signature": "RETRY-ALERTS",
                "score": 9.60,
                "tier": "Now",
                "status": "PROPOSED",
            },
            {
                **items[0],
                "evo_id": None,
                "capability": "CAP-2",
                "scope_signature": "export-json",
                "score": 9.20,
                "tier": "Now",
                "status": "PROPOSED",
            },
            {
                **items[0],
                "evo_id": None,
                "capability": "CAP-2",
                "scope_signature": "webhook-signing",
                "title": "New round 2 capability",
                "status": "PROPOSED",
            },
        ],
        killed_keys={("CAP-2", "obsolete-hook")},
        round_num=2,
    )
    assert [(r["evo_id"], r["status"]) for r in r2_merged] == [
        ("EVO-1", "DONE"),
        ("EVO-2", "PROPOSED"),
        ("EVO-3", "APPROVED"),
        ("EVO-4", "KILLED"),
        ("EVO-5", "PROPOSED"),
    ]
    by_eid = {r["evo_id"]: r for r in r2_merged}
    assert by_eid["EVO-2"]["score"] == 9.60 and by_eid["EVO-2"]["tier"] == "Now"
    assert by_eid["EVO-3"]["score"] == 9.20 and by_eid["EVO-3"]["status"] == "APPROVED"
    with pytest.raises(ValueError, match="invalid backlog status"):
        merge_backlog(r1_backlog, [{**items[0], "evo_id": None, "status": "BOGUS"}])

    # .persistent-mode/evolve/ excluded from persistent-mode single-writer and status all scans (F-12)
    task_run_dir = tmp_path / ".persistent-mode" / "regular-task"
    task_run_dir.mkdir(parents=True, exist_ok=True)
    (task_run_dir / "state.md").write_text("# State\n- status: IN_PROGRESS\n", encoding="utf-8")
    scanned_runs = sorted(
        p.relative_to(tmp_path / ".persistent-mode").parts[0]
        for p in (tmp_path / ".persistent-mode").rglob("state.md")
        if p.relative_to(tmp_path / ".persistent-mode").parts[0] != "evolve"
    )
    assert scanned_runs == ["regular-task"]

    # lens-market.md emission with "lens": "market" and "urls" (F-12)
    market_payload = {
        "lens": "market",
        "honest_zero_reason": None,
        "proposals": [
            {
                "id_hint": "MKT-1",
                "capability": "CAP-1",
                "scope_signature": "retry-backoff",
                "track": "[ENHANCE]",
                "title": "Add jittered retry backoff",
                "why": "Avoids thundering herd",
                "citations": ["src/billing.py:1-2"],
                "urls": ["https://example.org/retry-backoff"],
                "impact": 3,
                "confidence": 2,
                "effort": 2,
                "blast_radius": "src/billing.py",
                "depends_on": [],
                "bmad_prereq": "none",
            }
        ],
    }
    assert validate_market_payload(market_payload) == []
    emit_evolve_artifacts(
        tmp_path,
        "billing",
        round_num=1,
        date_str="2026-12-29",
        state={"slug": "billing", "mode": "report-only", "round": 1, "status": "REPORT_READY"},
        caps=[{"id": "CAP-1", "title": "Billing", "archetypes": ["API/service"], "citations": ["src/billing.py:1-2"]}],
        proposals=items,
        waves=waves,
        ledger=[],
        lens_payloads=[market_payload],
        backlog_rows=items,
        out_path="reports/unused_dir/../evolve-normalized.md",
    )
    market_file = evolve_dir / "lens-market.md"
    assert market_file.is_file()
    market_txt = market_file.read_text(encoding="utf-8")
    assert '"lens": "market"' in market_txt and '"urls"' in market_txt

    # F-4: emit_evolve_artifacts writes ONLY to normalized validated path (never raw out_path)
    assert (tmp_path / "reports" / "evolve-normalized.md").is_file()
    assert not (tmp_path / "reports" / "unused_dir").exists()

    # Guarded --out <path> refusal across absolute, drive, UNC, traversal, .git, protected boundaries,
    # ancestors, and Windows case/backslash variants (F-4)
    for refused in (
        "docs/lifecycle/report.md",
        "docs/lifecycle/",
        "docs/",
        "docs",
        "DOCS\\LIFECYCLE\\report.md",
        "_bmad-output/planning-artifacts/report.md",
        "_bmad-output/planning-artifacts/",
        "_bmad-output/",
        "_BMAD-OUTPUT\\Planning-Artifacts\\report.md",
        ".ael/report.md",
        ".AEL\\system.k",
        ".git/report.md",
        ".git/config",
        ".git",
        ".GIT\\HEAD",
        ".",
        "",
        "../outside.md",
        "reports/../../docs/lifecycle/escape.md",
        "reports/../../outside.md",
        "/abs/report.md",
        "\\abs\\report.md",
        "C" + ":\\temp\\report.md",
        "C" + ":/temp/report.md",
        "C" + ":report.md",
        "\\\\server\\share\\report.md",
        "//server/share/report.md",
    ):
        ok, _reason = validate_out_path(refused, root=tmp_path)
        assert not ok, f"should have refused --out {refused!r}"
        with pytest.raises(ValueError):
            emit_evolve_artifacts(
                tmp_path,
                "billing",
                round_num=1,
                date_str="2026-12-29",
                state={"slug": "billing", "status": "REPORT_READY"},
                caps=[{"id": "CAP-1", "title": "Billing", "archetypes": ["API/service"], "citations": ["src/billing.py:1"]}],
                proposals=items,
                waves=waves,
                ledger=[],
                lens_payloads=[],
                backlog_rows=items,
                out_path=refused,
            )
    assert (evolve_dir / "report.md").is_file()
    assert not (tmp_path / "docs" / "lifecycle" / "report.md").exists()
    assert not (tmp_path / "_bmad-output" / "planning-artifacts" / "report.md").exists()
    assert not (tmp_path / ".ael" / "report.md").exists()
    assert not (tmp_path / ".git" / "config").exists()

    # F-4: Raw-segment symlink bypass refusal BEFORE normalizing (reports/symlink_dir/../escape.md)
    def _only_symlink_dir(path_self: pathlib.Path) -> bool:
        return path_self.name == "symlink_dir"

    with mock.patch.object(pathlib.Path, "is_symlink", autospec=True, side_effect=_only_symlink_dir):
        ok, reason = validate_out_path("reports/symlink_dir/../escape.md", root=tmp_path)
        assert not ok and "symlink" in reason

    # F-4: Raw-segment Windows junction refusal via is_junction AND os.lstat st_reparse_tag == 0xA0000003
    if hasattr(pathlib.Path, "is_junction"):
        def _only_junction_dir(path_self: pathlib.Path) -> bool:
            return path_self.name == "junction_dir"

        with mock.patch.object(pathlib.Path, "is_junction", autospec=True, side_effect=_only_junction_dir):
            ok, reason = validate_out_path("reports/junction_dir/../escape.md", root=tmp_path)
            assert not ok and "junction" in reason

    class _FakeReparseStat:
        st_reparse_tag = 0xA0000003
        st_file_attributes = 0x0400

    def _fake_lstat(p):
        if pathlib.Path(p).name == "junction_dir":
            return _FakeReparseStat()
        raise FileNotFoundError(p)

    with mock.patch.object(os, "name", "nt"), mock.patch.object(
        pathlib.Path, "is_symlink", return_value=False
    ), mock.patch.object(os, "lstat", side_effect=_fake_lstat):
        patch_isj = (
            mock.patch.object(pathlib.Path, "is_junction", return_value=False)
            if hasattr(pathlib.Path, "is_junction")
            else mock.DEFAULT
        )
        patch_os_isj = (
            mock.patch.object(os.path, "isjunction", return_value=False)
            if hasattr(os.path, "isjunction")
            else mock.DEFAULT
        )
        if patch_isj is not mock.DEFAULT and patch_os_isj is not mock.DEFAULT:
            with patch_isj, patch_os_isj:
                ok, reason = validate_out_path("reports/junction_dir/../escape.md", root=tmp_path)
        elif patch_isj is not mock.DEFAULT:
            with patch_isj:
                ok, reason = validate_out_path("reports/junction_dir/../escape.md", root=tmp_path)
        else:
            ok, reason = validate_out_path("reports/junction_dir/../escape.md", root=tmp_path)
        assert not ok and "junction" in reason

    # F-4: Real NTFS junction refusal on Windows (cleaned up cleanly in finally)
    if os.name == "nt":
        outside_dir = tmp_path / "outside_target"
        outside_dir.mkdir(exist_ok=True)
        reports_dir = tmp_path / "reports"
        reports_dir.mkdir(exist_ok=True)
        real_junc = reports_dir / "real_junc"
        mk = subprocess.run(
            ["cmd", "/c", "mklink", "/J", str(real_junc), str(outside_dir)],
            capture_output=True,
            text=True,
            check=False,
        )
        if mk.returncode == 0:
            try:
                ok, reason = validate_out_path("reports/real_junc/../escape.md", root=tmp_path)
                assert not ok and "junction" in reason
            finally:
                os.rmdir(real_junc)

    # F-4: Repo root / ancestor symlink refusal
    with mock.patch.object(
        pathlib.Path,
        "is_symlink",
        autospec=True,
        side_effect=lambda path_self: path_self == tmp_path,
    ):
        ok, reason = validate_out_path("reports/clean.md", root=tmp_path)
        assert not ok and "root/ancestor" in reason


def test_report_only_and_recursive_approval_state_machine(tmp_path: pathlib.Path):
    # F-8: Direct SKILL.md assertions on Phase 6 report-only default, exact EVO-n gate,
    # sequential inner execution, BLOCKED halt, and explicit re-audit consent gate
    skill_md = read_repo_text("skills/persistent-evolve/SKILL.md")
    for tok in (
        "### Report-Only Mode",
        "status: REPORT_READY",
        "zero edits occurred to repository product code",
        "### Batch-Approved Recursive Mode",
        "status: AWAITING_APPROVAL",
        "Hard human approval gate",
        "exact `EVO-n` IDs",
        'vague "run all" shortcuts',
        "Process `approved_batch` strictly sequentially",
        "HALT IMMEDIATELY",
        "Leave every remaining item in `approved_batch` unstarted (`APPROVED`) without advancing",
        "re_audit_pending: true",
        "Never start round `R+1` automatically without explicit operator confirmation",
    ):
        assert tok in skill_md, f"SKILL.md missing Phase 6 clause: {tok}"

    # Seed product files to prove report-only leaves them completely untouched
    (tmp_path / "src").mkdir()
    (tmp_path / "src" / "app.py").write_text("VALUE = 1\n", encoding="utf-8")
    (tmp_path / "pyproject.toml").write_text("[project]\nname = 'demo'\n", encoding="utf-8")
    tracked_product = ["src/app.py", "pyproject.toml"]
    before_digests = hash_files(tmp_path, tracked_product)

    base_items = [
        {
            "evo_id": "EVO-1",
            "title": "Harden parser",
            "track": "[ENHANCE]",
            "scope_expansion": False,
            "tier": "Now",
            "score": 9.60,
            "impact": 4,
            "leverage": 2,
            "confidence": 2,
            "effort": 2,
            "effort_size": "S",
            "capability": "CAP-1",
            "why": "Avoid crash on empty input",
            "citations": ["src/app.py:1"],
            "blast_radius": "src/app.py",
            "depends_on": [],
            "bmad_prereq": "none",
            "status": "PROPOSED",
            "wave": 1,
        },
        {
            "evo_id": "EVO-2",
            "title": "Chain parser to exporter",
            "track": "[CONNECT]",
            "scope_expansion": False,
            "tier": "Next",
            "score": 6.90,
            "impact": 3,
            "leverage": 2,
            "confidence": 2,
            "effort": 2,
            "effort_size": "S",
            "capability": "CROSS-CAP",
            "why": "Remove manual export step",
            "citations": ["src/app.py:1"],
            "blast_radius": "src/app.py",
            "depends_on": ["EVO-1"],
            "bmad_prereq": "none",
            "status": "PROPOSED",
            "wave": 2,
        },
        {
            "evo_id": "EVO-3",
            "title": "Deferred polish",
            "track": "[ENHANCE]",
            "scope_expansion": False,
            "tier": "Deferred/Killed",
            "score": 1.20,
            "impact": 1,
            "leverage": 1,
            "confidence": 1,
            "effort": 1,
            "effort_size": "XS",
            "capability": "CAP-1",
            "why": "Low urgency",
            "citations": ["src/app.py:1"],
            "blast_radius": "src/app.py",
            "depends_on": [],
            "bmad_prereq": "none",
            "status": "DEFERRED",
            "wave": 1,
        },
        {
            "evo_id": "EVO-4",
            "title": "Killed bloat",
            "track": "[NEW]",
            "scope_expansion": True,
            "tier": "Deferred/Killed",
            "score": 1.00,
            "impact": 1,
            "leverage": 1,
            "confidence": 1,
            "effort": 1,
            "effort_size": "XS",
            "capability": "CAP-1",
            "why": "Rejected by challenger",
            "citations": ["src/app.py:1"],
            "blast_radius": "none",
            "depends_on": [],
            "bmad_prereq": "none",
            "status": "KILLED",
            "wave": 1,
        },
    ]

    # Report-only mode writes only .persistent-mode/evolve/default/ with zero product diffs
    evolve_dir = emit_evolve_artifacts(
        tmp_path,
        "default",
        round_num=1,
        date_str="2026-12-29",
        state={"slug": "default", "mode": "report-only", "round": 1, "status": "REPORT_READY"},
        caps=[{"id": "CAP-1", "title": "Core", "archetypes": ["CLI"], "citations": ["src/app.py:1"]}],
        proposals=base_items[:2],
        waves=[["EVO-1"], ["EVO-2"]],
        ledger=[],
        lens_payloads=[],
        backlog_rows=base_items,
    )
    assert hash_files(tmp_path, tracked_product) == before_digests
    assert "- status: REPORT_READY" in (evolve_dir / "state.md").read_text(encoding="utf-8")

    # Recursive approval gate rejections
    backlog = {row["evo_id"]: dict(row) for row in base_items}
    state = {
        "slug": "default",
        "mode": "recursive",
        "round": 1,
        "approved_batch": "none",
        "current_evo": "none",
        "re_audit_pending": False,
        "status": "AWAITING_APPROVAL",
    }
    for bad_batch in ([], ["all"], ["EVO-99"], ["EVO-4"], ["EVO-2"]):
        res = run_recursive_batch(evolve_dir, dict(state), {k: dict(v) for k, v in backlog.items()}, bad_batch, lambda _: "DONE")
        assert res["accepted"] is False and res["executed"] == [], bad_batch

    # Happy path: out-of-order operator selection reordered into wave order, plus explicit DEFERRED promotion
    history: list[tuple[str, str]] = []

    def ok_exec(eid: str) -> str:
        # Verify state.md and backlog.md were already persisted as IN_PROGRESS before inner run
        assert f"- current_evo: {eid}" in (evolve_dir / "state.md").read_text(encoding="utf-8")
        assert f"| {eid} | IN_PROGRESS |" in (evolve_dir / "backlog.md").read_text(encoding="utf-8")
        history.append((eid, "DONE"))
        return "DONE"

    happy_backlog = {k: dict(v) for k, v in backlog.items()}
    happy_state = dict(state)
    res_ok = run_recursive_batch(evolve_dir, happy_state, happy_backlog, ["EVO-2", "EVO-1", "EVO-3"], ok_exec)
    assert res_ok["accepted"] is True
    assert res_ok["executed"] == ["EVO-1", "EVO-3", "EVO-2"]  # Wave 1 before Wave 2
    assert all(happy_backlog[eid]["status"] == "DONE" for eid in ("EVO-1", "EVO-2", "EVO-3"))
    assert happy_state["re_audit_pending"] is True
    assert happy_state["status"] == "AWAITING_APPROVAL"

    # Re-audit confirmation gate: cannot auto-advance to round 2 without explicit human confirmation
    assert start_reaudit_round(happy_state, human_confirmed=False) == "AWAITING_CONFIRMATION"
    assert happy_state["round"] == 1 and happy_state["re_audit_pending"] is True
    assert start_reaudit_round(happy_state, human_confirmed=True) == "STARTED"
    assert happy_state["round"] == 2 and happy_state["re_audit_pending"] is False

    # Already DONE item cannot be re-executed
    assert validate_recursive_approval(["EVO-1"], happy_backlog)[1] is not None

    # Clean halt on BLOCKED: remaining approved items remain APPROVED and unstarted
    blocked_backlog = {k: dict(v) for k, v in backlog.items()}
    blocked_state = dict(state)
    res_blk = run_recursive_batch(
        evolve_dir,
        blocked_state,
        blocked_backlog,
        ["EVO-1", "EVO-2", "EVO-3"],
        lambda eid: "BLOCKED" if eid == "EVO-1" else "DONE",
    )
    assert res_blk["executed"] == ["EVO-1"]
    assert blocked_backlog["EVO-1"]["status"] == "BLOCKED"
    assert blocked_backlog["EVO-2"]["status"] == "APPROVED"
    assert blocked_backlog["EVO-3"]["status"] == "APPROVED"
    assert blocked_state["status"] == "BLOCKED"

    # Clean halt on USER_STOP
    stop_backlog = {k: dict(v) for k, v in backlog.items()}
    stop_state = dict(state)
    res_stop = run_recursive_batch(
        evolve_dir,
        stop_state,
        stop_backlog,
        ["EVO-1", "EVO-2"],
        lambda eid: "USER_STOP",
    )
    assert res_stop["executed"] == ["EVO-1"]
    assert stop_backlog["EVO-2"]["status"] == "APPROVED"
    assert stop_state["status"] == "STOPPED"


def test_lifecycle_and_bmad_interop_boundary(tmp_path: pathlib.Path):
    # F-6, F-8, F-10: Direct SKILL.md assertions on Lifecycle 3/3/5 cap, BMAD write-boundary,
    # canonical bmad-prd via _bmad/_config/bmad-help.csv, and bmad_prereq: cleared syntax
    skill_md = read_repo_text("skills/persistent-evolve/SKILL.md")
    for tok in (
        "## Lifecycle and BMAD Interoperability",
        "docs/lifecycle/index.md",
        "at most `3` master documents",
        "at most `3` stage indexes",
        "at most `5` topic files",
        "never write, modify, or publish any file under `docs/lifecycle/` during audit",
        "lifecycle_status: disabled (bmad-managed)",
        "bmad_mode: enabled",
        "_bmad/_config/bmad-help.csv",
        "bmad-prd",
        "bmad-edit-prd",
        "Never create or edit any file under `_bmad-output/planning-artifacts/`",
        "MISSING:bmad_prereq",
        "BLOCKED:bmad_prereq",
        "bmad_prereq: cleared (<skill>, <commit-or-ref>)",
    ):
        assert tok in skill_md, f"SKILL.md missing Lifecycle/BMAD clause: {tok}"

    # Lifecycle bounded read-only audit cap (3/3/5) and zero writes
    ok_reads = {
        "master": ["prd.md", "architecture.md", "test-procedure.md"],
        "index": ["1-elicit/index.md", "3-plan/index.md", "5-verify/index.md"],
        "topic": [f"t{i}.md" for i in range(5)],
    }
    assert enforce_lifecycle_audit_read(ok_reads, lifecycle_writes=[]) == []
    assert any(
        "audit wrote under docs/lifecycle/" in e
        for e in enforce_lifecycle_audit_read(ok_reads, lifecycle_writes=["docs/lifecycle/prd.md"])
    )
    assert any(
        "master" in e
        for e in enforce_lifecycle_audit_read({**ok_reads, "master": ok_reads["master"] + ["research.md"]}, [])
    )
    assert any(
        "index" in e
        for e in enforce_lifecycle_audit_read({**ok_reads, "index": ok_reads["index"] + ["6-review/index.md"]}, [])
    )
    assert any(
        "topic" in e
        for e in enforce_lifecycle_audit_read({**ok_reads, "topic": ok_reads["topic"] + ["t5.md"]}, [])
    )

    # BMAD detection + lifecycle interaction
    plain = tmp_path / "plain"
    plain.mkdir()
    assert detect_evolve_interop(plain) == {
        "bmad_mode": "disabled",
        "lifecycle_status": "enabled",
    }

    bmad_repo = tmp_path / "bmad_repo"
    (bmad_repo / "_bmad").mkdir(parents=True)
    (bmad_repo / "_bmad-output" / "planning-artifacts").mkdir(parents=True)
    assert detect_evolve_interop(bmad_repo) == {
        "bmad_mode": "enabled",
        "lifecycle_status": "disabled (bmad-managed)",
    }
    assert detect_evolve_interop(bmad_repo, with_lifecycle=True) == {
        "bmad_mode": "enabled",
        "lifecycle_status": "enabled",
    }
    assert detect_evolve_interop(bmad_repo, no_bmad=True) == {
        "bmad_mode": "disabled (no-bmad)",
        "lifecycle_status": "enabled",
    }

    # Write-boundary ban on _bmad-output/planning-artifacts/
    for forbidden in (
        "_bmad-output/planning-artifacts/prd.md",
        "_BMAD-OUTPUT\\Planning-Artifacts\\version-roadmap.md",
        "_bmad-output/",
    ):
        assert not validate_out_path(forbidden, root=bmad_repo)[0], forbidden

    # bmad_prereq gating on [NEW] and policy-changing proposals (F-6 & F-10)
    assert (
        evaluate_evolve_bmad_gate("enabled", "[NEW]", "bmad-prd (add export capability)")
        == "BLOCKED:bmad_prereq"
    )
    assert (
        evaluate_evolve_bmad_gate("enabled", "[NEW]", "cleared (bmad-prd, b3f78804)")
        == "PROCEED"
    )
    assert evaluate_evolve_bmad_gate("enabled", "[NEW]", "cleared (bmad-prd, )") == "BLOCKED:bmad_prereq"
    assert evaluate_evolve_bmad_gate("enabled", "[NEW]", "none") == "MISSING:bmad_prereq"
    assert evaluate_evolve_bmad_gate("enabled", "[NEW]", "") == "MISSING:bmad_prereq"
    assert (
        evaluate_evolve_bmad_gate(
            "enabled", "[ENHANCE]", "bmad-correct-course (change pricing cap)", policy_change=True
        )
        == "BLOCKED:bmad_prereq"
    )
    assert (
        evaluate_evolve_bmad_gate(
            "enabled",
            "[ENHANCE]",
            "cleared (bmad-correct-course, scp-2026-12-29)",
            policy_change=True,
        )
        == "PROCEED"
    )
    assert (
        evaluate_evolve_bmad_gate("enabled", "[ENHANCE]", "none", policy_change=True)
        == "MISSING:bmad_prereq"
    )
    assert evaluate_evolve_bmad_gate("enabled", "[ENHANCE]", "none", policy_change=False) == "PROCEED"
    assert (
        evaluate_evolve_bmad_gate("disabled (no-bmad)", "[NEW]", "bmad-prd (ignored)")
        == "PROCEED"
    )

    # Recursive approval enforces BLOCKED:bmad_prereq / MISSING:bmad_prereq and unblocks
    # under bmad_mode="enabled" once cleared (<skill>, <ref>) is recorded (no deadlock!)
    bmad_backlog = {
        "EVO-1": {
            "evo_id": "EVO-1",
            "title": "Add net-new billing portal",
            "track": "[NEW]",
            "tier": "Now",
            "status": "PROPOSED",
            "score": 12.0,
            "impact": 4,
            "effort": 2,
            "confidence": 3,
            "depends_on": [],
            "bmad_prereq": "bmad-prd (add FR for billing portal)",
        }
    }
    ordered, err = validate_recursive_approval(["EVO-1"], bmad_backlog, bmad_mode="enabled")
    assert ordered == [] and err is not None and "BLOCKED:bmad_prereq" in err

    missing_backlog = {
        "EVO-1": {**bmad_backlog["EVO-1"], "bmad_prereq": "none"},
    }
    ordered_miss, err_miss = validate_recursive_approval(
        ["EVO-1"], missing_backlog, bmad_mode="enabled"
    )
    assert ordered_miss == [] and err_miss is not None and "MISSING:bmad_prereq" in err_miss

    cleared_backlog = {
        "EVO-1": {**bmad_backlog["EVO-1"], "bmad_prereq": "cleared (bmad-prd, b3f78804)"},
    }
    ordered_clr, err_clr = validate_recursive_approval(
        ["EVO-1"], cleared_backlog, bmad_mode="enabled"
    )
    assert err_clr is None and ordered_clr == ["EVO-1"]

    # Also verify no-bmad opt-out still allows proceeding
    ordered_nobmad, err_nobmad = validate_recursive_approval(
        ["EVO-1"], bmad_backlog, bmad_mode="disabled (no-bmad)"
    )
    assert err_nobmad is None and ordered_nobmad == ["EVO-1"]


def test_agent_mirror_seven_host_installer_and_ci_parity(tmp_path: pathlib.Path):
    root = repo_root()

    # 1. Validate agents/pm-evolve.md strict 3-key frontmatter, MPL-2.0 header, zero banned keys
    agent_raw = read_repo_bytes("agents/pm-evolve.md")
    assert not agent_raw.startswith(b"\xef\xbb\xbf")
    assert b"\r" not in agent_raw
    agent_text = agent_raw.decode("utf-8")
    assert "\u2014" not in agent_text
    assert "Copyright (c) 2026 JG Systems Consulting Ltd" in agent_text[:1024]
    assert "SPDX-License-Identifier: MPL-2.0" in agent_text[:1024]
    fm, keys, body = parse_frontmatter(agent_text)
    assert set(keys) == {"name", "description", "tools"}, f"unexpected keys: {keys}"
    assert fm["name"] == "pm-evolve"
    assert fm["description"].strip() != ""
    assert fm["tools"] == "Read, Write, Grep, Glob, Bash, WebFetch, WebSearch, Skill"
    fm_block = agent_text.split("---", 2)[1]
    for banned in ("model:", "mcp:", "hooks:", "permissionMode:", "mcp__", "Edit"):
        assert banned not in fm_block, f"banned frontmatter token {banned}"
    for tok in (
        "dispatch-free",
        "audit_mode: single_subagent",
        "bmad_mode: enabled",
        "at most 15",
        "repository-relative `--out <path>`",
        "BEFORE normalizing",
        "Windows junctions",
        "writing ONLY to the normalized repository-relative path",
    ):
        assert tok in body, tok

    # 2. Load install.py from repo_root() and verify 11 skills / 8 agents + real 7-host install & uninstall
    spec = importlib.util.spec_from_file_location("pm_install_under_test", root / "install.py")
    assert spec is not None and spec.loader is not None
    install_mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(install_mod)

    assert sorted(install_mod.KIT_SKILLS) == EXPECTED_SKILLS_V080
    assert sorted(install_mod.KIT_AGENTS) == EXPECTED_AGENTS_V080
    assert set(install_mod.AGENTS.keys()) == {
        "claude",
        "zcode",
        "openclaw",
        "copilot",
        "codex",
        "gemini",
        "cursor",
    }

    # Native hosts (5)
    for host in ("claude", "zcode", "openclaw", "copilot", "codex"):
        target = tmp_path / f"host-{host}"
        assert install_mod.install_for_agent(host, target, force=False, dry_run=False) == 0
        installed_skills = sorted(p.parent.name for p in target.glob("*/SKILL.md"))
        assert installed_skills == EXPECTED_SKILLS_V080, host
        if host != "zcode":
            assert (target / "RELEASE-INFO.txt").is_file(), host
        else:
            assert not (target / "RELEASE-INFO.txt").exists()

        # Foreign skill preservation on --force and --uninstall
        foreign_dir = target / "persistent-evolve"
        # First uninstall pack skills cleanly
        assert install_mod.uninstall_for_agent(host, target, dry_run=False) == 0
        assert list(target.glob("*/SKILL.md")) == [], f"leftover skills for {host}"
        assert not (target / "RELEASE-INFO.txt").exists(), f"leftover RELEASE-INFO.txt for {host}"

        # Re-test foreign preservation
        foreign_dir.mkdir(parents=True)
        (foreign_dir / "SKILL.md").write_text("---\nname: persistent-evolve\n---\nforeign\n", encoding="utf-8")
        assert install_mod.install_for_agent(host, target, force=True, dry_run=False) == 0
        assert "foreign" in (foreign_dir / "SKILL.md").read_text(encoding="utf-8")
        assert install_mod.uninstall_for_agent(host, target, dry_run=False) == 0
        assert foreign_dir.is_dir(), f"foreign skill deleted for {host}"

    # Transform hosts (2: gemini .toml, cursor .mdc)
    for host, ext in (("gemini", ".toml"), ("cursor", ".mdc")):
        target = tmp_path / f"host-{host}"
        assert install_mod.install_for_agent(host, target, force=False, dry_run=False) == 0
        rendered = sorted(p.stem for p in target.glob(f"*{ext}"))
        assert rendered == EXPECTED_SKILLS_V080, host
        evolve_rendered = (target / f"persistent-evolve{ext}").read_text(encoding="utf-8")
        assert "Pack version:" in evolve_rendered
        # Plant unrelated foreign file to verify uninstall leaves non-pack files intact
        foreign_file = target / f"custom-user{ext}"
        foreign_file.write_text("user owned\n", encoding="utf-8")
        assert install_mod.uninstall_for_agent(host, target, dry_run=False) == 0
        remaining = sorted(p.name for p in target.glob(f"*{ext}"))
        assert remaining == [f"custom-user{ext}"], f"leftover pack transforms for {host}: {remaining}"

    # Optional agents (--with-agents) + custom pin preservation + link refusal + clean uninstall
    ag_dir = tmp_path / "agents-zcode"
    ins, skp, ovw, refused = install_mod.install_agents(ag_dir, force=False, dry_run=False, label="ZCode")
    assert (ins, skp, ovw, refused) == (8, 0, 0, False)
    assert sorted(p.stem for p in ag_dir.glob("*.md")) == EXPECTED_AGENTS_V080

    # Inject custom pins on pm-evolve.md and verify --force preserves them
    evolve_agent = ag_dir / "pm-evolve.md"
    orig_txt = evolve_agent.read_text(encoding="utf-8")
    pinned_txt = orig_txt.replace("---\nname: pm-evolve\n", "---\nmcp: custom-mcp\nname: pm-evolve\nmodel: custom-model\n", 1)
    evolve_agent.write_text(pinned_txt, encoding="utf-8", newline="\n")
    ins2, skp2, ovw2, refused2 = install_mod.install_agents(ag_dir, force=True, dry_run=False, label="ZCode")
    assert (ins2, skp2, ovw2, refused2) == (8, 0, 8, False)
    reinstalled = evolve_agent.read_text(encoding="utf-8")
    assert "mcp: custom-mcp\n" in reinstalled and "model: custom-model\n" in reinstalled

    # Symlink refusal
    with mock.patch.object(install_mod, "_is_link", return_value=True):
        assert install_mod.install_agents(tmp_path / "link-agents", force=True, dry_run=False)[3] is True

    assert install_mod.uninstall_agents(ag_dir, dry_run=False, label="ZCode") == 0
    assert list(ag_dir.glob("*.md")) == []

    # Real CLI subprocess end-to-end check (--with-agents + --uninstall)
    cli_skills = tmp_path / "cli-e2e-skills"
    cli_agents = tmp_path / "cli-e2e-agents"
    run_ins = subprocess.run(
        [
            sys.executable,
            str(root / "install.py"),
            "--agent",
            "claude",
            "--target",
            str(cli_skills),
            "--with-agents",
            "--agents-target",
            str(cli_agents),
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    assert run_ins.returncode == 0, run_ins.stdout + run_ins.stderr
    assert len(list(cli_skills.glob("*/SKILL.md"))) == 11
    assert len(list(cli_agents.glob("*.md"))) == 8

    run_un = subprocess.run(
        [
            sys.executable,
            str(root / "install.py"),
            "--agent",
            "claude",
            "--target",
            str(cli_skills),
            "--with-agents",
            "--agents-target",
            str(cli_agents),
            "--uninstall",
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    assert run_un.returncode == 0, run_un.stdout + run_un.stderr
    assert list(cli_skills.glob("*/SKILL.md")) == []
    assert list(cli_agents.glob("*.md")) == []

    # 3. Alphabetical 11-skill / 8-agent parity across scripts/check_release.py & validate.yml
    check_rel_text = read_repo_text("scripts/check_release.py")
    assert extract_assigned_list(check_rel_text, "EXPECTED_SKILLS") == EXPECTED_SKILLS_V080
    assert extract_assigned_list(check_rel_text, "EXPECTED_AGENTS") == EXPECTED_AGENTS_V080

    yml_text = read_repo_text(".github/workflows/validate.yml")
    assert re.search(r"^permissions:\s*read-all\s*$", yml_text, re.M) is not None
    assert "python3 -I - <<'PY'" in yml_text
    assert "python install.py" not in yml_text and "python scripts/check_release.py" not in yml_text
    yml_py = extract_validate_yml_python(yml_text)
    assert extract_assigned_list(yml_py, "expected_skills") == EXPECTED_SKILLS_V080
    assert extract_assigned_list(yml_py, "expected_agents") == EXPECTED_AGENTS_V080


def test_release_metadata_docs_and_gate_parity(tmp_path: pathlib.Path):
    root = repo_root()

    # 1. RELEASE-INFO.txt (read current release semver dynamically)
    ri_text = read_repo_text("RELEASE-INFO.txt")
    m_ver = re.search(r"^Version:\s*(\d+\.\d+\.\d+)\b", ri_text, re.M)
    assert m_ver is not None, "RELEASE-INFO.txt missing semver Version: line"
    cur_ver = m_ver.group(1)
    assert re.search(rf"^Tag:\s*v{re.escape(cur_ver)}\b", ri_text, re.M) is not None

    # 2-4. Plugin & extension JSON manifests
    for jp in (".claude-plugin/plugin.json", ".cursor-plugin/plugin.json", "gemini-extension.json"):
        data = json.loads(read_repo_text(jp))
        assert data.get("version") == cur_ver, jp

    # 5. CITATION.cff
    cff_text = read_repo_text("CITATION.cff")
    assert re.search(rf"^version:\s*{re.escape(cur_ver)}\b", cff_text, re.M) is not None

    # 6. SKILLS.md
    skills_md = read_repo_text("SKILLS.md")
    assert "11 skills and 8 optional subagents" in skills_md
    assert "## Optional Subagents (`--with-agents`)" in skills_md
    assert "Optional Stage Subagents" not in skills_md
    for s in EXPECTED_SKILLS_V080:
        assert f"[`{s}`](skills/{s}/SKILL.md)" in skills_md, s
    for a in EXPECTED_AGENTS_V080:
        assert f"[`{a}`](agents/{a}.md)" in skills_md, a

    # 7. README.md
    readme = read_repo_text("README.md")
    assert f"badge/version-{cur_ver}-" in readme
    assert "badge/skills-11-" in readme
    assert f"jgs-persistent-mode v{cur_ver}" in readme
    assert re.search(rf"^v{re.escape(cur_ver)}\. See \[CHANGELOG", readme, re.M) is not None
    assert "8 optional subagents" in readme
    assert "/persistent-evolve" in readme and "/persistent-mode evolve" in readme and "/persistent-mode recursive" in readme
    assert "It describes v0.6.0." in readme

    # 8. CHANGELOG.md
    changelog = read_repo_text("CHANGELOG.md")
    assert f"## [{cur_ver}]" in changelog
    idx_080 = changelog.find("## [0.8.0]")
    idx_070 = changelog.find("## [0.7.0]")
    assert idx_080 != -1 and idx_070 != -1 and idx_080 < idx_070
    assert "persistent-evolve" in changelog[:idx_070] and "pm-evolve" in changelog[:idx_070]

    # 9. docs/skill-usage.md
    usage = read_repo_text("docs/skill-usage.md")
    for tok in ("## Capability Evolution (`persistent-evolve`)", "/persistent-evolve", "/persistent-mode evolve", "/persistent-mode recursive", "--with-market", "--out"):
        assert tok in usage, tok

    # 10. docs/other-agents.md
    other = read_repo_text("docs/other-agents.md")
    for tok in ("11 skills", "8 optional subagents", "persistent-evolve", "pm-evolve"):
        assert tok in other, tok

    # 11. docs/index.html
    html = read_repo_text("docs/index.html")
    assert f'"softwareVersion": "{cur_ver}"' in html
    assert f"REV: <b>{cur_ver}</b>" in html
    assert f'<span class="tl">Rev</span><b>{cur_ver}</b>' in html
    assert "Eleven portable SKILL.md files plus eight optional subagents" in html
    assert "optional <code>--with-agents</code> subagents" in html
    assert "stage subagents" not in html
    assert '<span class="num">10</span><h3>persistent-evolve</h3>' in html
    assert "It describes v0.6.0." in html

    # 12. Exact scripts/sync_version.py regex hit counts against root
    sv_spec = importlib.util.spec_from_file_location("pm_sync_version_under_test", root / "scripts" / "sync_version.py")
    assert sv_spec is not None and sv_spec.loader is not None
    sv_mod = importlib.util.module_from_spec(sv_spec)
    sv_spec.loader.exec_module(sv_mod)
    for rel, patterns in sv_mod.TARGETS.items():
        text = read_repo_text(rel)
        for pattern, expected_hits in patterns:
            assert len(re.findall(pattern, text, re.M)) == expected_hits, f"{rel}: {pattern}"

    # 13. Real release gate execution (directly on committed/staged git root, or via
    # isolated temp git snapshot when new v0.8.0 files are still untracked pre-commit)
    is_tracked = False
    if (root / ".git").exists():
        ls = subprocess.run(
            ["git", "ls-files", "--", "agents/pm-evolve.md"],
            cwd=str(root),
            capture_output=True,
            text=True,
            check=False,
        )
        is_tracked = bool(ls.stdout.strip())

    if is_tracked:
        gate_cwd = root
    else:
        gate_cwd = tmp_path / "release_gate_snap"
        shutil.copytree(
            root,
            gate_cwd,
            ignore=shutil.ignore_patterns(
                ".git",
                ".persistent-mode",
                ".claude",
                ".pytest_cache",
                "__pycache__",
                ".venv",
                ".worktrees",
                ".ruff_cache",
                ".gen",
            ),
        )
        subprocess.run(["git", "init", "-q"], cwd=str(gate_cwd), check=True)
        subprocess.run(["git", "add", "-A"], cwd=str(gate_cwd), check=True)
        subprocess.run(
            [
                "git",
                "-c",
                "user.name=Test",
                "-c",
                "user.email=test@example.com",
                "commit",
                "-q",
                "--no-verify",
                "-m",
                "v0.8.0 release gate snapshot",
            ],
            cwd=str(gate_cwd),
            check=True,
        )

    proc = subprocess.run(
        [sys.executable, str(gate_cwd / "scripts" / "check_release.py")],
        cwd=str(gate_cwd),
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "release gate: PASS" in proc.stdout


def test_v080_eol_headers_and_prose_hygiene():
    root = repo_root()

    # 1. Exact per-file EOLs and zero UTF-8 BOM
    for rel, want in V080_EXPECTED_EOL.items():
        raw = read_repo_bytes(rel)
        assert not raw.startswith(b"\xef\xbb\xbf"), f"BOM found in {rel}"
        got = "CRLF" if b"\r\n" in raw else "LF"
        assert got == want, f"{rel}: got {got}, expected {want}"
        assert raw.count(b"\r") == raw.count(b"\r\n"), f"{rel}: stray CR"
        if got == "CRLF":
            assert raw.count(b"\n") == raw.count(b"\r\n"), f"{rel}: mixed LF/CRLF"

    # 2. MPL-2.0 headers on all MPL-2.0 v0.8.0 targets (plus copyright/SPDX on docs/index.html)
    mpl_targets = [
        "skills/persistent-mode/SKILL.md",
        "skills/persistent-evolve/SKILL.md",
        "agents/pm-evolve.md",
        "install.py",
        "scripts/check_release.py",
        ".github/workflows/validate.yml",
        "tests/test_evolve_fixtures.py",
        "SKILLS.md",
        "README.md",
        "CHANGELOG.md",
        "docs/skill-usage.md",
        "docs/other-agents.md",
    ]
    for rel in mpl_targets:
        head = read_repo_text(rel)[:1024]
        assert "Copyright (c) 2026 JG Systems Consulting Ltd" in head, f"copyright missing in {rel}"
        assert "SPDX-License-Identifier: MPL-2.0" in head, f"SPDX missing in {rel}"

    html_head = read_repo_text("docs/index.html")[:1024]
    assert "Copyright (c) 2026 JG Systems Consulting Ltd" in html_head
    assert "SPDX-License-Identifier:" in html_head

    # 3. Zero literal U+2014 em dashes and zero joint prefix before ISO 15288
    prose_targets = [
        "skills/persistent-mode/SKILL.md",
        "skills/persistent-evolve/SKILL.md",
        "agents/pm-evolve.md",
        "SKILLS.md",
        "README.md",
        "CHANGELOG.md",
        "docs/skill-usage.md",
        "docs/other-agents.md",
        "docs/index.html",
        "tests/test_evolve_fixtures.py",
    ]
    for rel in prose_targets:
        txt = read_repo_text(rel)
        assert "\u2014" not in txt, f"U+2014 em dash found in {rel}"
        assert RX_JOINT_ISO_15288.search(txt) is None, f"joint prefix before ISO 15288 in {rel}"

    # 4. AST stdlib-only import scan on tests/test_evolve_fixtures.py
    stdlib_names = getattr(sys, "stdlib_module_names", None) or FALLBACK_STDLIB_39
    allowed_imports = set(stdlib_names) | {"pytest", "install", "sync_version"}
    tree = ast.parse((root / "tests" / "test_evolve_fixtures.py").read_text(encoding="utf-8"))
    imported: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                imported.add(alias.name.split(".", 1)[0])
        elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
            imported.add(node.module.split(".", 1)[0])
    disallowed = sorted(imported - allowed_imports)
    assert not disallowed, f"non-stdlib imports forbidden: {disallowed}"
