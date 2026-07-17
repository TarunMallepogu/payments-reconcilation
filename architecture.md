# Near-Real-Time Payments Reconciliation Pipeline Architecture

```text
                        Near-Real-Time Payments Reconciliation Pipeline

┌──────────────────────┐
│ Internal Ledger       │
│ PostgreSQL / MySQL    │
│ transactions.csv      │
└──────────┬────────────┘
           │
           │
┌──────────▼────────────┐
│ Bank Settlement Files │
│ CSV / Parquet         │
└──────────┬────────────┘
           │
           │
┌──────────▼────────────┐
│ UPI / NPCI Logs       │
│ JSON / Webhook/Kafka  │
└──────────┬────────────┘
           │
           ▼
══════════════════════════════════════════════
            INGESTION LAYER
══════════════════════════════════════════════

• Read CSV files
• Read JSON logs
• Schema Validation
• Duplicate Check
• Null Handling

           │
           ▼
══════════════════════════════════════════════
             STAGING LAYER
══════════════════════════════════════════════

Local Data Lake

data/raw/
 ├── transactions.csv
 ├── settlements.csv
 └── upi_responses.json

           │
           ▼
══════════════════════════════════════════════
         TRANSFORMATION LAYER
══════════════════════════════════════════════

Python + Pandas

✓ Join Transactions & Settlements
✓ Merge UPI Responses
✓ Calculate Difference
✓ Generate Reconciliation Status
✓ Add Ingestion Timestamp

           │
           ▼
══════════════════════════════════════════════
         DATA QUALITY LAYER
══════════════════════════════════════════════

✓ Difference > ₹1
✓ Missing Settlement
✓ Negative Amount Validation
✓ Schema Validation
✓ Duplicate Detection

           │
           ▼
══════════════════════════════════════════════
          PROCESSED DATA LAKE
══════════════════════════════════════════════

data/processed/

reconciled_transactions.parquet

           │
           ▼
══════════════════════════════════════════════
            SERVING LAYER
══════════════════════════════════════════════

DuckDB Warehouse

Table
------
reconciled_transactions

SQL View
--------
reconciliation_summary

           │
           ▼
══════════════════════════════════════════════
         ANALYTICS / REPORTING
══════════════════════════════════════════════

• Warehouse Summary
• SQL Queries
• CSV Export
• Dashboard (Grafana / Metabase)
• BI Reporting

──────────────────────────────────────────────

Production Enhancements

Airflow
    │
    ├── Schedule Pipeline
    ├── Retry Failed Tasks
    ├── Dependency Management
    └── Monitoring

Failure Handling

• Retry Failed Jobs
• Dead Letter Queue (DLQ)
• Pipeline Logging
• Error Notifications

Scalability

• Partitioned Parquet Files
• Incremental Processing
• Kafka Streaming
• Distributed Spark Processing
• Auto Scaling Compute
```