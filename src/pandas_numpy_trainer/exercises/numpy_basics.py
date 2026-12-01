from __future__ import annotations

from typing import Any

import numpy as np

from .. import data
from ._types import Exercise


def _row_sums(m: np.ndarray) -> np.ndarray:
    return m.sum(axis=1)


def _zscore(a: np.ndarray) -> np.ndarray:
    return (a - a.mean()) / a.std()


def _clip_negatives(a: np.ndarray) -> np.ndarray:
    return np.where(a < 0, 0.0, a)


EXERCISES: tuple[Exercise, ...] = (
    Exercise(
        id="numpy-row-sums",
        topic="numpy",
        title="Row sums",
        prompt="Return the sum of each row of the 2-D array, as a 1-D array.",
        make_input=data.matrix,
        reference=_row_sums,
    ),
    Exercise(
        id="numpy-zscore",
        topic="numpy",
        title="Z-score a vector",
        prompt="Standardize the 1-D array: subtract the mean and divide by the standard deviation.",
        make_input=data.numbers,
        reference=_zscore,
    ),
    Exercise(
        id="numpy-clip-negatives",
        topic="numpy",
        title="Clip negatives",
        prompt="Return the array with every negative value replaced by 0.0.",
        make_input=data.numbers,
        reference=_clip_negatives,
    ),
)


def reference_answers() -> dict[str, Any]:
    """Used by tests to assert the prompts and references stay in sync."""
    return {ex.id: ex.reference(ex.make_input()) for ex in EXERCISES}
