<!-- Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE. -->
<!-- SPDX-License-Identifier: MPL-2.0 -->

# Contributing to jgs-persistent-mode

Thanks for helping improve `jgs-persistent-mode`. This pack ships nine MPL-2.0-licensed agent skills (`persistent-mode`, seven stage skills, and `persistent-feedback`). See [LICENSE](LICENSE) for license terms and [TRADEMARKS.md](TRADEMARKS.md) for brand guidelines.

## Ways to contribute

- **Report a skill gap or bug**: run `/persistent-feedback` inside an agent session or open an issue via the repository issue templates with the exact invocation, stage, and observed outcome.
- **Suggest an improvement**: open an improvement issue before making large structural changes to stage contracts or state schemas.
- **Submit a fix**: keep pull requests focused on one concern and verify all `SKILL.md` frontmatter and prose gates locally before pushing. Under MPL-2.0, distributed modifications to existing files must remain under MPL-2.0; please include a `Signed-off-by:` line on commits (Developer Certificate of Origin) confirming you have the right to contribute your changes.

## Local checks before opening a PR

```bash
python scripts/check_release.py
python install.py --dry-run --agent all
```

## Bumping the version

The single source of truth is the `Version:` line in `RELEASE-INFO.txt`.
Run `python scripts/sync_version.py NEW_VERSION` to stamp the manifests, `CITATION.cff`, `README.md`, and the landing page.
Then add the `## [NEW_VERSION]` section to `CHANGELOG.md` and run `python scripts/check_release.py`.
