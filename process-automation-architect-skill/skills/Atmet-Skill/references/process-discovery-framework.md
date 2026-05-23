# Process Discovery Framework

Use this framework before proposing implementation.

## 1) Discovery Questions
- What is the process name and business goal?
- What starts the process (trigger event/time/action)?
- Which teams and roles are involved?
- What systems/tools are used today?
- What output is expected and by when?
- What is the current success metric?

## 2) Trigger Analysis
- Trigger type: scheduled, event-based, manual, or hybrid.
- Trigger owner: who initiates or confirms start.
- Trigger reliability: always available or sometimes delayed.
- Trigger guardrails: conditions that must be true before run.

## 3) Input / Output Mapping
- Inputs:
  - Source system
  - Data owner
  - Required fields
  - Validation rules
- Outputs:
  - Destination system
  - Consumer audience
  - Format (email/report/file/API payload)
  - SLA/time expectations

## 4) Stakeholder Mapping
- Process owner
- Operators
- Approvers
- Consumers
- Escalation contacts

Questions:
- Who owns each step?
- Who approves final action?
- Who is accountable for errors?

## 5) Manual Step Detection
For each step identify:
- Is this purely repetitive?
- Is this a judgment decision?
- Is this exception handling?
- Is this compliance sign-off?

Automate repetitive tasks first, preserve human review for risk-heavy decisions.

## 6) Business Rule Extraction
Capture rules as explicit `if/then` statements:
- Thresholds
- Date windows
- Channel selection
- Priority logic
- Approval conditions

Questions:
- What decisions are made manually today?
- Which rules change frequently?
- Which rules are undocumented?

## 7) Exception Handling
List expected and unexpected failures:
- Missing data
- Invalid data format
- External API timeout
- Duplicate records
- Approval not received

Questions:
- What errors happen most often?
- What happens when data is missing?
- Who resolves failed runs?

## 8) Approval Mapping
Document approval gates:
- Required before sending to client
- Required before financial updates/payouts
- Required before record deletion or permission changes

Questions:
- What must be approved before final action?
- Who can override?
- Is audit evidence required?

## 9) Data Quality Checks
- Required fields present
- Data types valid
- Currency/unit consistency
- Duplicate detection
- Cross-source reconciliation

## 10) Ownership and SLA Mapping
For each stage define:
- Owner
- Backup owner
- SLA target
- Escalation path

Deliverables after discovery:
- Current-state process map
- Candidate automation opportunities
- Risk and control requirements
- Implementation priority recommendation
