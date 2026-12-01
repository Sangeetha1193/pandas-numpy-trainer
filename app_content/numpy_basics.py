from __future__ import annotations

from . import data
from .models import ConceptCard, Lab, Module, QuizQuestion

MODULE = Module(
    id="numpy-basics",
    title="NumPy Basics & Vectorization",
    subtitle="Arrays, boolean masks, np.where, and what axis=0 vs axis=1 really means.",
    concept=ConceptCard(
        title="Think in whole arrays, not loops",
        explanation=(
            "A NumPy array is a grid of values of one type. Arithmetic applies to every element at "
            "once. That is vectorization, and it is why NumPy beats a Python `for` loop.",
            "A boolean mask is an array of True/False values. Index with it to keep only the "
            "matching elements: `x[x > 0]`.",
            "`np.where(condition, a, b)` picks from `a` where the condition is True and from `b` "
            "everywhere else. It is a vectorized if/else.",
            "`axis` is the direction you move *along*. `axis=0` walks down the rows, so it "
            "collapses each column. `axis=1` walks across the columns, so it collapses each row.",
        ),
        example="""scores = np.array([[80, 92], [65, 78], [90, 88]])
scores.mean(axis=0)                 # per column: [78.33, 86.0]
scores.mean(axis=1)                 # per row: [86.0, 71.5, 89.0]
np.where(scores >= 90, "A", "B")    # element-wise labels""",
        interviewer_asks=(
            "What is the difference between axis=0 and axis=1 in this call?",
            "Vectorize this loop with NumPy instead of iterating in Python.",
            "Why is `x[x > 5]` faster and cleaner than a Python for-loop?",
        ),
    ),
    quiz=(
        QuizQuestion(
            prompt=(
                "Predict the output.\n\n"
                "```python\n"
                "a = np.array([[1, 2, 3], [4, 5, 6]])\n"
                "a.sum(axis=0)\n"
                "```"
            ),
            options=(
                "`array([6, 15])`",
                "`array([5, 7, 9])`",
                "`array([1, 2, 3, 4, 5, 6])`",
                "`21`",
            ),
            correct_index=1,
            explanations=(
                "That is `axis=1`: each row is summed across its columns.",
                "`axis=0` moves down the rows, so it adds 1+4, 2+5, and 3+6.",
                "Summing with an axis removes that dimension; it does not flatten the array.",
                "That is `a.sum()` with no axis, which adds every element.",
            ),
            kind="predict",
        ),
        QuizQuestion(
            prompt="In `df.mean(axis=1)`, what does `axis=1` mean?",
            options=(
                "One mean per column, moving down the rows.",
                "The mean of the whole DataFrame.",
                "One mean per row, moving across the columns.",
                "Only the first row's mean.",
            ),
            correct_index=2,
            explanations=(
                "That would be `axis=0`.",
                "No axis means the function reduces the whole object.",
                "`axis=1` walks across each row, so you get one result per row.",
                "Every row is included, not just the first.",
            ),
        ),
        QuizQuestion(
            prompt=(
                "Predict the output.\n\n"
                "```python\n"
                "x = np.array([5, 12, 8, 20])\n"
                "np.where(x > 10, 'high', 'low')\n"
                "```"
            ),
            options=(
                "`array(['high', 'low', 'high', 'low'])`",
                "`array([False, True, False, True])`",
                "`array(['low', 'high', 'low', 'high'])`",
                "Raises ValueError because `x` has mixed values.",
            ),
            correct_index=2,
            explanations=(
                "The labels are reversed: the condition is False for 5 and 8.",
                "`np.where` returns the chosen values, not the boolean condition.",
                "`np.where` keeps 'low' where the condition is False (5 and 8) and 'high' where it "
                "is True (12 and 20).",
                "There is no error; `np.where` works element-wise.",
            ),
            kind="predict",
        ),
    ),
    lab=Lab(
        task=(
            "Using NumPy boolean masks, build `result`: a NumPy array of the `name` values where "
            "`score >= 80` **and** `hours >= 20`. `arr` holds `score` and `hours` in that order."
        ),
        starter_code="""# arr columns: 0 = score, 1 = hours. Names live in df["name"].
result = ...""",
        hint="`&`, boolean indexing, `.to_numpy()`",
        solution_code="""mask = (arr[:, 0] >= 80) & (arr[:, 1] >= 20)
result = df["name"].to_numpy()[mask]""",
        fixture=data.scores_fixture,
    ),
)
