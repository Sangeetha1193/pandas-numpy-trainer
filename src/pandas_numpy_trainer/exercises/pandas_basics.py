from __future__ import annotations

import pandas as pd

from .. import data
from ._types import Exercise


def _add_revenue(df: pd.DataFrame) -> pd.DataFrame:
    return df.assign(revenue=df["units"] * df["unit_price"])


def _region_totals(df: pd.DataFrame) -> pd.DataFrame:
    totals = df.groupby("region", as_index=False)["revenue"].sum()
    return totals.sort_values("region").reset_index(drop=True)


def _top_two(df: pd.DataFrame) -> pd.DataFrame:
    return df.nlargest(2, "revenue").reset_index(drop=True)


EXERCISES: tuple[Exercise, ...] = (
    Exercise(
        id="pandas-add-revenue",
        topic="pandas",
        title="Add a revenue column",
        prompt=(
            "Return a copy of the frame with a new `revenue` column equal to "
            "`units * unit_price`."
        ),
        make_input=data.sales_frame,
        reference=_add_revenue,
    ),
    Exercise(
        id="pandas-region-totals",
        topic="pandas",
        title="Revenue by region",
        prompt=(
            "Return one row per region with its total `revenue`, sorted by region, "
            "with a fresh 0..n-1 index."
        ),
        make_input=data.sales_with_revenue,
        reference=_region_totals,
    ),
    Exercise(
        id="pandas-top-two",
        topic="pandas",
        title="Top two rows by revenue",
        prompt="Return the two rows with the largest `revenue`, highest first, with a fresh index.",
        make_input=data.sales_with_revenue,
        reference=_top_two,
    ),
)
