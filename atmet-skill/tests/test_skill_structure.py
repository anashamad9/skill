import json
import os
import re
import unittest


class TestSkillStructure(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.repo_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
        cls.skill_root = os.path.join(
            cls.repo_root, "skills", "Atmet-Skill"
        )

    def test_skill_md_exists(self):
        self.assertTrue(os.path.exists(os.path.join(self.skill_root, "SKILL.md")))

    def test_skill_frontmatter_name_and_description(self):
        skill_path = os.path.join(self.skill_root, "SKILL.md")
        with open(skill_path, "r", encoding="utf-8") as f:
            content = f.read()

        match = re.match(r"^---\n(.*?)\n---\n", content, flags=re.DOTALL)
        self.assertIsNotNone(match, "SKILL.md is missing YAML frontmatter")

        frontmatter = match.group(1)
        self.assertIn("name:", frontmatter)
        self.assertIn("description:", frontmatter)

    def test_required_references_exist(self):
        required_refs = [
            "process-discovery-framework.md",
            "automation-patterns.md",
            "tool-selection-guide.md",
            "risk-and-controls-checklist.md",
            "company-profile-template.md",
            "example-company-profile-regional-services.md",
            "output-templates.md",
        ]
        ref_root = os.path.join(self.skill_root, "references")

        for ref in required_refs:
            self.assertTrue(os.path.exists(os.path.join(ref_root, ref)), f"Missing {ref}")

    def test_required_scripts_exist(self):
        required_scripts = [
            "generate_process_doc.py",
            "generate_qa_checklist.py",
            "validate_skill_structure.py",
        ]
        script_root = os.path.join(self.skill_root, "scripts")

        for script in required_scripts:
            self.assertTrue(
                os.path.exists(os.path.join(script_root, script)), f"Missing {script}"
            )

    def test_plugin_manifest_exists(self):
        plugin_path = os.path.join(self.repo_root, ".codex-plugin", "plugin.json")
        self.assertTrue(os.path.exists(plugin_path))

        with open(plugin_path, "r", encoding="utf-8") as f:
            plugin = json.load(f)

        self.assertEqual(plugin.get("name"), "Atmet-Skill")

    def test_package_json_exists(self):
        self.assertTrue(os.path.exists(os.path.join(self.repo_root, "package.json")))


if __name__ == "__main__":
    unittest.main()
