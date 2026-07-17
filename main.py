from datetime import datetime

from src.ingestion import (
    load_transactions,
    load_settlements,
    load_upi
)

from src.transformation import (
    reconcile_transactions,
    merge_upi
)

from src.validation import (
    run_quality_checks
)

from src.warehouse import (
    load_to_duckdb
)

# Load Data
transactions = load_transactions()
settlements = load_settlements()
upi = load_upi()

print("Transactions")
print(transactions.head())

print("\nSettlements")
print(settlements.head())

print("\nUPI Responses")
print(upi.head())

# Reconciliation
reconciled = reconcile_transactions(
    transactions,
    settlements
)

# Merge UPI
reconciled = merge_upi(
    reconciled,
    upi
)

# Ingestion Timestamp
reconciled["ingestion_timestamp"] = datetime.now()

# Data Quality Checks
reconciled = run_quality_checks(reconciled)

# Final Output Table
final_output = reconciled[[
    "txn_id",
    "amount",
    "settled_amount",
    "difference",
    "reconciliation_status",
    "response_code",
    "ingestion_timestamp"
]].rename(columns={
    "amount": "internal_amount",
    "reconciliation_status": "status",
    "response_code": "upi_response_code"
})

print("\nFinal Output Table")
print(final_output.head())

# Save CSV
final_output.to_csv(
    "output/reconciled_transactions.csv",
    index=False
)

# Save Parquet
final_output.to_parquet(
    "data/processed/reconciled_transactions.parquet",
    index=False
)

print("Processed parquet saved successfully!")

# Load to Warehouse
print(final_output.columns)
load_to_duckdb(final_output)

print("\nPipeline completed successfully!")