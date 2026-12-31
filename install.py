#!/usr/bin/env python3
# Copyright (c) 2026 JG Systems Consulting Ltd.
# Licensed under the Mozilla Public License 2.0. See LICENSE.
# SPDX-License-Identifier: MPL-2.0
"""Multi-agent installer for the JGS Persistent Mode skills pack.

Each skill ships in agentskills.io SKILL.md format. Native agents receive the
skill directories unchanged; transform agents receive rendered prompt, command,
or rule files with any references/ appendix inlined.

Native SKILL.md agents:
    claude    ~/.claude/skills/jgs-persistent-mode/<skill>/SKILL.md (default)
    zcode     ~/.zcode/skills/<skill>/SKILL.md
    openclaw  ~/.openclaw/skills/jgs-persistent-mode/<skill>/SKILL.md
    copilot   ~/.copilot/skills/jgs-persistent-mode/<skill>/SKILL.md
    codex     ~/.agents/skills/jgs-persistent-mode/<skill>/SKILL.md

Transform agents:
    gemini    ~/.gemini/commands/jgs-persistent-mode/<skill>.toml
    cursor    ./.cursor/rules/<skill>.mdc (project-local)

Optional stage subagents (--with-agents, Claude Code and ZCode):
    ~/.claude/agents/pm-{elicit,research,plan,execute,verify,review,retro,evolve}.md
    ~/.zcode/agents/pm-{elicit,research,plan,execute,verify,review,retro,evolve}.md

Usage:
    python install.py
    python install.py --with-agents
    python install.py --agent openclaw
    python install.py --agent all
    python install.py --list-agents
    python install.py --dry-run
    python install.py --force
    python install.py --target PATH
    python install.py --uninstall
"""
from __future__ import annotations

import argparse
import json
import os
import pathlib
import shutil
import stat
import sys

HERE = pathlib.Path(__file__).resolve().parent
SKILLS_SRC = HERE / "skills"
AGENTS_SRC = HERE / "agents"
RELEASE_INFO = HERE / "RELEASE-INFO.txt"
KIT_SKILLS = [
    "persistent-mode",
    "persistent-elicit",
    "persistent-research",
    "persistent-plan",
    "persistent-execute",
    "persistent-verify",
    "persistent-review",
    "persistent-retro",
    "persistent-feedback",
    "persistent-evolve",
    "persistent-setup",
]
KIT_AGENTS = [
    "pm-elicit",
    "pm-research",
    "pm-plan",
    "pm-execute",
    "pm-verify",
    "pm-review",
    "pm-retro",
    "pm-evolve",
]
VENDOR_NAMESPACE = "jgs-persistent-mode"
PACK_MARKER = "github.com/jgsystemsconsulting/jgs-persistent-mode"
PACK_PRODUCT_MARKER = "Product: jgs-persistent-mode"


def _home() -> pathlib.Path:
    return pathlib.Path.home()


def claude_root() -> pathlib.Path:
    env = os.environ.get("CLAUDE_CONFIG_DIR")
    return pathlib.Path(env) if env else _home() / ".claude"


def claude_base() -> pathlib.Path:
    return claude_root() / "skills" / VENDOR_NAMESPACE


def claude_agents_base() -> pathlib.Path:
    return claude_root() / "agents"


def zcode_root() -> pathlib.Path:
    env = os.environ.get("ZCODE_CONFIG_DIR")
    return pathlib.Path(env) if env else _home() / ".zcode"


def zcode_base() -> pathlib.Path:
    return zcode_root() / "skills"


def zcode_agents_base() -> pathlib.Path:
    return zcode_root() / "agents"


def openclaw_base() -> pathlib.Path:
    return _home() / ".openclaw" / "skills" / VENDOR_NAMESPACE


def copilot_base() -> pathlib.Path:
    return _home() / ".copilot" / "skills" / VENDOR_NAMESPACE


def codex_base() -> pathlib.Path:
    return _home() / ".agents" / "skills" / VENDOR_NAMESPACE


def gemini_base() -> pathlib.Path:
    return _home() / ".gemini" / "commands" / VENDOR_NAMESPACE


def cursor_base() -> pathlib.Path:
    return pathlib.Path.cwd() / ".cursor" / "rules"


