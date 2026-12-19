## Summary

One concern per PR. Link the issue if there is one.

## Type

- [ ] Code
- [ ] Docs
- [ ] Tests
- [ ] Packaging / installer
- [ ] Release files

## Checklist

- [ ] One concern only.
- [ ] All `skills/*/SKILL.md` files pass frontmatter, `## When to use`, and `## Prerequisites` checks.
- [ ] `SKILLS.md`, `RELEASE-INFO.txt`, `CHANGELOG.md`, and plugin manifests stay in version sync.
- [ ] This PR contains no secrets, tokens, keys, or credentials.
- [ ] I have the right to license this contribution under the repo licence (MPL-2.0, see LICENSE) and commits include `Signed-off-by:` (DCO).

## Tests run

- [ ] `python scripts/check_release.py`
- [ ] `python install.py --dry-run --agent all`
