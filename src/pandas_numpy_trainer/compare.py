from __future__ import annotations

from typing import Any

import numpy as np
import pandas as pd


def compare(actual: Any, expected: Any) -> tuple[bool, str]:
    """Compare a learner result with the reference, using pandas/numpy-aware equality."""
    try:
        if isinstance(expected, pd.DataFrame):
            pd.testing.assert_frame_equal(actual, expected, check_like=True)
        elif isinstance(expected, pd.Series):
            pd.testing.assert_series_equal(actual, expected, check_like=True)
        elif isinstance(expected, np.ndarray):
            np.testing.assert_allclose(actual, expected)
        elif actual != expected:
            return False, f"expected {expected!r}, got {actual!r}"
    except AssertionError as exc:
        message = str(exc).strip().splitlines()
        return False, message[0] if message else "values differ"
    except Exception as exc:  # wrong type, shape mismatch, etc.
        return False, f"comparison failed: {exc}"
    return True, "ok"
