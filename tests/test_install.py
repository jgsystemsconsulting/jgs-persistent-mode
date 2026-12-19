# Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE.
# SPDX-License-Identifier: MPL-2.0
"""Unit tests for install.py safety and pin-preservation contracts."""
from __future__ import annotations

import pathlib
import sys
import tempfile
import unittest
from unittest import mock

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT))

import install  # noqa: E402


class InstallerTests(unittest.TestCase):
    def test_install_native_refuses_link_target_and_skips_foreign_skill(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            skill_src = root / "src" / "demo-skill"
            skill_src.mkdir(parents=True)
            (skill_src / "SKILL.md").write_text(
                f"---\nname: demo-skill\ndescription: demo\n---\n{install.PACK_MARKER}\n",
                encoding="utf-8",
            )

            target = root / "target"
            # Link target refused with no writes.
            with mock.patch.object(install, "_is_link", return_value=True):
                ins, skp, ovw, refused = install.install_native(target, [skill_src], force=True, dry_run=False)
            self.assertEqual((ins, skp, ovw, refused), (0, 1, 0, True))
            self.assertFalse(target.exists())

            # Foreign skill lacking pack marker is preserved even with --force.
            foreign = target / "demo-skill"
            foreign.mkdir(parents=True)
            foreign_md = foreign / "SKILL.md"
            foreign_md.write_text("---\nname: demo-skill\ndescription: foreign\n---\nuser content\n", encoding="utf-8")
            ins, skp, ovw, refused = install.install_native(target, [skill_src], force=True, dry_run=False)
            self.assertEqual((ins, skp, ovw, refused), (0, 1, 0, False))
            self.assertEqual(foreign_md.read_text(encoding="utf-8"), "---\nname: demo-skill\ndescription: foreign\n---\nuser content\n")

    def test_install_transform_renders_and_skips_foreign_file(self) -> None:
        name, body = "demo-skill", 'Hello """world""" \\ path'
        rel_toml, toml_text = install.render_transform("gemini", name, 'Say "hi"', body)
        self.assertEqual(rel_toml, "demo-skill.toml")
        self.assertIn('description = "Say \\"hi\\""', toml_text)
        self.assertIn('\\"\\"\\"world\\"\\"\\"', toml_text)
        self.assertIn("\\\\ path", toml_text)

        rel_mdc, mdc_text = install.render_transform("cursor", name, "Demo rule", "body")
        self.assertEqual(rel_mdc, "demo-skill.mdc")
        self.assertIn("alwaysApply: false", mdc_text)
        self.assertIn("<!-- Pack version:", mdc_text)

        with self.assertRaises(ValueError):
            install.render_transform("unknown", name, "desc", "body")

        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            skill_src = root / "src" / "demo-skill"
            skill_src.mkdir(parents=True)
            (skill_src / "SKILL.md").write_text(
                f"---\nname: demo-skill\ndescription: demo\n---\n{install.PACK_MARKER}\n",
                encoding="utf-8",
            )
            base = root / "rules"
            base.mkdir()
            foreign = base / "demo-skill.mdc"
            foreign.write_text("---\ndescription: foreign\n---\nkeep me\n", encoding="utf-8")
            ins, skp, ovw, refused = install.install_transform("cursor", base, [skill_src], force=True, dry_run=False)
            self.assertEqual((ins, skp, ovw, refused), (0, 1, 0, False))
            self.assertEqual(foreign.read_text(encoding="utf-8"), "---\ndescription: foreign\n---\nkeep me\n")

    def test_install_agents_preserves_custom_frontmatter_pins(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            src = root / "pm-plan.md"
            src.write_text(
                f"---\nname: pm-plan\ndescription: new desc\ntools: [Read, Write]\n---\n{install.PACK_MARKER}\nnew body\n",
                encoding="utf-8",
            )
            dst = root / "pm-plan.md"
            dst_dir = root / "installed"
            dst_dir.mkdir()
            dst = dst_dir / "pm-plan.md"
            dst.write_text(
                f"---\nmcp: my-server\nname: pm-plan\ndescription: old\nmodel: custom-model\ntools: [Read]\n---\n{install.PACK_MARKER}\nold body\n",
                encoding="utf-8",
            )
            with mock.patch.object(install, "list_source_agents", return_value=[src]):
                ins, skp, ovw, refused = install.install_agents(dst_dir, force=True, dry_run=False, label="Test")
            self.assertEqual((ins, skp, ovw, refused), (1, 0, 1, False))
            out = dst.read_text(encoding="utf-8")
            self.assertIn("mcp: my-server\n", out)
            self.assertIn("model: custom-model\n", out)
            self.assertIn("description: new desc\n", out)
            self.assertIn("new body\n", out)
            self.assertNotIn("old body", out)

    def test_uninstall_removes_only_pack_owned_files(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            skills_dir = root / "skills"
            skills_dir.mkdir()

            owned_skill = skills_dir / install.KIT_SKILLS[0]
            owned_skill.mkdir()
            (owned_skill / "SKILL.md").write_text(f"---\nname: x\n---\n{install.PACK_MARKER}\n", encoding="utf-8")

            foreign_skill = skills_dir / install.KIT_SKILLS[1]
            foreign_skill.mkdir()
            (foreign_skill / "SKILL.md").write_text("---\nname: y\n---\nnot yours\n", encoding="utf-8")

            rc = install.uninstall_for_agent("claude", skills_dir, dry_run=False)
            self.assertEqual(rc, 0)
            self.assertFalse(owned_skill.exists())
            self.assertTrue(foreign_skill.exists())

            agents_dir = root / "agents"
            agents_dir.mkdir()
            owned_agent = agents_dir / f"{install.KIT_AGENTS[0]}.md"
            owned_agent.write_text(f"---\nname: a\n---\n{install.PACK_MARKER}\n", encoding="utf-8")
            foreign_agent = agents_dir / f"{install.KIT_AGENTS[1]}.md"
            foreign_agent.write_text("---\nname: b\n---\nforeign\n", encoding="utf-8")

            rc = install.uninstall_agents(agents_dir, dry_run=False, label="Test")
            self.assertEqual(rc, 0)
            self.assertFalse(owned_agent.exists())
            self.assertTrue(foreign_agent.exists())


if __name__ == "__main__":
    unittest.main()
