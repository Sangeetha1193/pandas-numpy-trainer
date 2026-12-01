"""Deterministic fixtures. Every call returns a fresh object so solutions may mutate."""

from __future__ import annotations

import numpy as np
import pandas as pd


def sales_frame() -> pd.DataFrame:
    return pd.DataFrame(
        {
            "region": ["north", "south", "north", "east", "south", "east", "north", "west"],
            "product": [
                "widget",
                "gadget",
                "widget",
                "gadget",
                "widget",
                "widget",
                "gadget",
                "widget",
            ],
            "units": [3, 5, 2, 7, 4, 6, 1, 8],
            "unit_price": [10.0, 25.0, 10.0, 25.0, 10.0, 10.0, 25.0, 10.0],
        }
    )


def sales_with_revenue() -> pd.DataFrame:
    df = sales_frame()
    df["revenue"] = df["units"] * df["unit_price"]
    return df


def numbers() -> np.ndarray:
    return np.array([-2.0, -0.5, 0.0, 1.5, 4.0, 3.0])


def matrix() -> np.ndarray:
    return np.array([[1.0, 2.0, 3.0], [4.0, 5.0, 6.0]])
