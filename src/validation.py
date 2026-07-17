import pandas as pd


def run_quality_checks(reconciled):
    # Difference > ₹1
    reconciled["difference_flag"] = reconciled["difference"].apply(
        lambda x: "Yes" if pd.notna(x) and x > 1 else "No"
    )

    # Negative Amount
    reconciled["negative_amount_flag"] = reconciled["amount"].apply(
        lambda x: "Yes" if x < 0 else "No"
    )

    # Missing Settlement
    reconciled["missing_in_settlement"] = reconciled["settled_amount"].isna().map(
        {True: "Yes", False: "No"}
    )

    return reconciled
