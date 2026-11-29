from src.core.analytics import (
    calculate_kpis,
    annual_performance,
    category_performance,
    regional_performance
)


def generate_insights(df):
    """Generate rule-based business insights."""

    if df.empty:
        return "No records match the selected filters."

    kpis = calculate_kpis(df)

    annual = annual_performance(df)
    categories = category_performance(df)
    regions = regional_performance(df)

    best_year = annual.loc[
        annual["Sales"].idxmax()
    ]

    best_category = categories.loc[
        categories["Sales"].idxmax()
    ]

    valid_margins = categories.dropna(
        subset=["Profit_Margin"]
    )

    best_region = regions.loc[
        regions["Sales"].idxmax()
    ]

    insights = [
        "### Business Performance Insights",

        f"- **Highest sales year:** "
        f"{int(best_year['Year'])} "
        f"with sales of {best_year['Sales']:,.2f}.",

        f"- **Leading category:** "
        f"{best_category['Category']} "
        f"with sales of "
        f"{best_category['Sales']:,.2f}.",

        f"- **Leading market-region:** "
        f"{best_region['Market']} / "
        f"{best_region['Region']}.",

        f"- **Loss-making line items:** "
        f"{kpis['Loss Records']:,} "
        f"({kpis['Loss Rate (%)']:.2f}%)."
    ]

    if not valid_margins.empty:

        weak_category = valid_margins.loc[
            valid_margins["Profit_Margin"].idxmin()
        ]

        insights.append(
            f"- **Lowest category margin:** "
            f"{weak_category['Category']} "
            f"at {weak_category['Profit_Margin']:.2f}%."
        )

    return "\n\n".join(insights)