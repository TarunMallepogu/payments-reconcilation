# Operational Thinking

## 1. Monitoring Metrics

- Pipeline Success Rate
- Failed Records Count
- Missing Settlement Count
- Difference > ₹1 Count
- Pipeline Execution Time

---

## 2. Backfill Strategy

- Fix the pipeline logic.
- Reload historical data for the affected period.
- Re-run reconciliation.
- Replace old warehouse data with corrected data.
- Maintain audit logs for all reprocessed records.

---

## 3. Security

- Mask merchant names in logs.
- Encrypt sensitive data at rest and in transit.
- Apply role-based access control (RBAC).
- Store secrets securely using Azure Key Vault or similar secret managers.
- Restrict warehouse access to authorized users only.