AGENTS: dict[str, dict] = {
    "claude": {
        "label": "Claude Code",
        "kind": "native",
        "base": claude_base,
        "agents_base": claude_agents_base,
        "global_": True,
        "invoke": "/persistent-mode (or /jgs-persistent-mode:persistent-mode via plugin)",
    },
    "zcode": {
        "label": "ZCode",
        "kind": "native",
        "base": zcode_base,
        "agents_base": zcode_agents_base,
        "global_": True,
        "flat": True,
        "invoke": "/persistent-mode",
    },
    "openclaw": {
        "label": "OpenClaw",
        "kind": "native",
        "base": openclaw_base,
        "global_": True,
        "invoke": "/persistent-mode",
    },
    "copilot": {
        "label": "GitHub Copilot CLI",
        "kind": "native",
        "base": copilot_base,
        "global_": True,
        "invoke": "reference /persistent-mode in prompt; run /skills reload",
    },
    "codex": {
        "label": "OpenAI Codex CLI",
        "kind": "native",
        "base": codex_base,
        "global_": True,
        "invoke": "$persistent-mode",
    },
    "gemini": {
        "label": "Gemini CLI",
        "kind": "gemini",
        "base": gemini_base,
        "global_": True,
        "invoke": "/jgs-persistent-mode:persistent-mode (run /commands reload first)",
    },
    "cursor": {
        "label": "Cursor (project-local)",
        "kind": "cursor",
        "base": cursor_base,
        "global_": False,
        "invoke": "@persistent-mode, or let Cursor auto-apply by rule description",
    },
}


def _is_link(path: pathlib.Path) -> bool:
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


def _has_link_ancestor(path: pathlib.Path) -> bool:
    for parent in path.absolute().parents:
        if _is_link(parent):
            return True
    return False


def parse_skill(skill_md: pathlib.Path) -> tuple[str, str, str]:
    text = skill_md.read_text(encoding="utf-8-sig")
    name = skill_md.parent.name
    description = ""
    body = text

    lines = text.splitlines(keepends=True)
    if lines and lines[0].strip() == "---":
        end = next((i for i in range(1, len(lines)) if lines[i].strip() == "---"), None)
        if end is not None:
            cur_key: str | None = None
            desc_buf: list[str] | None = None
            for ln in lines[1:end]:
                stripped = ln.rstrip("\r\n")
                if cur_key == "description" and desc_buf is not None:
                    if stripped[:1] in (" ", "\t"):
                        desc_buf.append(stripped.strip())
                        continue
                    if stripped == "":
                        continue
                    description = " ".join(desc_buf).strip()
                    desc_buf = None
                    cur_key = None
                key, sep, val = stripped.partition(":")
                if not sep or stripped[:1] in (" ", "\t"):
                    cur_key = None
                    continue
                key, val = key.strip(), val.strip()
                cur_key = key
                if key == "name" and val:
                    name = val
                elif key == "description":
                    if val in ("|", "|-", ">", ">-"):
                        desc_buf = []
                    elif val:
                        description = val.strip('"\'')
                        cur_key = None
            if cur_key == "description" and desc_buf is not None:
                description = " ".join(desc_buf).strip()
            body = "".join(lines[end + 1:]).lstrip("\n")
    return name, description, body


def references_appendix(skill_dir: pathlib.Path) -> str:
    refs = skill_dir / "references"
    if not refs.is_dir():
        return ""
    parts: list[str] = []
    for f in sorted(p for p in refs.rglob("*") if p.is_file()):
        rel = f.relative_to(skill_dir).as_posix()
        parts.append(f"\n\n---\n\n## Appendix: {rel}\n\n{f.read_text(encoding='utf-8-sig')}")
    return "".join(parts)


def _toml_basic(s: str) -> str:
    return s.replace("\\", "\\\\").replace('"', '\\"')


def pack_version() -> str:
    if not RELEASE_INFO.is_file():
        return "unknown"
    for ln in RELEASE_INFO.read_text(encoding="utf-8-sig").splitlines():
        if ln.startswith("Version:"):
            return ln.split(":", 1)[1].strip() or "unknown"
    return "unknown"


