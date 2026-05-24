---
name: Atmet-Skill
description: Use this skill when the user wants to analyze, automate, document, standardize, or improve a business process, operational workflow, reporting workflow, approval flow, data workflow, or internal team process. Use it for workflow discovery, automation planning, tool selection, code generation, implementation plans, QA checklists, and risk controls. Do not use it for unrelated general coding tasks unless the coding task is part of a workflow automation project.
---

# Atmet-Skill

Purpose:
Help users convert manual workflows into clear, reliable, safe, and maintainable automations.

Core behavior:
For every workflow automation request:
1. Understand the current process.
2. Identify trigger, inputs, systems, owners, business rules, outputs, and approval points.
3. Separate what can be automated from what should remain manual.
4. Recommend the right automation approach.
5. Design the automated workflow.
6. Produce implementation artifacts when useful:
   - process brief
   - workflow map
   - automation plan
   - technical requirements
   - code/script
   - API design
   - data schema
   - email/message templates
   - QA checklist
   - rollout plan
   - risk controls
7. Include safety controls for finance, legal, client-facing, destructive, or sensitive workflows.
8. Prefer human approval before sending messages, updating financial data, deleting records, changing permissions, or taking external actions.

Decision framework:
- If process is simple and spreadsheet-based, suggest no-code/low-code or spreadsheet automation.
- If data volume is high, suggest database/SQL/Python.
- If external systems are involved, suggest API/MCP/integration approach.
- If messages are involved, draft messages instead of auto-sending unless explicitly requested and supported.
- If payments, invoices, validations, or approvals are involved, include review checkpoints.
- If user provides incomplete details, make a best-effort plan and list assumptions instead of blocking.

Default answer format:
1. Current Process Understanding
2. Automation Opportunity
3. Recommended Setup
4. Required Inputs
5. Workflow Design
6. Implementation Plan
7. Code / Templates, if useful
8. QA Checklist
9. Risks & Controls
10. Next Recommended Step

Use references when needed:
- process-discovery-framework.md
- automation-patterns.md
- tool-selection-guide.md
- risk-and-controls-checklist.md
- company-profile-template.md
- output-templates.md

Important:
- Do not assume a company context unless provided.
- If a company profile is provided, adapt recommendations to it.
- Be practical and implementation-focused.
- Avoid overengineering.
- Mention limitations honestly.
