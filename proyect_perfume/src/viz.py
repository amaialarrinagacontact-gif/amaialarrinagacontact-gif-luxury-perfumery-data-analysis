import matplotlib.pyplot as plt
import seaborn as sns


def plot_revenue_by_brand(df):

    if "brand" not in df.columns or "revenue" not in df.columns:
        raise ValueError("Required columns: 'brand' and 'revenue'")

    revenue_by_brand = (
        df.groupby("brand")["revenue"]
        .sum()
        .sort_values(ascending=False)
    )

    plt.figure(figsize=(8, 5))
    sns.barplot(
        x=revenue_by_brand.values,
        y=revenue_by_brand.index
    )

    plt.title("Total Revenue by Brand")
    plt.xlabel("Revenue")
    plt.ylabel("Brand")

    plt.tight_layout()
    plt.show()


def plot_price_distribution(df):

    plt.figure(figsize=(8, 5))
    sns.histplot(df["price"], kde=True)
    plt.title("Price Distribution")
    plt.xlabel("Price")
    plt.ylabel("Frequency")

    plt.tight_layout()
    plt.show()


def plot_price_vs_revenue(df):

    plt.figure(figsize=(8, 5))
    sns.scatterplot(data=df, x="price", y="revenue")
    plt.title("Price vs Revenue")
    plt.xlabel("Price")
    plt.ylabel("Revenue")

    plt.tight_layout()
    plt.show()