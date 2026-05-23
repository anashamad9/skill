# Tool Selection Guide

Choose tools based on complexity, reliability needs, data volume, and team capability.

## Google Sheets
- When to use: lightweight operations and collaborative tracking.
- Pros: easy sharing, low setup.
- Cons: weak version control, scale limits.
- Complexity: low.
- Good for: quick prototypes, low-volume workflows.
- Avoid when: large datasets or strict audit requirements.

## Excel
- When to use: offline finance/ops analysis.
- Pros: strong formulas, pivot familiarity.
- Cons: file fragmentation, manual handoffs.
- Complexity: low to medium.
- Good for: structured periodic reporting.
- Avoid when: multi-user real-time process automation.

## Apps Script
- When to use: automation around Google Workspace.
- Pros: native to Sheets/Gmail/Drive.
- Cons: runtime quotas, testing limitations.
- Complexity: medium.
- Good for: reminders, sheet transforms, document generation.
- Avoid when: heavy ETL or strict reliability SLAs.

## Python
- When to use: custom automation, validation, integrations.
- Pros: flexible, robust libraries, good testing support.
- Cons: needs engineering practices and deployment discipline.
- Complexity: medium to high.
- Good for: transformation pipelines, rule engines.
- Avoid when: team cannot maintain code.

## SQL / BigQuery / Postgres
- When to use: data processing and reporting pipelines.
- Pros: scalable querying, reproducible logic.
- Cons: requires schema discipline.
- Complexity: medium.
- Good for: aggregations, reconciliation, anomaly detection.
- Avoid when: source data is purely unstructured and tiny.

## Zapier / Make
- When to use: fast no-code integrations.
- Pros: rapid setup, large connector ecosystem.
- Cons: cost at scale, logic complexity limits.
- Complexity: low to medium.
- Good for: simple cross-tool routing.
- Avoid when: advanced branching, heavy data transforms.

## Airtable
- When to use: operations database with lightweight workflows.
- Pros: friendly UI, forms/views, quick internal tools.
- Cons: cost and record limits.
- Complexity: low to medium.
- Good for: approval queues, ops tracking.
- Avoid when: very high volume transactional data.

## Slack / Teams / Pumble
- When to use: alerts, approvals, status notifications.
- Pros: immediate communication, workflow visibility.
- Cons: noisy channels, dependency on user response speed.
- Complexity: low.
- Good for: exception alerts and review prompts.
- Avoid when: critical actions require immutable audit stores.

## Gmail / Outlook
- When to use: external and internal communication flows.
- Pros: universal communication channel.
- Cons: risk of mis-send, thread sprawl.
- Complexity: low.
- Good for: approved reminders and updates.
- Avoid when: high-frequency transactional messaging.

## Looker Studio / Power BI / Tableau
- When to use: analytics visualization and KPI tracking.
- Pros: dashboards, stakeholder visibility.
- Cons: can mask upstream data quality issues.
- Complexity: medium.
- Good for: executive summaries, performance tracking.
- Avoid when: no stable data model exists.

## APIs
- When to use: direct system integration.
- Pros: control, scale, near-real-time automation.
- Cons: auth/security complexity.
- Complexity: medium to high.
- Good for: reliable syncs and operational actions.
- Avoid when: no technical owner available.

## MCP Servers
- When to use: agent tooling integrations in controlled environments.
- Pros: structured tool access and policy boundaries.
- Cons: integration maturity varies by stack.
- Complexity: medium.
- Good for: agent-assisted orchestration.
- Avoid when: unsupported by the operating environment.

## Cron Jobs
- When to use: predictable time-based jobs.
- Pros: simple and stable scheduling.
- Cons: limited observability by default.
- Complexity: low.
- Good for: routine batch workflows.
- Avoid when: event-driven or low-latency workflows are needed.

## GitHub Actions
- When to use: CI-driven automation and scheduled scripts.
- Pros: version-controlled pipelines, logs, permissions model.
- Cons: runner/resource constraints.
- Complexity: medium.
- Good for: repeatable script-based workflows.
- Avoid when: workflows depend on private network resources not available to runners.

## Internal Admin Tools
- When to use: existing business systems already centralize process control.
- Pros: contextual controls and user familiarity.
- Cons: custom development overhead.
- Complexity: medium to high.
- Good for: long-term operational workflows.
- Avoid when: low-frequency process does not justify build cost.
