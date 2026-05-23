# Risk and Controls Checklist

Use this checklist before enabling automation in production.

## Data Accuracy
- [ ] Required fields are validated before processing.
- [ ] Currency, timezone, and units are standardized.
- [ ] Cross-source reconciliation is documented.
- [ ] Duplicate detection rules are active.

## Access Permissions
- [ ] Principle of least privilege is applied.
- [ ] Service accounts and users are separated.
- [ ] Sensitive operations require restricted roles.

## Privacy
- [ ] Personal/sensitive data fields are identified.
- [ ] Data retention policy is defined.
- [ ] Logs do not leak confidential values.

## Audit Trail
- [ ] Actions are timestamped with actor/source.
- [ ] Approval decisions are stored.
- [ ] Output versions are traceable.

## Human Approval
- [ ] Approval gates exist for financial/client-facing/destructive actions.
- [ ] Backup approver path is defined.
- [ ] Override policy is documented.

## Rollback
- [ ] Rollback procedure is documented and tested.
- [ ] Previous state snapshot/export is available.
- [ ] Partial-failure recovery process exists.

## Error Logging
- [ ] Validation errors are categorized.
- [ ] Runtime errors include context and IDs.
- [ ] Alert routing is configured for high-severity failures.

## Duplicate Prevention
- [ ] Idempotency keys or run IDs are used.
- [ ] Re-run behavior is defined.

## Rate Limits
- [ ] External API limits are known and handled.
- [ ] Retry strategy uses backoff and max attempts.

## Financial Risk
- [ ] Payout/invoice calculations are reviewed.
- [ ] Approval and reconciliation are mandatory before posting.

## Client-Facing Communication Risk
- [ ] Messages are reviewed before send for sensitive cases.
- [ ] Recipient list verification is required.

## Legal / Compliance Review
- [ ] Relevant policy owner has reviewed process.
- [ ] Compliance constraints are documented in requirements.

## Security of API Keys
- [ ] Secrets are stored in approved secret manager/env vars.
- [ ] No keys in code, docs, or logs.

## Destructive Actions
- [ ] Delete/update actions require explicit safeguards.
- [ ] Dry-run mode exists for bulk changes.

## Monitoring
- [ ] Success/failure metrics are tracked.
- [ ] SLA breach alerts are configured.
- [ ] Weekly/monthly health review is assigned.
