import gradio as gr

from html import escape

from src.core.analytics import (
    load_processed_data,
    calculate_kpis,
    annual_performance,
    category_performance,
    regional_performance,
    segment_performance,
    top_products,
    loss_making_products,
    statistical_summary
)

from src.core.visualizations import (
    annual_trend_chart,
    weekly_trend_chart,
    category_chart,
    sales_contribution_chart,
    sales_profit_scatter,
    profit_histogram,
    profit_boxplot,
    correlation_heatmap,
    regional_chart,
    profitability_chart,
    matplotlib_profit_chart
)

from src.core.filters import (
    get_filter_options,
    apply_filters
)

from src.core.insights import generate_insights

from src.core.reporting import (
    export_filtered_data,
    export_annual_report
)


# --------------------------------------------------
# 1. Load analytical dataset
# --------------------------------------------------

DATA = load_processed_data()

OPTIONS = get_filter_options(DATA)


# --------------------------------------------------
# 2. Dashboard styling
# --------------------------------------------------

CSS = """
.gradio-container {
    max-width: 1600px !important;
    width: 96% !important;
    margin: auto !important;
}

.dashboard-header {
    background: #14243e;
    padding: 16px 22px;
    border-radius: 12px;
    color: white;
    margin-bottom: 15px;
}

.dashboard-header h1 {
    color: white;
    margin: 0;
    font-size: 30px;
}

.dashboard-header p {
    color: #cbd5e1;
    margin-top: 8px;
}

.kpi-card {
    background: white;
    border: 1px solid #e2e8f0;
    border-left: 5px solid #2563eb;
    border-radius: 10px;
    padding: 12px;
    min-height: 76px;
    box-shadow: 0 3px 8px rgba(0,0,0,0.04);
}

.kpi-label {
    color: #64748b;
    font-size: 13px;
}

.kpi-value {
    color: #14243e;
    font-size: clamp(17px, 1.6vw, 25px);
    font-weight: 700;
    margin-top: 8px;
}

.filter-panel {
    border-radius: 12px;
    padding: 12px;
}

.footer-text {
    text-align: center;
    color: #64748b;
    font-size: 12px;
    line-height: 1.8;
    padding: 20px 15px;
    margin-top: 24px;
    border-top: 1px solid #e2e8f0;
}
.footer-text strong {
    color: #14243e;
    font-size: 14px;
    font-weight: 600;
}
"""


# --------------------------------------------------
# 3. KPI card generator
# --------------------------------------------------

def kpi_card(label, value):

    return f"""
    <div class="kpi-card">
        <div class="kpi-label">
            {escape(str(label))}
        </div>
        <div class="kpi-value">
            {escape(str(value))}
        </div>
    </div>
    """


def format_value(value, decimals=2):

    if value is None:
        return "N/A"

    return f"{value:,.{decimals}f}"


# --------------------------------------------------
# 4. Dashboard refresh function
# --------------------------------------------------

def refresh_dashboard(
    years,
    categories,
    regions,
    segments
):

    df = apply_filters(
        DATA,
        years,
        categories,
        regions,
        segments
    )

    kpis = calculate_kpis(df)

    margin = kpis["Profit Margin (%)"]

    margin_text = (
        f"{margin:.2f}%"
        if margin is not None
        else "N/A"
    )

    cards = [
        kpi_card(
            "Total Sales",
            format_value(kpis["Total Sales"])
        ),
        kpi_card(
            "Net Profit",
            format_value(kpis["Total Profit"])
        ),
        kpi_card(
            "Profit Margin",
            margin_text
        ),
        kpi_card(
            "Unique Order IDs",
            format_value(
                kpis["Unique Order IDs"], 0
            )
        ),
        kpi_card(
            "Unique Customer IDs",
            format_value(
                kpis["Unique Customer IDs"], 0
            )
        ),
        kpi_card(
            "Loss-making Line Items",
            format_value(
                kpis["Loss Records"], 0
            )
        )
    ]

    status = (
        f"**Showing {len(df):,} "
        f"of {len(DATA):,} line items**"
    )

    if df.empty:

        return (
            *cards,
            status,
            "No records match the selected filters.",
            *([None] * 11),
            *([None] * 7),
            df,
            None,
            None,
            (years, categories, regions, segments)
        )

    return (
        *cards,

        status,

        generate_insights(df),

        annual_trend_chart(df),
        sales_contribution_chart(df),
        category_chart(df),
        regional_chart(df),
        weekly_trend_chart(df),
        profitability_chart(df),
        sales_profit_scatter(df),
        profit_histogram(df),
        profit_boxplot(df),
        correlation_heatmap(df),
        matplotlib_profit_chart(df),

        annual_performance(df),
        category_performance(df),
        regional_performance(df),
        segment_performance(df),
        top_products(df),
        loss_making_products(df),

        statistical_summary(df)
        .reset_index()
        .rename(columns={"index": "Statistic"}),

        df.head(100),

        None,
        None,
        (years, categories, regions, segments)
    )


# --------------------------------------------------
# 5. Report download functions
# --------------------------------------------------

def download_filtered(selection):

    df = apply_filters(
        DATA, *selection
    )

    if df.empty:
        raise gr.Error("No records to export.")

    return export_filtered_data(df)


def download_annual(selection):

    df = apply_filters(
        DATA, *selection
    )

    if df.empty:
        raise gr.Error("No records to export.")

    return export_annual_report(df)


# --------------------------------------------------
# 6. Build Gradio interface
# --------------------------------------------------

