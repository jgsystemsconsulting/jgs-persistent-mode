<!-- Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE. -->
<!-- SPDX-License-Identifier: MPL-2.0 -->

# Security Policy

## Reporting a vulnerability

Report security issues privately and do not open a public issue for a suspected vulnerability.

Use the repository advisory route:

- **Private security advisory:** open **Security -> Advisories -> Report a vulnerability** on `jgsystemsconsulting/jgs-persistent-mode` (`https://github.com/jgsystemsconsulting/jgs-persistent-mode/security/advisories/new`).
- Do not open public issues or public pull requests for undisclosed vulnerabilities.

We aim to acknowledge reports within 5 business days. Please include the affected version (see `RELEASE-INFO.txt`), reproduction steps, and impact.

## Scope notes

This pack consists of prompt specifications (`SKILL.md`), a stdlib-only installer (`install.py`), and static documentation. No credentials, tokens, or network servers are shipped. Skill prompts enforce user-consent gates before filing issues (`/persistent-feedback`) and keep local state inside `.persistent-mode/`, which `.gitignore` excludes.

## General support

Non-security questions: open an issue using the repository forms, or visit https://labs.jgsystemsconsulting.com.
