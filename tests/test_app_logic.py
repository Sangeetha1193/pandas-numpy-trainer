from __future__ import annotations

import pandas as pd

from app_content import MODULES_BY_ID
from app_logic import compare_values, execute_lab, grade_quiz

LAB = MODULES_BY_ID["numpy-basics"].lab
QUESTION = MODULES_BY_ID["numpy-basics"].quiz[0]


def test_correct_solution_passes():
    result = execute_lab(LAB, LAB.solution_code)
    assert result.ok, result.message


def test_wrong_solution_fails():
    result = execute_lab(LAB, "result = np.array(['nobody'])")
    assert not result.ok
    assert "shape" in result.message.lower()


def test_missing_result_is_explained():
    result = execute_lab(LAB, "x = 1")
    assert not result.ok
    assert "result" in result.message


def test_syntax_error_is_friendly():
    result = execute_lab(LAB, "result = (")
    assert not result.ok
    assert "Syntax error" in result.message


def test_name_error_is_friendly():
    result = execute_lab(LAB, "result = nope")
    assert not result.ok
    assert "NameError" in result.message


def test_stdout_is_captured():
    result = execute_lab(LAB, "print('hello')\n" + LAB.solution_code)
    assert result.stdout.strip() == "hello"


def test_mutation_does_not_leak_between_runs():
    execute_lab(LAB, "df.loc[0, 'score'] = -1\nresult = df")
    second = execute_lab(LAB, LAB.solution_code)
    assert second.ok, second.message


def test_quiz_grading_marks_correct_and_explains_wrong():
    correct = grade_quiz(QUESTION, QUESTION.correct_index)
    assert correct.correct

    wrong = (QUESTION.correct_index + 1) % len(QUESTION.options)
    feedback = grade_quiz(QUESTION, wrong)
    assert not feedback.correct
    assert "correct answer" in feedback.message.lower()


def test_quiz_requires_a_choice():
    assert not grade_quiz(QUESTION, None).correct


def test_compare_ignores_index_and_column_order():
    expected = pd.DataFrame({"a": [1, 2], "b": [3, 4]})
    actual = pd.DataFrame({"b": [3, 4], "a": [1, 2]}, index=[5, 6])
    ok, message = compare_values(actual, expected)
    assert ok, message


def test_compare_reports_column_mismatch():
    expected = pd.DataFrame({"a": [1]})
    actual = pd.DataFrame({"b": [1]})
    ok, message = compare_values(actual, expected)
    assert not ok
    assert "Column mismatch" in message


def test_compare_accepts_nan_matches():
    expected = pd.Series([1.0, float("nan")])
    actual = pd.Series([1.0, float("nan")])
    ok, message = compare_values(actual, expected)
    assert ok, message