def build_app():

    with gr.Blocks(
        title="Retail intelligence (Using Gradio) | V1.0"
    ) as demo:

        gr.HTML("""
        <div class="dashboard-header">
            <h1>Retail intelligence (Using Gradio) | V1.0</h1>
            <p>
                Global Retail Performance Analytics
                & Business Intelligence Dashboard
            </p>
        </div>
        """)

        with gr.Group(
            elem_classes=["filter-panel"]
        ):

            gr.Markdown("### Global Filters")

            with gr.Row():

                year_filter = gr.Dropdown(
                    choices=[
                        str(y)
                        for y in OPTIONS["Year"]
                    ],
                    label="Year",
                    value=[],
                    info="Empty means all years",
                    multiselect=True
                )

                category_filter = gr.Dropdown(
                    choices=OPTIONS["Category"],
                    label="Category",
                    value=[],
                    info="Empty means all categories",
                    multiselect=True
                )

                region_filter = gr.Dropdown(
                    choices=OPTIONS["Region"],
                    label="Region",
                    value=[],
                    info="Empty means all regions",
                    multiselect=True
                )

                segment_filter = gr.Dropdown(
                    choices=OPTIONS["Segment"],
                    label="Customer Segment",
                    value=[],
                    info="Empty means all segments",
                    multiselect=True
                )

            with gr.Row():

                apply_button = gr.Button(
                    "Apply Filters",
                    variant="primary"
                )

                reset_button = gr.Button(
                    "Reset Filters"
                )

        applied_selection = gr.State(([], [], [], []))
        status = gr.Markdown()

        with gr.Row():

            sales_kpi = gr.HTML(min_width=150)
            profit_kpi = gr.HTML(min_width=150)
            margin_kpi = gr.HTML(min_width=150)

            orders_kpi = gr.HTML(min_width=150)
            customers_kpi = gr.HTML(min_width=150)
            losses_kpi = gr.HTML(min_width=150)

        with gr.Tabs():

            with gr.Tab("Overview"):

                with gr.Row():

                    annual_plot = gr.Plot()
                    contribution_plot = gr.Plot()

                with gr.Row():

                    category_plot = gr.Plot()
                    region_plot = gr.Plot()

                insights = gr.Markdown()

            with gr.Tab("Sales"):

                weekly_plot = gr.Plot()

                gr.Markdown("### Annual Performance")
                annual_table = gr.Dataframe(
                    interactive=False
                )

                gr.Markdown("### Category Performance")
                category_table = gr.Dataframe(
                    interactive=False
                )

                gr.Markdown("### Regional Performance")
                region_table = gr.Dataframe(
                    interactive=False
                )

                gr.Markdown("### Customer Segments")
                segment_table = gr.Dataframe(
                    interactive=False
                )

            with gr.Tab("Profitability"):

                with gr.Row():

                    profitability_plot = gr.Plot()
                    scatter_plot = gr.Plot()

                gr.Markdown(
                    "### Top Profitable Products"
                )

                top_table = gr.Dataframe(
                    interactive=False
                )

                gr.Markdown(
                    "### Loss-making Products"
                )

                loss_table = gr.Dataframe(
                    interactive=False
                )

            with gr.Tab("Statistical Analysis"):

                with gr.Row():

                    histogram_plot = gr.Plot()
                    box_plot = gr.Plot()

                with gr.Row():

                    heatmap_plot = gr.Plot()
                    matplotlib_plot = gr.Plot()

                statistics_table = gr.Dataframe(
                    interactive=False
                )

            with gr.Tab("Data & Reports"):

                gr.Markdown(
                    "### Filtered Dataset Preview "
                    "(First 100 Records)"
                )

                preview_table = gr.Dataframe(
                    interactive=False
                )

                with gr.Row():

                    export_button = gr.Button(
                        "Generate Filtered CSV"
                    )

                    annual_export_button = gr.Button(
                        "Generate Annual Report"
                    )

                with gr.Row():

                    export_file = gr.File(
                        label="Filtered Data"
                    )

                    annual_file = gr.File(
                        label="Annual Report"
                    )

        gr.HTML("""
        <div class="footer-text">
            <strong>Retail intelligence (Using Gradio) | V1.0</strong>
            <br>
            Designed &amp; Developed by Raj Kumar Master Meitei
            <br>
            Python &middot; Gradio &middot; Retail Analytics
            <br>
            &copy; 2026 Raj Kumar Master Meitei | Independent Portfolio Project
        </div>
        """)

        filters = [
            year_filter,
            category_filter,
            region_filter,
            segment_filter
        ]

        outputs = [
            sales_kpi,
            profit_kpi,
            margin_kpi,
            orders_kpi,
            customers_kpi,
            losses_kpi,

            status,
            insights,

            annual_plot,
            contribution_plot,
            category_plot,
            region_plot,
            weekly_plot,
            profitability_plot,
            scatter_plot,
            histogram_plot,
            box_plot,
            heatmap_plot,
            matplotlib_plot,

            annual_table,
            category_table,
            region_table,
            segment_table,
            top_table,
            loss_table,
            statistics_table,

            preview_table,
            export_file,
            annual_file,
            applied_selection
        ]

        apply_button.click(
            fn=refresh_dashboard,
            inputs=filters,
            outputs=outputs
        )

        reset_button.click(
            fn=lambda: ([], [], [], []),
            outputs=filters
        ).then(
            fn=refresh_dashboard,
            inputs=filters,
            outputs=outputs
        )

        export_button.click(
            fn=download_filtered,
            inputs=applied_selection,
            outputs=export_file
        )

        annual_export_button.click(
            fn=download_annual,
            inputs=applied_selection,
            outputs=annual_file
        )

        demo.load(
            fn=refresh_dashboard,
            inputs=filters,
            outputs=outputs
        )

    return demo