"""Streamlit-free logic for running lab code and grading quizzes.

Keeping this module free of Streamlit imports lets the tests exercise the
important behaviour without starting a server or a browser.
"""

from __future__ import annotations

import contextlib
import io
from dataclasses import dataclass
from typing import Any

import numpy as np
import pandas as pd

from app_content.models import Lab, QuizQuestion


@dataclass
class LabResult:
    ok: bool
    message: str
    stdout: str = ""
    output: Any = None


@dataclass
class QuizFeedback:
    correct: bool
    message: str


def build_namespace(lab: Lab) -> dict[str, Any]:
    """Fresh execution namespace: pandas, NumPy, and the lab's fixture."""
    namespace: dict[str, Any] = {"np": np, "pd": pd}
    namespace.update(lab.fixture())
    return namespace


def reference_result(lab: Lab) -> Any:
    namespace = build_namespace(lab)
    exec(compile(lab.solution_code, "<reference solution>", "exec"), namespace)
    return namespace["result"]


def execute_lab(lab: Lab, code: str, expected: Any = None) -> LabResult:
    if not code.strip():
        return LabResult(False, "Write some code before running.")

    namespace = build_namespace(lab)
    stdout = io.StringIO()
    try:
        with contextlib.redirect_stdout(stdout):
            exec(compile(code, "<your code>", "exec"), namespace)
    except SyntaxError as exc:
        line = exc.lineno or "?"
        return LabResult(False, f"Syntax error on line {line}: {exc.msg}", stdout.getvalue())
    except Exception as exc:  # noqa: BLE001 - shown to the learner as friendly text
        return LabResult(False, _friendly_error(exc), stdout.getvalue())

    if "result" not in namespace:
        return LabResult(
            False,
            "No `result` variable found. Assign your answer to `result`.",
            stdout.getvalue(),
        )

    if expected is None:
        expected = reference_result(lab)
    ok, message = compare_values(namespace["result"], expected)
    return LabResult(ok, message, stdout.getvalue(), namespace["result"])


def _friendly_error(exc: Exception) -> str:
    if isinstance(exc, NameError):
        return f"NameError: {exc}. Check the spelling, or define it before using it."
    if isinstance(exc, KeyError):
        return f"KeyError: {exc}. That column or index label does not exist."
    if isinstance(exc, AttributeError):
        return f"AttributeError: {exc}. Check the method name for this object type."
    return f"{type(exc).__name__}: {exc}"


def compare_values(actual: Any, expected: Any) -> tuple[bool, str]:
    """Compare a learner answer with the reference, ignoring index and column order."""
    if isinstance(expected, pd.DataFrame):
        return _compare_frames(actual, expected)
    if isinstance(expected, pd.Series):
        return _compare_series(actual, expected)
    if isinstance(expected, np.ndarray):
        return _compare_arrays(actual, expected)
    if isinstance(actual, (pd.DataFrame, pd.Series, np.ndarray)):
        return False, f"Expected a single value, got a {type(actual).__name__}."
    if _scalar_equal(actual, expected):
        return True, "Matches the expected result."
    return False, f"Expected {expected!r}, got {actual!r}."


def _compare_frames(actual: Any, expected: pd.DataFrame) -> tuple[bool, str]:
    if not isinstance(actual, pd.DataFrame):
        return False, f"Expected a DataFrame, got {type(actual).__name__}."

    actual = actual.reset_index(drop=True)
    expected = expected.reset_index(drop=True)
    missing = [column for column in expected.columns if column not in actual.columns]
    extra = [column for column in actual.columns if column not in expected.columns]
    if missing or extra:
        parts = []
        if missing:
            parts.append("missing columns: " + ", ".join(map(str, missing)))
        if extra:
            parts.append("unexpected columns: " + ", ".join(map(str, extra)))
        return False, "Column mismatch — " + "; ".join(parts) + "."

    if actual.shape != expected.shape:
        return False, (
            f"Expected {expected.shape[0]} rows × {expected.shape[1]} columns, "
            f"got {actual.shape[0]} rows × {actual.shape[1]}."
        )

    for column in expected.columns:
        for row, (got, want) in enumerate(
            zip(actual[column].tolist(), expected[column].tolist(), strict=False)
        ):
            if not _scalar_equal(got, want):
                return False, f"Column `{column}`, row {row}: expected {want!r}, got {got!r}."
    return True, "Matches the expected result."


def _compare_series(actual: Any, expected: pd.Series) -> tuple[bool, str]:
    if not isinstance(actual, pd.Series):
        return False, f"Expected a Series, got {type(actual).__name__}."
    got_values = actual.reset_index(drop=True).tolist()
    want_values = expected.reset_index(drop=True).tolist()
    if len(got_values) != len(want_values):
        return False, f"Expected {len(want_values)} values, got {len(got_values)}."
    for index, (got, want) in enumerate(zip(got_values, want_values, strict=False)):
        if not _scalar_equal(got, want):
            return False, f"Value {index}: expected {want!r}, got {got!r}."
    return True, "Matches the expected result."


def _compare_arrays(actual: Any, expected: np.ndarray) -> tuple[bool, str]:
    if isinstance(actual, (pd.DataFrame, pd.Series)):
        return False, "Expected a NumPy array, not a pandas object."
    try:
        values = np.asarray(actual)
    except Exception:  # noqa: BLE001 - report a friendly type error
        return False, f"Expected a NumPy array, got {type(actual).__name__}."
    if values.shape != expected.shape:
        return False, f"Expected shape {expected.shape}, got {values.shape}."
    try:
        np.testing.assert_allclose(values, expected, equal_nan=True)
    except TypeError:
        if not np.array_equal(values, expected):
            return False, "Array values do not match the expected output."
    except AssertionError:
        return False, "Array values do not match the expected output."
    return True, "Matches the expected result."


def _scalar_equal(got: Any, want: Any) -> bool:
    if isinstance(got, float) and isinstance(want, float):
        return bool(np.isclose(got, want, equal_nan=True))
    try:
        if pd.isna(got) and pd.isna(want):
            return True
    except (TypeError, ValueError):
        pass
    return bool(got == want)


def grade_quiz(question: QuizQuestion, choice: int | None) -> QuizFeedback:
    if choice is None:
        return QuizFeedback(False, "Choose an answer first.")
    if not 0 <= choice < len(question.options):
        return QuizFeedback(False, "That choice is not valid.")

    if choice == question.correct_index:
        return QuizFeedback(True, question.explanations[choice])

    correct = question.correct_index
    return QuizFeedback(
        False,
        f"{question.explanations[choice]} The correct answer is {chr(65 + correct)}. "
        f"{question.options[correct]} — {question.explanations[correct]}",
    )
