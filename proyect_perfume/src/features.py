import pandas as pd
import numpy as np

def build_features(df):

    # No hace falta volver a limpiar columnas aquí
    df = df.copy()

    # 1️⃣ Price segment
    df["price_segment"] = pd.cut(
        df["price"],
        bins=[0, 150, 250, 400],
        labels=["Entry", "Premium", "Luxury"],
        include_lowest=True
    )

    # 2️⃣ Revenue per unit
    df["revenue_per_unit"] = np.where(
        df["units_sold"] > 0,
        df["revenue"] / df["units_sold"],
        np.nan
    )

    # 3️⃣ Peak month flag
    df["is_peak_month"] = df["month"].isin(
        ["January", "July", "September"]
    )

    return df