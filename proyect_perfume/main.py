from src.io import load_csv
from src.cleaning import clean_columns, validate_revenue
from src.features import build_features
from src.utils import assert_columns
from src.viz import (
    plot_revenue_by_brand,
    plot_price_distribution,
    plot_price_vs_revenue
)


def main():

    print("🔹 Cargando datos...")
    df = load_csv("data/raw/luxury_perfume.csv")

    print("🔹 Limpiando columnas...")
    df = clean_columns(df)

    print("🔹 Validando revenue...")
    df = validate_revenue(df)

    # Validación de columnas requeridas
    required_columns = ["brand", "price", "units_sold", "revenue"]
    assert_columns(df, required_columns)

    print("🔹 Creando features...")
    df = build_features(df)

    print("🔹 Exportando dataset limpio...")
    df.to_csv("data/processed/clean_dataset.csv", index=False)

    print("🔹 Generando visualizaciones...")
    plot_revenue_by_brand(df)
    plot_price_distribution(df)
    plot_price_vs_revenue(df)

    print("✅ Pipeline ejecutado correctamente.")


if __name__ == "__main__":
    main()