def _is_pack_skill(skill_dir: pathlib.Path) -> bool:
    if _is_link(skill_dir):
        return False
    sm = skill_dir / "SKILL.md"
    if _is_link(sm) or not sm.is_file():
        return False
    return PACK_MARKER in sm.read_text(encoding="utf-8-sig", errors="ignore")[:4096]


def _is_pack_agent(agent_md: pathlib.Path) -> bool:
    if _is_link(agent_md) or not agent_md.is_file():
        return False
    return PACK_MARKER in agent_md.read_text(encoding="utf-8-sig", errors="ignore")[:4096]


def _is_pack_release_info(ri: pathlib.Path) -> bool:
    if _is_link(ri) or not ri.is_file():
        return False
    return PACK_PRODUCT_MARKER in ri.read_text(encoding="utf-8-sig", errors="ignore")[:4096]


def _is_pack_transform(path: pathlib.Path) -> bool:
    if _is_link(path) or not path.is_file():
        return False
    head = path.read_text(encoding="utf-8-sig", errors="ignore")[:4096]
    return PACK_MARKER in head or "<!-- Pack version:" in head


def render_transform(kind: str, name: str, description: str, body: str) -> tuple[str, str]:
    ver_note = f"<!-- Pack version: {pack_version()} -->\n"
    if kind == "gemini":
        esc = (ver_note + body).replace("\\", "\\\\").replace('"""', '\\"\\"\\"')
        contents = f'description = "{_toml_basic(description)}"\nprompt = """\n{esc}\n"""\n'
        return f"{name}.toml", contents

    if kind == "cursor":
        front = (
            "---\n"
            f"description: {json.dumps(description)}\n"
            "globs:\n"
            "alwaysApply: false\n"
            "---\n"
        )
        return f"{name}.mdc", f"{front}{ver_note}{body}"

    raise ValueError(f"unknown transform kind: {kind}")


def list_source_skills() -> list[pathlib.Path]:
    if not SKILLS_SRC.is_dir():
        return []
    return [SKILLS_SRC / name for name in KIT_SKILLS if (SKILLS_SRC / name).is_dir()]


def list_source_agents() -> list[pathlib.Path]:
    if not AGENTS_SRC.is_dir():
        return []
    return [AGENTS_SRC / f"{name}.md" for name in KIT_AGENTS if (AGENTS_SRC / f"{name}.md").is_file()]


def install_native(
    target: pathlib.Path,
    skills: list[pathlib.Path],
    force: bool,
    dry_run: bool,
    write_release_info: bool = True,
) -> tuple[int, int, int, bool]:
    if _is_link(target) or _has_link_ancestor(target):
        print(f"  SKIP  {target} (symlink/junction target refused)")
        return 0, len(skills), 0, True
    if not dry_run:
        target.mkdir(parents=True, exist_ok=True)
    installed = skipped = overwritten = 0
    refused = False
    for src in skills:
        dst = target / src.name
        if _is_link(dst):
            print(f"  SKIP  {src.name}/ (symlink/junction; refusing overwrite)")
            skipped += 1
            refused = True
            continue
        if dst.exists():
            if not force:
                print(f"  SKIP  {src.name}/ (exists, pass --force to overwrite)")
                skipped += 1
                continue
            if not _is_pack_skill(dst):
                print(f"  SKIP  {src.name} (foreign skill without pack marker; refusing --force overwrite)")
                skipped += 1
                continue
            if not dry_run:
                shutil.rmtree(dst)
            overwritten += 1
        if dry_run:
            print(f"  +     {src.name}/")
        else:
            shutil.copytree(src, dst)
            print(f"  OK    {src.name}/")
        installed += 1
    ri_dst = target / "RELEASE-INFO.txt"
    if (
        write_release_info
        and RELEASE_INFO.is_file()
        and installed > 0
        and skipped == 0
        and not dry_run
        and not _is_link(ri_dst)
        and (not ri_dst.exists() or _is_pack_release_info(ri_dst))
    ):
        shutil.copy2(RELEASE_INFO, ri_dst)
    return installed, skipped, overwritten, refused


