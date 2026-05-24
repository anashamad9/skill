#!/usr/bin/env python3
"""Validate Atmet-Skill structure.

Checks:
- SKILL.md exists
- YAML frontmatter contains name and description
- Required reference files exist
- Optional scripts exist

Exit codes:
- 0 for valid structure
- 1 for invalid structure
"""

import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILL_FILE = os.path.join(ROOT, "SKILL.md")

REQUIRED_REFERENCES = [
    "process-discovery-framework.md",
    "automation-patterns.md",
    "tool-selection-guide.md",
    "risk-and-controls-checklist.md",
    "company-profile-template.md",
    "example-company-profile-regional-services.md",
    "output-templates.md",
]

OPTIONAL_SCRIPTS = [
    "generate_process_doc.py",
    "generate_qa_checklist.py",
    "validate_skill_structure.py",
]


def parse_frontmatter(text):
    match = re.match(r"^---\n(.*?)\n---\n", text, flags=re.DOTALL)
    if not match:
        return None

    frontmatter = {}
    for line in match.group(1).splitlines():
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        frontmatter[key.strip()] = value.strip()
    return frontmatter


def main():
    print("Atmet-Skill - Structure Validation")
    print(f"Root: {ROOT}")

    errors = []
    warnings = []

    print("\n[1/4] Checking SKILL.md...")
    if not os.path.exists(SKILL_FILE):
        errors.append("SKILL.md is missing.")
    else:
        with open(SKILL_FILE, "r", encoding="utf-8") as f:
            content = f.read()

        frontmatter = parse_frontmatter(content)
        if not frontmatter:
            errors.append("SKILL.md frontmatter is missing or invalid.")
        else:
            if not frontmatter.get("name"):
                errors.append("SKILL.md frontmatter missing 'name'.")
            if not frontmatter.get("description"):
                errors.append("SKILL.md frontmatter missing 'description'.")

    print("[2/4] Checking required reference files...")
    ref_dir = os.path.join(ROOT, "references")
    for filename in REQUIRED_REFERENCES:
        if not os.path.exists(os.path.join(ref_dir, filename)):
            errors.append(f"Missing reference file: {filename}")

    print("[3/4] Checking optional scripts...")
    script_dir = os.path.join(ROOT, "scripts")
    for filename in OPTIONAL_SCRIPTS:
        if not os.path.exists(os.path.join(script_dir, filename)):
            warnings.append(f"Optional script missing: {filename}")

    print("[4/4] Summary")
    if warnings:
        print("Warnings:")
        for warning in warnings:
            print(f"- {warning}")

    if errors:
        print("Errors:")
        for error in errors:
            print(f"- {error}")
        print("\nResult: INVALID")
        sys.exit(1)

    print("Result: VALID")
    sys.exit(0)


if __name__ == "__main__":
    main()
