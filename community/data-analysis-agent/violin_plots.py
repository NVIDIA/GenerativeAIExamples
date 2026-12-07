# SPDX-FileCopyrightText: Copyright (c) 2026 Joshua Raja
# SPDX-License-Identifier: Apache-2.0

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


def plot_violin(df: pd.DataFrame, value_column: str, category_column: str | None = None) -> plt.Figure:
    """Plot a numeric distribution, optionally split by a categorical column."""
    if value_column not in df:
        raise ValueError(f"Unknown value column: {value_column}")
    if not pd.api.types.is_numeric_dtype(df[value_column]):
        raise ValueError(f"Value column must be numeric: {value_column}")
    if category_column is not None and category_column not in df:
        raise ValueError(f"Unknown category column: {category_column}")

    columns = [value_column] if category_column is None else [category_column, value_column]
    data = df[columns].dropna()
    if data.empty:
        raise ValueError("No non-missing values available to plot")

    fig, ax = plt.subplots(figsize=(6, 4))
    try:
        sns.violinplot(data=data, x=category_column, y=value_column, ax=ax, cut=0)
        ax.set_title(f"Distribution of {value_column}")
        if category_column is not None:
            ax.tick_params(axis="x", labelrotation=30)
        fig.tight_layout()
    except Exception:
        plt.close(fig)
        raise
    return fig
