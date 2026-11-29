from pathlib import Path

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go

from src.core.analytics import (
    load_processed_data,
    annual_performance,
    weekly_performance,
    category_performance,
    regional_performance,
    profitability_distribution,
    correlation_analysis
)


# --------------------------------------------------
# Visualization configuration
# --------------------------------------------------

COLORS = {
    "Sales": "#2563EB",
    "Profit": "#059669",
    "Loss": "#DC2626",
    "Profitable": "#059669",
    "Break-even": "#94A3B8"
}

TEMPLATE = "plotly_white"

BASE_DIR = Path(__file__).resolve().parents[2]


def style_chart(fig):

    fig.update_layout(
        template=TEMPLATE,
        font=dict(
            family="Arial",
            size=13
        ),
        margin=dict(l=45, r=30, t=65, b=45),
        hovermode="closest",
        height=420,
        legend_title_text=""
    )

    return fig


# --------------------------------------------------
# 1. Annual sales and profit trends
# --------------------------------------------------

def annual_trend_chart(df):

    data = annual_performance(df)

    fig = px.line(
        data,
        x="Year",
        y=["Sales", "Profit"],
        markers=True,
        title="Annual Sales and Profit Trends",
        color_discrete_map=COLORS
    )

    fig.update_xaxes(dtick=1)

    fig.update_yaxes(
        title="Amount",
        tickformat=",.0f"
    )

    return style_chart(fig)


# --------------------------------------------------
# 2. Weekly performance
# --------------------------------------------------

def weekly_trend_chart(df):

    data = weekly_performance(df)

    fig = px.line(
        data,
        x="Year_Week",
        y=["Sales", "Profit"],
        title="Weekly Sales and Profit Performance",
        color_discrete_map=COLORS
    )

    fig.update_xaxes(
        type="category",
        nticks=15,
        tickangle=-45,
        title="Reported Year and Week"
    )

    fig.update_yaxes(title="Amount")

    return style_chart(fig)


# --------------------------------------------------
# 3. Category performance
# --------------------------------------------------

def category_chart(df):

    data = category_performance(df)

    fig = px.bar(
        data,
        x="Category",
        y=["Sales", "Profit"],
        barmode="group",
        title="Category-wise Sales and Profit",
        color_discrete_map=COLORS
    )

    fig.update_yaxes(title="Amount")

    return style_chart(fig)


# --------------------------------------------------
# 4. Category sales contribution
# --------------------------------------------------

def sales_contribution_chart(df):

    data = category_performance(df)

    fig = px.pie(
        data,
        names="Category",
        values="Sales",
        hole=0.55,
        title="Sales Contribution by Category",
        color_discrete_sequence=[
            "#2563EB",
            "#0D9488",
            "#F59E0B"
        ]
    )

    fig.update_traces(
        textposition="inside",
        textinfo="percent"
    )

    return style_chart(fig)


# --------------------------------------------------
# 5. Sales versus profit
# --------------------------------------------------

def sales_profit_scatter(df):

    # Limit rendered points for browser performance
    sample = df.sample(
        n=min(len(df), 10000),
        random_state=42
    )

    fig = px.scatter(
        sample,
        x="Sales",
        y="Profit",
        color="Category",
        opacity=0.55,
        title=(
            "Sales vs Profit "
            f"({len(sample):,} sampled line items)"
        ),
        hover_data=[
            "Region",
            "Discount",
            "Quantity"
        ]
    )

    fig.add_hline(
        y=0,
        line_dash="dash",
        line_color="#DC2626"
    )

    return style_chart(fig)


# --------------------------------------------------
# 6. Profit distribution
# --------------------------------------------------

def profit_histogram(df):

    fig = px.histogram(
        df,
        x="Profit",
        nbins=80,
        title="Distribution of Transaction Profit",
        color_discrete_sequence=["#6366F1"]
    )

    fig.update_yaxes(title="Number of Line Items")

    return style_chart(fig)


# --------------------------------------------------
# 7. Profit outlier analysis
# --------------------------------------------------

def profit_boxplot(df):

    fig = px.box(
        df,
        x="Category",
        y="Profit",
        color="Category",
        points="outliers",
        title="Profit Distribution and Outliers"
    )

    fig.update_layout(showlegend=False)

    return style_chart(fig)


