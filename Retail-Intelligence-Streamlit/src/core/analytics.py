from pathlib import Path

import numpy as np
import pandas as pd


BASE_DIR = Path(__file__).resolve().parents[2]

PROCESSED_FILE = (
    BASE_DIR / "data" / "processed" / "retail_processed.csv"
)


# --------------------------------------------------
# 1. Load processed dataset
# --------------------------------------------------

def load_processed_data():

    if not PROCESSED_FILE.exists():
        raise FileNotFoundError(
            "Processed dataset not found. "
            "Run preprocessing.py first."
        )

    return pd.read_csv(PROCESSED_FILE)


# --------------------------------------------------
# 2. Safe division
# --------------------------------------------------

def safe_divide(numerator, denominator):

    if denominator == 0:
        return None

    return numerator / denominator


# --------------------------------------------------
# 3. Executive business KPIs
# --------------------------------------------------

def calculate_kpis(df):

    total_sales = df["Sales"].sum()
    total_profit = df["Profit"].sum()

    total_orders = df["Order ID"].nunique()
    total_customers = df["Customer ID"].nunique()
    total_products = df["Product ID"].nunique()

    total_quantity = df["Quantity"].sum()
    total_shipping = df["Shipping Cost"].sum()

    total_records = len(df)

    profitable_records = int(
        (df["Profit"] > 0).sum()
    )

    loss_records = int(
        (df["Profit"] < 0).sum()
    )

    breakeven_records = int(
        (df["Profit"] == 0).sum()
    )

    profit_margin = safe_divide(
        total_profit, total_sales
    )

    average_order_value = safe_divide(
        total_sales, total_orders
    )

    loss_rate = safe_divide(
        loss_records, total_records
    )

    return {
        "Total Sales": round(float(total_sales), 2),

        "Total Profit": round(float(total_profit), 2),

        "Profit Margin (%)": (
            round(profit_margin * 100, 2)
            if profit_margin is not None else None
        ),

        "Unique Order IDs": int(total_orders),

        "Unique Customer IDs": int(total_customers),

        "Unique Product IDs": int(total_products),

        "Total Quantity": int(total_quantity),

        "Total Shipping Cost": round(
            float(total_shipping), 2
        ),

        "Average Order Value": (
            round(float(average_order_value), 2)
            if average_order_value is not None else None
        ),

        "Average Discount (%)": (
            round(float(df["Discount"].mean() * 100), 2)
            if total_records else None
        ),

        "Total Records": total_records,

        "Profitable Records": profitable_records,

        "Loss Records": loss_records,

        "Break-even Records": breakeven_records,

        "Loss Rate (%)": (
            round(loss_rate * 100, 2)
            if loss_rate is not None else None
        )
    }


# --------------------------------------------------
# 4. Common business aggregation
# --------------------------------------------------

def aggregate_performance(df, group_columns):

    result = (
        df.groupby(group_columns, as_index=False)
        .agg(
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Orders=("Order ID", "nunique"),
            Quantity=("Quantity", "sum"),
            Shipping_Cost=("Shipping Cost", "sum"),
            Records=("Row ID", "count")
        )
    )

    result["Profit_Margin"] = (
        result["Profit"]
        .div(result["Sales"].replace(0, np.nan))
        .mul(100)
    )

    return result.round(2)


# --------------------------------------------------
# 5. Annual performance
# --------------------------------------------------

def annual_performance(df):

    result = aggregate_performance(df, ["Year"])

    result = result.sort_values("Year")

    previous_sales = result["Sales"].shift(1)

    result["Sales_Growth_Pct"] = (
        (result["Sales"] - previous_sales)
        .div(previous_sales.replace(0, np.nan))
        .mul(100)
        .where(result["Year"].diff().eq(1))
    )

    return result.round(2)


# --------------------------------------------------
# 6. Weekly performance
# --------------------------------------------------

def weekly_performance(df):

    result = aggregate_performance(
        df, ["Year", "Week", "Year_Week"]
    )

    return result.sort_values(
        ["Year", "Week"]
    ).reset_index(drop=True)


# --------------------------------------------------
# 7. Category performance
# --------------------------------------------------

