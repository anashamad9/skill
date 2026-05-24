#!/usr/bin/env python3
"""Generate a QA checklist Markdown file from a process description.

Usage:
    python scripts/generate_qa_checklist.py input.json output.md
"""

import json
import os
import sys
from datetime import datetime


def load_json(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def render_checklist(data):
    process_name = data.get("process_name", "Unnamed Process")
    trigger = data.get("trigger", "Not provided")

    lines = [
        f"# QA Checklist: {process_name}",
        "",
        f"Generated on: {datetime.utcnow().strftime('%Y-%m-%d')} (UTC)",
        f"Trigger: {trigger}",
        "",
        "## Data Validation",
        "- [ ] Required fields are present.",
        "- [ ] Data types and formats are valid.",
        "- [ ] Duplicate records are detected/prevented.",
        "",
        "## Access Control",
        "- [ ] Permissions follow least privilege.",
        "- [ ] Sensitive actions are restricted.",
        "",
        "## Approval",
        "- [ ] Approval gates are defined for high-risk actions.",
        "- [ ] Backup approver path exists.",
        "",
        "## Error Handling",
        "- [ ] Failures are captured with clear error messages.",
        "- [ ] Retry rules and escalation paths are documented.",
        "",
        "## Logging",
        "- [ ] Execution logs include timestamp, status, and key identifiers.",
        "- [ ] Audit evidence is retained where needed.",
        "",
        "## Rollback",
        "- [ ] Rollback procedure is written and tested.",
        "- [ ] Pre-change snapshots/exports are available.",
        "",
        "## Monitoring",
        "- [ ] Success/failure metrics are tracked.",
        "- [ ] Alert routing is configured for critical failures.",
        "",
        "## User Acceptance Testing",
        "- [ ] Stakeholders validated output quality.",
        "- [ ] Pilot run approved before full launch.",
        "",
    ]

    return "\n".join(lines)


def main():
    if len(sys.argv) != 3:
        print("Usage: python scripts/generate_qa_checklist.py input.json output.md")
        sys.exit(1)

    input_path, output_path = sys.argv[1], sys.argv[2]

    if not os.path.exists(input_path):
        print(f"Error: input file not found: {input_path}")
        sys.exit(1)

    try:
        data = load_json(input_path)
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(render_checklist(data))
        print(f"QA checklist generated: {output_path}")
    except json.JSONDecodeError as exc:
        print(f"Error: input must be valid JSON ({exc})")
        sys.exit(1)
    except Exception as exc:  # pylint: disable=broad-except
        print(f"Error: {exc}")
        sys.exit(1)


if __name__ == "__main__":
    main()
