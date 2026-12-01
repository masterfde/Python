def get_filter_options(df):
    """Generate dynamic filter options."""

    return {
        "Year": sorted(
            df["Year"].dropna().unique().tolist()
        ),
        "Category": sorted(
            df["Category"].dropna().unique().tolist()
        ),
        "Region": sorted(
            df["Region"].dropna().unique().tolist()
        ),
        "Segment": sorted(
            df["Segment"].dropna().unique().tolist()
        )
    }


def apply_filters(
    df,
    years=None,
    categories=None,
    regions=None,
    segments=None
):
    """Apply selected filters to the dataset."""

    filtered = df.copy()

    if years:
        filtered = filtered[
            filtered["Year"].isin(
                [int(year) for year in years]
            )
        ]

    if categories:
        filtered = filtered[
            filtered["Category"].isin(categories)
        ]

    if regions:
        filtered = filtered[
            filtered["Region"].isin(regions)
        ]

    if segments:
        filtered = filtered[
            filtered["Segment"].isin(segments)
        ]

    return filtered.reset_index(drop=True)