def category_performance(df):

    return aggregate_performance(
        df, ["Category"]
    ).sort_values("Sales", ascending=False)


# --------------------------------------------------
# 8. Subcategory performance
# --------------------------------------------------

def subcategory_performance(df):

    return aggregate_performance(
        df, ["Category", "Sub-Category"]
    ).sort_values("Sales", ascending=False)


# --------------------------------------------------
# 9. Regional performance
# --------------------------------------------------

def regional_performance(df):

    return aggregate_performance(
        df, ["Market", "Region"]
    ).sort_values("Sales", ascending=False)


# --------------------------------------------------
# 10. Country performance
# --------------------------------------------------

def country_performance(df):

    return aggregate_performance(
        df, ["Country"]
    ).sort_values("Sales", ascending=False)


# --------------------------------------------------
# 11. Customer segment performance
# --------------------------------------------------

def segment_performance(df):

    return aggregate_performance(
        df, ["Segment"]
    ).sort_values("Sales", ascending=False)


# --------------------------------------------------
# 12. Profitability distribution
# --------------------------------------------------

def profitability_distribution(df):

    return (
        df["Profit_Status"]
        .value_counts()
        .reindex(
            ["Profitable", "Loss", "Break-even"],
            fill_value=0
        )
        .rename_axis("Status")
        .reset_index(name="Records")
    )


# --------------------------------------------------
# 13. Top-performing products
# --------------------------------------------------

def top_products(df, limit=10):

    return (
        aggregate_performance(
            df, ["Product ID", "Product Name"]
        )
        .sort_values("Profit", ascending=False)
        .head(limit)
    )


# --------------------------------------------------
# 14. Loss-making products
# --------------------------------------------------

def loss_making_products(df, limit=10):

    result = aggregate_performance(
        df, ["Product ID", "Product Name"]
    )

    return (
        result[result["Profit"] < 0]
        .sort_values("Profit")
        .head(limit)
    )


# --------------------------------------------------
# 15. Statistical correlation
# --------------------------------------------------

def correlation_analysis(df):

    columns = [
        "Sales",
        "Profit",
        "Quantity",
        "Discount",
        "Shipping Cost"
    ]

    return df[columns].corr().round(3)


# --------------------------------------------------
# 16. Statistical summary
# --------------------------------------------------

def statistical_summary(df):

    columns = [
        "Sales",
        "Profit",
        "Quantity",
        "Discount",
        "Shipping Cost"
    ]

    return df[columns].describe().round(2)


# --------------------------------------------------
# 17. Execute analytics engine
# --------------------------------------------------

if __name__ == "__main__":

    df = load_processed_data()

    print("\n" + "=" * 65)
    print("RETAIL INTELLIGENCE - BUSINESS ANALYTICS")
    print("=" * 65)

    print("\nEXECUTIVE BUSINESS KPIs")
    print("-" * 65)

    for key, value in calculate_kpis(df).items():

        if value is None:
            print(f"{key:<28}: N/A")

        elif isinstance(value, float):
            print(f"{key:<28}: {value:,.2f}")

        else:
            print(f"{key:<28}: {value:,}")

    print("\nANNUAL PERFORMANCE")
    print(annual_performance(df).to_string(index=False))

    print("\nCATEGORY PERFORMANCE")
    print(category_performance(df).to_string(index=False))

    print("\nCUSTOMER SEGMENT PERFORMANCE")
    print(segment_performance(df).to_string(index=False))

    print("\nPROFITABILITY DISTRIBUTION")
    print(
        profitability_distribution(df)
        .to_string(index=False)
    )

    print("\nTOP 5 PROFITABLE PRODUCTS")
    print(top_products(df, 5).to_string(index=False))

    print("\nTOP 5 LOSS-MAKING PRODUCTS")
    print(loss_making_products(df, 5).to_string(index=False))

    print("\nCORRELATION ANALYSIS")
    print(correlation_analysis(df))

    print("\nSTATISTICAL SUMMARY")
    print(statistical_summary(df))

    print("\n" + "=" * 65)
    print("BUSINESS ANALYTICS COMPLETED SUCCESSFULLY")
    print("=" * 65)