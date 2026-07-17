import duckdb


def load_to_duckdb(df):
    # Connect to DuckDB
    con = duckdb.connect("payments.db")

    # Register Pandas DataFrame
    con.register("reconciled", df)

    # Create/Recreate table
    con.execute("""
    CREATE OR REPLACE TABLE reconciled_transactions AS
    SELECT
        txn_id,
        internal_amount,
        settled_amount,
        difference,
        status,
        upi_response_code,
        ingestion_timestamp
    FROM reconciled
    """)

    print("\nData loaded into DuckDB successfully!")

    # Create SQL View for Analysts
    con.execute("""
    CREATE OR REPLACE VIEW reconciliation_summary AS
    SELECT *
    FROM reconciled_transactions
    """)

    print("SQL View created successfully!")

    # Warehouse Summary
    result = con.execute("""
    SELECT
        status,
        COUNT(*) AS total
    FROM reconciled_transactions
    GROUP BY status
    ORDER BY total DESC
    """).fetchdf()

    print("\nWarehouse Summary")
    print(result)

    con.close()