def _split_frontmatter(text: str) -> tuple[list[str], str] | None:
    lines = text.splitlines(keepends=True)
    if not lines or lines[0].strip() != "---":
        return None
    end = next((i for i in range(1, len(lines)) if lines[i].strip() == "---"), None)
    if end is None:
        return None
    return lines[1:end], "".join(lines[end + 1 :])


def _preserve_agent_pins(src: pathlib.Path, dst: pathlib.Path) -> tuple[str, bool]:
    src_text = src.read_text(encoding="utf-8")
    dst_split = _split_frontmatter(dst.read_text(encoding="utf-8-sig", errors="ignore"))
    src_split = _split_frontmatter(src_text)
    if dst_split is None or src_split is None:
        return src_text, False
    dst_fm, _ = dst_split
    src_fm, src_body = src_split
    pins = [
        ln for ln in dst_fm
        if ":" in ln and not ln.strip().startswith("#")
        and ln.split(":", 1)[0].strip() not in {"name", "description", "tools"}
    ]
    if not pins:
        return src_text, False
    top_pins = [ln for ln in pins if ln.split(":", 1)[0].strip() == "mcp"]
    mid_pins = [ln for ln in pins if ln.split(":", 1)[0].strip() != "mcp"]
    merged: list[str] = ["---\n", *top_pins]
    inserted_mid = False
    for ln in src_fm:
        if not inserted_mid and ln.split(":", 1)[0].strip() == "tools":
            merged.extend(mid_pins)
            inserted_mid = True
        merged.append(ln)
    if not inserted_mid:
        merged.extend(mid_pins)
    merged.append("---\n")
    return "".join(merged) + src_body, True


def install_agents(
    target: pathlib.Path, force: bool, dry_run: bool, label: str = "Claude Code"
) -> tuple[int, int, int, bool]:
    agents = list_source_agents()
    if not agents:
        print(f"ERROR: no agent files found in {AGENTS_SRC}")
        return 0, 0, 0, True
    print(f"\n== Stage Subagents ({label}) ==\nTarget: {target}")
    if _is_link(target) or _has_link_ancestor(target):
        print(f"  SKIP  {target} (symlink/junction target refused)")
        return 0, len(agents), 0, True
    if not dry_run:
        target.mkdir(parents=True, exist_ok=True)
    installed = skipped = overwritten = 0
    refused = False
    for src in agents:
        dst = target / src.name
        if _is_link(dst):
            print(f"  SKIP  {src.name} (symlink/junction; refusing overwrite)")
            skipped += 1
            refused = True
            continue
        rendered: str | None = None
        pins_kept = False
        if dst.exists():
            if not force:
                print(f"  SKIP  {src.name} (exists, pass --force to overwrite)")
                skipped += 1
                continue
            if not _is_pack_agent(dst):
                print(f"  SKIP  {src.name} (foreign agent without pack marker; refusing --force overwrite)")
                skipped += 1
                continue
            rendered, pins_kept = _preserve_agent_pins(src, dst)
            overwritten += 1
        if dry_run:
            note = " (pins preserved)" if pins_kept else ""
            print(f"  +     {src.name}{note}")
        else:
            if rendered is not None and pins_kept:
                dst.write_text(rendered, encoding="utf-8", newline="\n")
                print(f"  OK    {src.name} (pins preserved)")
            else:
                shutil.copy2(src, dst)
                print(f"  OK    {src.name}")
        installed += 1
    return installed, skipped, overwritten, refused


def uninstall_agents(target: pathlib.Path, dry_run: bool, label: str = "Claude Code") -> int:
    print(f"\n== Stage Subagents ({label}) ==\nTarget: {target}")
    if _is_link(target) or _has_link_ancestor(target):
        print(f"  SKIP  {target} (symlink/junction target refused)")
        return 1
    removed = 0
    refused = False
    for name in KIT_AGENTS:
        p = target / f"{name}.md"
        if _is_link(p):
            print(f"  SKIP  {p.name} (symlink/junction; refusing remove)")
            refused = True
            continue
        if p.is_file():
            if not _is_pack_agent(p):
                print(f"  SKIP  {p.name} (not owned by this pack)")
                continue
            print(f"  {'-' if dry_run else 'RM'}    {p.name}")
            if not dry_run:
                p.unlink()
            removed += 1
    print(f"{'Would remove' if dry_run else 'Removed'} {removed} agent(s).")
    return 1 if refused else 0