# --------------------------------------------------
# 8. Correlation heatmap using Seaborn
# --------------------------------------------------

def correlation_heatmap(df):

    data = correlation_analysis(df)

    fig, ax = plt.subplots(figsize=(8, 5))

    sns.heatmap(
        data,
        annot=True,
        fmt=".2f",
        cmap="RdBu_r",
        center=0,
        vmin=-1,
        vmax=1,
        linewidths=0.5,
        square=True,
        ax=ax
    )

    ax.set_title(
        "Business Variable Correlation",
        fontsize=14,
        fontweight="bold"
    )

    plt.tight_layout()
    plt.close(fig)

    return fig


# --------------------------------------------------
# 9. Regional performance
# --------------------------------------------------

def regional_chart(df):

    data = regional_performance(df).copy()

    data["Market_Region"] = (
        data["Market"] + " / " + data["Region"]
    )

    data = (
        data.nlargest(15, "Sales")
        .sort_values("Sales")
    )

    fig = px.bar(
        data,
        x="Sales",
        y="Market_Region",
        color="Profit",
        orientation="h",
        title="Top 15 Market-Region Groups by Sales",
        color_continuous_scale="RdYlGn",
        color_continuous_midpoint=0
    )

    fig.update_yaxes(title="Market / Region")

    fig = style_chart(fig)

    fig.update_layout(height=520)

    return fig


# --------------------------------------------------
# 10. Profitability distribution
# --------------------------------------------------

def profitability_chart(df):

    data = profitability_distribution(df)

    fig = px.pie(
        data,
        names="Status",
        values="Records",
        hole=0.55,
        color="Status",
        color_discrete_map=COLORS,
        title="Line Item Profitability Distribution"
    )

    fig.update_traces(
        textinfo="percent+label"
    )

    return style_chart(fig)


# --------------------------------------------------
# 11. Matplotlib statistical visualization
# --------------------------------------------------

def matplotlib_profit_chart(df):

    fig, ax = plt.subplots(figsize=(9, 5))

    ax.hist(
        df["Profit"],
        bins=80,
        color="#2563EB",
        edgecolor="white",
        alpha=0.85
    )

    ax.axvline(
        0,
        color="#DC2626",
        linestyle="--",
        label="Break-even"
    )

    ax.set_title(
        "Profit Distribution - Matplotlib",
        fontsize=14,
        fontweight="bold"
    )

    ax.set_xlabel("Profit")
    ax.set_ylabel("Frequency")
    ax.legend()

    ax.grid(axis="y", alpha=0.2)

    plt.tight_layout()
    plt.close(fig)

    return fig


# --------------------------------------------------
# 12. Generate all visualizations
# --------------------------------------------------

def generate_all_charts(df):

    return {
        "annual_trend": annual_trend_chart(df),
        "weekly_trend": weekly_trend_chart(df),
        "category_performance": category_chart(df),
        "sales_contribution": sales_contribution_chart(df),
        "sales_profit_scatter": sales_profit_scatter(df),
        "profit_histogram": profit_histogram(df),
        "profit_boxplot": profit_boxplot(df),
        "correlation_heatmap": correlation_heatmap(df),
        "regional_performance": regional_chart(df),
        "profitability": profitability_chart(df),
        "matplotlib_profit": matplotlib_profit_chart(df)
    }


# --------------------------------------------------
# 13. Test visualization engine
# --------------------------------------------------

if __name__ == "__main__":

    df = load_processed_data()

    output_dir = BASE_DIR / "reports" / "charts"

    output_dir.mkdir(
        parents=True,
        exist_ok=True
    )

    print("\n" + "=" * 65)
    print("RETAIL INTELLIGENCE - VISUALIZATION ENGINE")
    print("=" * 65)

    charts = generate_all_charts(df)

    for name, chart in charts.items():

        if isinstance(chart, go.Figure):

            output = output_dir / f"{name}.html"

            chart.write_html(
                str(output),
                include_plotlyjs=True
            )

        else:

            output = output_dir / f"{name}.png"

            chart.savefig(
                output,
                dpi=150,
                bbox_inches="tight"
            )

        print(f"[SUCCESS] {output.name}")

    print("\nTotal charts generated:", len(charts))
    print("Output directory:", output_dir)

    print("\nVISUALIZATION ENGINE COMPLETED")
    print("=" * 65)