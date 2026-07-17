import pandas as pd
import json

def load_transactions():
    df = pd.read_csv("data/raw/transactions.csv", header=1)
    df = df.loc[:, ~df.columns.str.contains("^Unnamed")]
    return df


def load_settlements():
    df = pd.read_csv("data/raw/settlements.csv", header=1)
    df = df.loc[:, ~df.columns.str.contains("^Unnamed")]
    return df


def load_upi():
    with open("data/raw/upi_responses.json", "r") as file:
        df = pd.DataFrame(json.load(file))
    return df