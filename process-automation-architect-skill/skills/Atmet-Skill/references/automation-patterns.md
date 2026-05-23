# Automation Patterns

## 1) Scheduled Report Generation
- When to use: recurring KPI or finance reports.
- Trigger: daily/weekly/monthly schedule.
- Inputs: warehouse data, spreadsheet tabs, CRM exports.
- Tools: SQL + Python, Apps Script, BI scheduled exports.
- Workflow: query data -> validate -> render report -> notify.
- Risks: stale data, timezone misalignment.
- Suggested implementation: schedule + preflight checks + publish log.

## 2) Email Reminder Workflow
- When to use: payment follow-ups, missing-data reminders.
- Trigger: due date reached or exception detected.
- Inputs: recipient list, due dates, status flags.
- Tools: Zapier/Make, Apps Script, Python + SMTP/API.
- Workflow: detect overdue -> draft message -> optional approval -> send.
- Risks: wrong recipient, duplicate sends.
- Suggested implementation: idempotency key + approval for sensitive messages.

## 3) Approval Workflow
- When to use: payout, invoice, client-facing, legal-impact actions.
- Trigger: request submitted.
- Inputs: request details, approver matrix, thresholds.
- Tools: Airtable, Forms + Script, Slack/Teams approvals.
- Workflow: submit -> route -> approve/reject -> log -> execute.
- Risks: bypassed approval, unclear ownership.
- Suggested implementation: enforce gate before final action.

## 4) Data Validation Workflow
- When to use: source files with frequent errors.
- Trigger: new file/upload/API sync.
- Inputs: schema rules, reference data.
- Tools: Python, SQL checks, spreadsheet validation.
- Workflow: ingest -> validate -> classify errors -> notify owner.
- Risks: false positives, silent failures.
- Suggested implementation: severity levels + error dashboards.

## 5) File Ingestion Workflow
- When to use: recurring CSV/XLSX imports.
- Trigger: file added to drive/bucket/folder.
- Inputs: files, schema map, destination table.
- Tools: Python, ETL jobs, cloud storage events.
- Workflow: detect -> parse -> validate -> load -> archive.
- Risks: schema drift, partial loads.
- Suggested implementation: quarantine invalid files.

## 6) Dashboard Refresh Workflow
- When to use: BI dashboards depend on batch refresh.
- Trigger: schedule or data arrival event.
- Inputs: source queries, refresh token/credentials.
- Tools: BI APIs, SQL jobs, orchestrators.
- Workflow: refresh source -> refresh dashboard -> notify.
- Risks: stale cache, hidden query failures.
- Suggested implementation: post-refresh health check.

## 7) API Sync Workflow
- When to use: cross-system data synchronization.
- Trigger: schedule or webhook.
- Inputs: source IDs, changed records, API credentials.
- Tools: Python/Node, webhook handlers, MCP tools.
- Workflow: fetch delta -> transform -> upsert -> reconcile.
- Risks: rate limits, duplicate writes.
- Suggested implementation: retry with backoff + dedupe keys.

## 8) Exception Alerting Workflow
- When to use: ops team needs rapid awareness of failures.
- Trigger: validation failure or SLA breach.
- Inputs: error metadata, severity, owner map.
- Tools: Slack/Teams/Pumble, email, incident tools.
- Workflow: detect -> classify -> route -> track resolution.
- Risks: alert fatigue.
- Suggested implementation: thresholds + suppression windows.

## 9) Human-in-the-Loop Workflow
- When to use: automation with judgment or compliance checks.
- Trigger: model/system suggestion generated.
- Inputs: recommendation payload + context evidence.
- Tools: internal queue, form approval, task board.
- Workflow: prepare recommendation -> review -> approve -> execute.
- Risks: bottlenecks, unclear accountability.
- Suggested implementation: SLA for review + fallback owner.

## 10) Fraud/Quality Monitoring Workflow
- When to use: anomaly or abuse risk exists.
- Trigger: threshold breach or suspicious pattern.
- Inputs: metrics, baselines, account history.
- Tools: SQL anomaly checks, rules engine, BI alerts.
- Workflow: detect -> score risk -> hold action -> review.
- Risks: false flags, missed fraud.
- Suggested implementation: layered rules + analyst review.

## 11) Finance Handoff Workflow
- When to use: validated operational outputs feed invoicing/payout.
- Trigger: period close or validation completion.
- Inputs: approved records, rates, currency rules.
- Tools: spreadsheet control sheets, ERP/API, scripts.
- Workflow: finalize data -> approval -> export/handoff -> archive.
- Risks: incorrect amounts, reconciliation mismatch.
- Suggested implementation: dual approval + reconciliation report.

## 12) Client Communication Workflow
- When to use: recurring client updates or issue notifications.
- Trigger: milestone reached or issue detected.
- Inputs: client contact map, approved message templates.
- Tools: CRM, email tools, collaboration platforms.
- Workflow: draft -> review -> send -> log communication.
- Risks: incorrect claims, tone mismatch.
- Suggested implementation: mandatory review for external messages.
