<!-- Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE. -->
<!-- SPDX-License-Identifier: MPL-2.0 -->

# Installing for Other Agents

`install.py` ships all 11 skills (including `persistent-evolve` and `persistent-setup`) in native `agentskills.io` `SKILL.md` format for agents that read `SKILL.md` directly, and renders self-contained command or rule files for agents that use another format. It also supports installing 8 optional subagents (`pm-elicit` through `pm-retro` plus `pm-evolve`) for Claude Code and ZCode via `--with-agents` (preserving existing ZCode frontmatter pins on `--force` overwrite).

## Supported Targets

| Agent | Flag | Target Path | Format |
|---|---|---|---|
| Claude Code | `--agent claude` (default) | `~/.claude/skills/jgs-persistent-mode/<skill>/SKILL.md` | Native (`$CLAUDE_CONFIG_DIR` honoured) |
| Claude Code optional agents | `--with-agents` | `~/.claude/agents/pm-*.md` | Optional portable agent definitions (8 agents incl. `pm-evolve`) |
| ZCode | `--agent zcode` | `~/.zcode/skills/<skill>/SKILL.md` | Native flat (`$ZCODE_CONFIG_DIR` honoured) |
| ZCode optional agents | `--agent zcode --with-agents` | `~/.zcode/agents/pm-*.md` | Optional agent definitions (8 agents incl. `pm-evolve`, pins preserved) |
| OpenClaw | `--agent openclaw` | `~/.openclaw/skills/jgs-persistent-mode/<skill>/SKILL.md` | Native |
| GitHub Copilot CLI | `--agent copilot` | `~/.copilot/skills/jgs-persistent-mode/<skill>/SKILL.md` | Native |
| OpenAI Codex CLI | `--agent codex` | `~/.agents/skills/jgs-persistent-mode/<skill>/SKILL.md` | Native |
| Gemini CLI | `--agent gemini` | `~/.gemini/commands/jgs-persistent-mode/<skill>.toml` | TOML command transform |
| Cursor | `--agent cursor` | `./.cursor/rules/<skill>.mdc` | Project-local MDC rule |

## Common Commands

```bash
python install.py --list-agents
python install.py --with-agents
python install.py --agent zcode --with-agents
python install.py --agent all --dry-run
python install.py --agent all
python install.py --agent cursor --target /path/to/repo/.cursor/rules
python install.py --agent claude --with-agents --uninstall
```

`--agent all` installs every user-global target (`claude`, `zcode`, `openclaw`, `copilot`, `codex`, `gemini`). Request `--agent cursor` explicitly inside the project repository where you want `.cursor/rules/` created. Pass `--agents-target PATH` with `--with-agents` to override the optional subagent install directory.

## Stage Craft References

All five native hosts (`claude`, `zcode`, `openclaw`, `copilot`, `codex`) copy each skill's `skills/<stage>/references/*.md` directory automatically during install (13 bundled craft references across the 8 stage and audit skills; `persistent-mode`, `persistent-feedback`, and `persistent-setup` have none). The two transform hosts (`gemini` TOML commands and `cursor` MDC rules) inline those same references automatically via `references_appendix()` in `install.py`. The optional companion stack `jgsystemsconsulting/jgs-se-skills` works across all 7 hosts when installed, and every stage falls back cleanly to its bundled reference when uninstalled. Because `persistent-mode` stays reference-free (`<= 66,000` B LF, `<= 76,800` B worst-case CRLF), `install.py` preserves all inline `persistent-mode` invariants verbatim inside generated Gemini `.toml` and Cursor `.mdc` transforms.