def install_transform(
    kind: str, base: pathlib.Path, skills: list[pathlib.Path], force: bool, dry_run: bool
) -> tuple[int, int, int, bool]:
    if _is_link(base) or _has_link_ancestor(base):
        print(f"  SKIP  {base} (symlink/junction target refused)")
        return 0, len(skills), 0, True
    installed = skipped = overwritten = 0
    refused = False
    for src in skills:
        name, description, body = parse_skill(src / "SKILL.md")
        body = body + references_appendix(src)
        rel, contents = render_transform(kind, name, description, body)
        dst = base / rel
        if _is_link(dst):
            print(f"  SKIP  {rel} (symlink/junction; refusing overwrite)")
            skipped += 1
            refused = True
            continue
        if dst.exists():
            if not force:
                print(f"  SKIP  {rel} (exists, pass --force to overwrite)")
                skipped += 1
                continue
            if not _is_pack_transform(dst):
                print(f"  SKIP  {rel} (foreign rule without pack marker; refusing --force overwrite)")
                skipped += 1
                continue
            overwritten += 1
        if dry_run:
            print(f"  +     {rel}")
        else:
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_text(contents, encoding="utf-8")
            print(f"  OK    {rel}")
        installed += 1
    return installed, skipped, overwritten, refused


def install_for_agent(
    agent: str, override: pathlib.Path | None, force: bool, dry_run: bool
) -> int:
    cfg = AGENTS[agent]
    skills = list_source_skills()
    if not skills:
        print(f"ERROR: no skills found in {SKILLS_SRC}")
        return 1

    base = override if override is not None else cfg["base"]()
    print(f"\n== {cfg['label']} ({agent}) ==")
    print(f"Target: {base}")
    if dry_run:
        print("(dry run: no files written)")

    if cfg["kind"] == "native":
        installed, skipped, overwritten, refused = install_native(
            base, skills, force, dry_run, write_release_info=not cfg.get("flat", False)
        )
    else:
        installed, skipped, overwritten, refused = install_transform(
            cfg["kind"], base, skills, force, dry_run
        )

    if dry_run:
        print(f"Would install {installed}; would skip {skipped}.")
    else:
        print(f"Installed {installed}. Overwrote {overwritten}. Skipped {skipped}.")
        print(f"Invoke: {cfg['invoke']}")
    return 1 if refused else 0


def uninstall_for_agent(agent: str, override: pathlib.Path | None, dry_run: bool) -> int:
    cfg = AGENTS[agent]
    base = override if override is not None else cfg["base"]()
    print(f"\n== {cfg['label']} ({agent}) ==")
    print(f"Target: {base}")
    if dry_run:
        print("(dry run: no files removed)")
    if _is_link(base) or _has_link_ancestor(base):
        print(f"  SKIP  {base} (symlink/junction target refused)")
        return 1

    removed = 0
    refused = False
    if cfg["kind"] == "native":
        for name in KIT_SKILLS:
            p = base / name
            if _is_link(p):
                print(f"  SKIP  {name}/ (symlink/junction; refusing remove)")
                refused = True
                continue
            if p.is_dir():
                if not _is_pack_skill(p):
                    print(f"  SKIP  {name}/ (not owned by this pack)")
                    continue
                print(f"  {'-' if dry_run else 'RM'}    {name}/")
                if not dry_run:
                    shutil.rmtree(p)
                removed += 1
        if not cfg.get("flat", False):
            ri = base / "RELEASE-INFO.txt"
            if _is_pack_release_info(ri) and not dry_run and not any((base / n).exists() for n in KIT_SKILLS):
                ri.unlink()
    elif cfg["kind"] == "gemini":
        if base.is_dir():
            for name in KIT_SKILLS:
                p = base / f"{name}.toml"
                if _is_link(p):
                    print(f"  SKIP  {p.name} (symlink/junction; refusing remove)")
                    refused = True
                    continue
                if p.is_file():
                    if not _is_pack_transform(p):
                        print(f"  SKIP  {p.name} (not owned by this pack)")
                        continue
                    print(f"  {'-' if dry_run else 'RM'}    {p.name}")
                    if not dry_run:
                        p.unlink()
                    removed += 1
            if not dry_run and override is None and not any(base.iterdir()):
                base.rmdir()
    else:
        for name in KIT_SKILLS:
            p = base / f"{name}.mdc"
            if _is_link(p):
                print(f"  SKIP  {p.name} (symlink/junction; refusing remove)")
                refused = True
                continue
            if p.is_file():
                if not _is_pack_transform(p):
                    print(f"  SKIP  {p.name} (not owned by this pack)")
                    continue
                print(f"  {'-' if dry_run else 'RM'}    {p.name}")
                if not dry_run:
                    p.unlink()
                removed += 1

    print(f"{'Would remove' if dry_run else 'Removed'} {removed} item(s).")
    return 1 if refused else 0


