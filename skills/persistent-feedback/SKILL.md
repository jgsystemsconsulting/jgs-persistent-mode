---
name: persistent-feedback
description: Use when the user asks to report a persistent-mode skill gap or bug, or when persistent-mode hits a pack defect that any user would encounter. Consent-gated; files no telemetry and strips workspace secrets.
argument-hint: "[optional gap note]"
---
<!-- Copyright (c) 2026 JG Systems Consulting Ltd. Source: https://github.com/jgsystemsconsulting/jgs-persistent-mode. See LICENSE. -->
<!-- SPDX-License-Identifier: MPL-2.0 -->

# Persistent Feedback

Draft a sanitized, consent-gated GitHub issue against `jgsystemsconsulting/jgs-persistent-mode` when a `persistent-*` skill defect would affect any user.

## When to use

Use when the user asks to report a persistent-mode skill bug or gap, or when Stage 7 (`persistent-retro`) flags a pack defect that blocks execution or verification across any repository.

## Prerequisites

- A reproducible pack-level defect (not local environment or project-specific configuration).
- Explicit user confirmation (`yes`) before executing `gh issue create` or outputting a submission action.

## Guardrails

1. **Ask first:** show the exact issue title and body to the user and wait for explicit `yes` before calling `gh issue create` or running any network command.
2. **Strict hygiene:** never include file contents, repository names, local paths, tokens, keys, credentials, or user prompts from the workspace.
3. **Origin-vs-local triage:** file only pack-level defects any user would hit. Stop if the issue is local environment config or project code.
4. **No telemetry, no phone-home:** run only when invoked; write nothing outside the issue tracker on approval; never stall on `gh` login.
5. **No bot token:** file under the logged-in user's `gh` account or pre-filled URL.

## Body Template (matches improvement form)

Read `Version` from `RELEASE-INFO.txt` alongside the installed skills (or the embedded `Pack version` header on transform hosts, else `unknown`).

```markdown
Version: <from RELEASE-INFO.txt or unknown>
Skill / component: <skill name or unknown>
Step: <stage or step name>
Agent host: <claude | codex | gemini | cursor | openclaw | copilot | other>
MCP tool or resource: <name or none>
Outcome blocked: <one or two sentences>
Proposed change: <what should change and why it helps any user>
Hygiene: I confirm this report contains no workspace content, secrets, tokens, keys, or credentials.
```

## Workflow

1. Apply **Origin-vs-local triage**; stop and explain if local.
2. Draft the title, `jgsystemsconsulting/jgs-persistent-mode`, and body template above; scrub any local paths or project nouns, then run an executable regex screen BEFORE showing the draft: strip/ignore `https?://` and `file:///` URLs before checking drive paths (`(?<![A-Za-z0-9:/])[A-Za-z]:[\\/]+`), and reject/redraft if title+body matches a drive path, `/Users/`, `/home/`, `ghp_[A-Za-z0-9]{20,}`, `github_pat_[A-Za-z0-9_]{20,}`, `(?<![A-Za-z0-9])sk-(?:proj-|ant-|live-)?[A-Za-z0-9_-]{20,}`, `AKIA[0-9A-Z]{16}`, `xox[baprs]-[A-Za-z0-9-]{10,}`, or a private-key header. Any `edit` answer in Step 3 loops back through this Step 2 screen before re-displaying.
3. Show the exact draft and ask: `Raise on jgsystemsconsulting/jgs-persistent-mode? (yes / no / edit)`.
4. Only after `yes`:
   - Check `gh auth status`. If authenticated, re-run the Step 2 regex screen directly on the final approved title+body bytes right before submission, then invoke `gh issue create` without shell interpolation using argv + stdin as the primary path (such as Python `subprocess.run(["gh", "issue", "create", "-R", "jgsystemsconsulting/jgs-persistent-mode", "--title", title, "--body-file", "-"], input=body, text=True)`), or pass single-quote-escaped `--title` with a random POSIX delimiter (e.g. `PM_FEEDBACK_BODY_END_<16 hex from $RANDOM/uuid4().hex[:16]>`; abort if body contains it) or a PowerShell here-string pipe (`@'...'@` with the closing `'@` at column 0 on its own line, and no body line starts with `'@` or equals `@'`). Then print the URL.
   - If not authenticated or if `gh issue create` fails (for example on a private repository or missing permissions), print the error (if any) and output the pre-filled form URL:
     `https://github.com/jgsystemsconsulting/jgs-persistent-mode/issues/new?template=improvement.yml&title=<urlencoded>&version=<urlencoded>&component=<urlencoded>&step=<urlencoded>&host=<urlencoded>&mcp_tool=<urlencoded>&outcome_blocked=<urlencoded>&proposed_change=<urlencoded>`
