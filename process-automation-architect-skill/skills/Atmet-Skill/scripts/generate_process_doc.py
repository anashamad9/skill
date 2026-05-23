#!/usr/bin/env python3
"""Generate a Markdown automation plan from a JSON or simple YAML-like process file.

Usage:
    python scripts/generate_process_doc.py input.json output.md
"""

import json
import os
import sys
from datetime import datetime

REQUIRED_FIELDS = [
    "process_name",
    "trigger",
    "inputs",
    "steps",
    "outputs",
    "stakeholders",
]


def parse_simple_yaml(text):
    """Parse a minimal YAML-like format using only standard library.

    Supported patterns:
    - key: value
    - key:
      - item1
      - item2
    """
    result = {}
    current_list_key = None

    for raw_line in text.splitlines():
        line = raw_line.rstrip()
        stripped = line.strip()

        if not stripped or stripped.startswith("#"):
            continue

        if stripped.startswith("- "):
            if current_list_key is None:
                raise ValueError("List item found before a list key")
            result[current_list_key].append(stripped[2:].strip())
            continue

        if ":" in stripped:
            key, value = stripped.split(":", 1)
            key = key.strip()
            value = value.strip()

            if value == "":
                result[key] = []
                current_list_key = key
            else:
                result[key] = value
                current_list_key = None
            continue

        raise ValueError(f"Unsupported line in YAML-like input: {raw_line}")

    return result


def load_input(input_path):
    """Load process description from JSON first, then YAML-like fallback."""
    with open(input_path, "r", encoding="utf-8") as f:
        content = f.read()

    try:
        return json.loads(content)
    except json.JSONDecodeError:
        return parse_simple_yaml(content)


def ensure_list(value, field_name):
    """Normalize field values to list form."""
    if isinstance(value, list):
        return value
    if isinstance(value, str):
        return [value]
    raise ValueError(f"Field '{field_name}' must be a list or string")


def validate_payload(payload):
    """Validate required fields and normalize list fields."""
    missing = [field for field in REQUIRED_FIELDS if field not in payload]
    if missing:
        raise ValueError("Missing required fields: " + ", ".join(missing))

    payload["inputs"] = ensure_list(payload["inputs"], "inputs")
    payload["steps"] = ensure_list(payload["steps"], "steps")
    payload["outputs"] = ensure_list(payload["outputs"], "outputs")
    payload["stakeholders"] = ensure_list(payload["stakeholders"], "stakeholders")

    return payload


def render_markdown(payload):
    """Render a practical automation plan markdown document."""
    today = datetime.utcnow().strftime("%Y-%m-%d")

    lines = [
        f"# Automation Plan: {payload['process_name']}",
        "",
        f"Generated on: {today} (UTC)",
        "",
        "## 1. Current Process Understanding",
        f"- Process name: {payload['process_name']}",
        f"- Trigger: {payload['trigger']}",
        "",
        "## 2. Required Inputs",
    ]

    for item in payload["inputs"]:
        lines.append(f"- {item}")

    lines.extend(["", "## 3. Workflow Design"])

    for i, step in enumerate(payload["steps"], start=1):
        lines.append(f"{i}. {step}")

    lines.extend(["", "## 4. Outputs"])

    for item in payload["outputs"]:
        lines.append(f"- {item}")

    lines.extend(["", "## 5. Stakeholders"])

    for item in payload["stakeholders"]:
        lines.append(f"- {item}")

    lines.extend(
        [
            "",
            "## 6. QA and Controls",
            "- Validate required fields before each run.",
            "- Add approval gates for financial, client-facing, or destructive actions.",
            "- Log all execution outcomes and errors.",
            "- Define rollback and retry policies.",
            "",
            "## 7. Next Recommended Step",
            "- Run a pilot with sample data and stakeholder sign-off.",
            "",
        ]
    )

    return "\n".join(lines)


def main():
    if len(sys.argv) != 3:
        print("Usage: python scripts/generate_process_doc.py input.json output.md")
        sys.exit(1)

    input_path, output_path = sys.argv[1], sys.argv[2]

    if not os.path.exists(input_path):
        print(f"Error: input file not found: {input_path}")
        sys.exit(1)

    try:
        payload = load_input(input_path)
        payload = validate_payload(payload)
        markdown = render_markdown(payload)

        with open(output_path, "w", encoding="utf-8") as f:
            f.write(markdown)

        print(f"Automation plan generated: {output_path}")
    except Exception as exc:  # pylint: disable=broad-except
        print(f"Error: {exc}")
        sys.exit(1)


if __name__ == "__main__":
    main()
