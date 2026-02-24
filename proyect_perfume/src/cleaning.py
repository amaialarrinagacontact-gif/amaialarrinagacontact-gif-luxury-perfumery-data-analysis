import pandas as pd


def clean_columns(df):

    df.columns = df.columns.str.strip().str.lower()

    df.columns = (
        df.columns
        .str.replace(" (€)", "", regex=False)
        .str.replace("(€)", "", regex=False)
    )

    return df


def validate_revenue(df):

    if "price" not in df.columns or "units_sold" not in df.columns:
        raise ValueError("Missing required columns: price or units_sold")

    # Si no existe revenue, lo creamos
    if "revenue" not in df.columns:
        df["revenue"] = df["price"] * df["units_sold"]
    else:
        calculated = df["price"] * df["units_sold"]
        mismatch = df["revenue"] != calculated

        if mismatch.any():
            print("⚠️ Revenue inconsistency detected. Recalculating.")
            df.loc[mismatch, "revenue"] = calculated[mismatch]

    return df