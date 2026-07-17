# Near-Real-Time Payments Reconciliation Pipeline

A production-inspired Data Engineering project that reconciles payment transactions from multiple sources, performs data quality validations, and loads the reconciled data into a DuckDB warehouse for analytics.

This project was built as part of a Data Engineer assignment to simulate a real-world payments reconciliation pipeline used by fintech companies.

---

# Project Overview

Modern payment systems receive transaction information from multiple sources:

- Internal Transaction Ledger
- Bank Settlement Files
- UPI/NPCI Response Logs

Since these systems are independent, transaction data may become inconsistent due to settlement delays, amount mismatches, failed payments, or missing records.

This pipeline ingests data from all sources, reconciles them, validates data quality, and serves the final reconciled dataset for downstream analytics.

---

# Features

- Multi-source data ingestion
- Payment reconciliation using transaction IDs
- Difference calculation between internal and settled amounts
- Reconciliation status generation
- UPI response integration
- Data quality validation
- Local Data Lake (Parquet)
- CSV output generation
- DuckDB warehouse loading
- SQL View creation for analytics
- Modular pipeline architecture

---

# Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Pipeline Development |
| Pandas | Data Processing |
| DuckDB | Data Warehouse |
| Parquet | Data Lake Storage |
| JSON | UPI Response Logs |
| CSV | Source Files |
| SQL | Analytics Queries |

---

# Project Structure

```
payments-reconciliation/

│
├── data/
│   ├── raw/
│   │   ├── transactions.csv
│   │   ├── settlements.csv
│   │   └── upi_responses.json
│   │
│   └── processed/
│       └── reconciled_transactions.parquet
│
├── output/
│   └── reconciled_transactions.csv
│
├── src/
│   ├── ingestion.py
│   ├── transform.py
│   ├── quality.py
│   └── warehouse.py
│
├── payments.db
├── main.py
├── requirements.txt
└── README.md
```

---

# Data Pipeline

```
CSV (Transactions)
        │
        ▼
CSV (Settlements)
        │
        ▼
JSON (UPI Logs)
        │
        ▼
Data Ingestion
        │
        ▼
Transformation
        │
        ▼
Reconciliation
        │
        ▼
Data Quality Checks
        │
        ▼
Parquet (Data Lake)
        │
        ▼
DuckDB Warehouse
        │
        ▼
SQL View
        │
        ▼
Analytics
```

---

# Reconciliation Logic

Transactions are joined with settlement records using **txn_id**.

The pipeline calculates

```
Difference = Internal Amount - Settled Amount
```

Status is assigned as:

| Condition | Status |
|-----------|---------|
| Difference = 0 | Matched |
| Difference ≠ 0 | Mismatch |
| Settlement Missing | Pending |

---

# Data Quality Checks

The pipeline performs multiple validation checks.

### Difference Check

Flags records where

```
Difference > ₹1
```

---

### Missing Settlement Check

Flags transactions that are missing from settlement data.

---

### Negative Amount Validation

Flags transactions where

```
Amount < 0
```

---

# Final Output Schema

| Column |
|---------|
| txn_id |
| internal_amount |
| settled_amount |
| difference |
| status |
| upi_response_code |
| ingestion_timestamp |

---

# Data Warehouse

The reconciled dataset is loaded into DuckDB.

Table:

```
reconciled_transactions
```

SQL View:

```
reconciliation_summary
```

Example query

```sql
SELECT status,
COUNT(*)
FROM reconciled_transactions
GROUP BY status;
```

---

# Output Files

Generated after every successful pipeline execution.

```
output/
    reconciled_transactions.csv

data/processed/
    reconciled_transactions.parquet

payments.db
```

---

# How to Run

Clone the repository

```bash
git clone <repository-url>
```

Create virtual environment

```bash
python -m venv venv
```

Activate environment

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run pipeline

```bash
python main.py
```

---

# Sample Output

```
Warehouse Summary

Status        Total

Mismatch        8
Matched         4
Pending         3
```

---

# Future Improvements

- Apache Airflow orchestration
- Kafka-based streaming ingestion
- S3/MinIO Data Lake
- dbt transformations
- Grafana dashboard
- Great Expectations data quality
- Docker deployment
- CI/CD with GitHub Actions

---

# Production Considerations

The pipeline is designed keeping production best practices in mind:

- Modular architecture
- Idempotent processing
- Data quality validation
- Audit columns
- Warehouse loading
- Analytics-ready schema
- Easy extensibility

---

# Author

**Tarun**

Data Engineering Project

```
Near-Real-Time Payments Reconciliation Pipeline
```