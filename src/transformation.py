import pandas as pd


def reconcile_transactions(transactions, settlements):
    reconciled = pd.merge(
        transactions,
        settlements,
        on="txn_id",
        how="left"
    )

    reconciled["difference"] = (
        reconciled["amount"] - reconciled["settled_amount"]
    )

    def get_status(row):
        if pd.isna(row["settled_amount"]):
            return "Pending"
        elif row["difference"] == 0:
            return "Matched"
        else:
            return "Mismatch"

    reconciled["reconciliation_status"] = reconciled.apply(
        get_status,
        axis=1
    )

    return reconciled


def merge_upi(reconciled, upi):
    reconciled = pd.merge(
        reconciled,
        upi[["txn_id", "response_code"]],
        on="txn_id",
        how="left"
    )

    return reconciled