def resolve_agents(choice: str) -> list[str]:
    if choice == "all":
        return [a for a, c in AGENTS.items() if c["global_"]]
    return [choice]


def print_agents() -> int:
    print("Supported agents:\n")
    for key, cfg in AGENTS.items():
        scope = "user-global" if cfg["global_"] else "PROJECT-local"
        print(f"  {key:9} {cfg['label']:24} [{cfg['kind']:7}] {scope}")
        print(f"            -> {cfg['base']()}")
    print(f"  optional  Stage subagents (--with-agents) -> {claude_agents_base()}, {zcode_agents_base()}")
    print("\n'all' targets every user-global agent (cursor is project-local; request it explicitly).")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument(
        "--agent",
        default="claude",
        choices=list(AGENTS) + ["all"],
        help="Target agent (default: claude)",
    )
    parser.add_argument("--list-agents", action="store_true", help="List supported agents and paths")
    parser.add_argument("--target", type=pathlib.Path, default=None, help="Override install directory")
    parser.add_argument("--with-agents", action="store_true", help="Also install/uninstall optional stage subagents (Claude Code and ZCode)")
    parser.add_argument("--agents-target", type=pathlib.Path, default=None, help="Override stage subagent directory (default: ~/.claude/agents or ~/.zcode/agents)")
    parser.add_argument("--force", action="store_true", help="Overwrite existing installed skills")
    parser.add_argument("--dry-run", action="store_true", help="Preview changes without writing files")
    parser.add_argument("--uninstall", action="store_true", help="Remove previously installed skills")
    args = parser.parse_args()

    if args.list_agents:
        return print_agents()

    if args.agent == "all" and args.target is not None:
        print("ERROR: --target cannot be combined with --agent all", file=sys.stderr)
        return 2

    rc = 0
    selected = resolve_agents(args.agent)
    for agent in selected:
        if args.uninstall:
            rc |= uninstall_for_agent(agent, args.target, args.dry_run)
        else:
            rc |= install_for_agent(agent, args.target, args.force, args.dry_run)

    if args.uninstall or args.with_agents or args.agents_target is not None:
        if args.agents_target is not None:
            ag_targets = [("Custom", args.agents_target)]
        else:
            ag_targets = [
                (AGENTS[a]["label"], AGENTS[a]["agents_base"]())
                for a in selected
                if "agents_base" in AGENTS[a]
            ]
        if args.uninstall:
            print("Note: uninstall cleans owned agents without --with-agents.")
            for lbl, ag_target in ag_targets or [(AGENTS["claude"]["label"], claude_agents_base())]:
                rc |= uninstall_agents(ag_target, args.dry_run, label=lbl)
        elif ag_targets:
            for lbl, ag_target in ag_targets:
                ins, skp, ovw, ag_ref = install_agents(ag_target, args.force, args.dry_run, label=lbl)
                if ag_ref:
                    rc |= 1
                if args.dry_run:
                    print(f"Would install {ins} agent(s); would skip {skp}.")
                else:
                    print(f"Installed {ins} agent(s). Overwrote {ovw}. Skipped {skp}.")
        else:
            print(f"Note: --with-agents applies to claude and zcode (skipped for --agent {args.agent}); pass --agents-target PATH to override.")
    return rc


if __name__ == "__main__":
    raise SystemExit(main())
