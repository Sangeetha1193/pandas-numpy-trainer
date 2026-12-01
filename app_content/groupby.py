from __future__ import annotations

from . import data
from .models import ConceptCard, Lab, Module, QuizQuestion

MODULE = Module(
    id="groupby-transform",
    title="GroupBy & Transform",
    subtitle="Split-apply-combine, agg vs transform, and putting group stats back on every row.",
    concept=ConceptCard(
        title="One row per group, or one value per row?",
        explanation=(
            "`groupby` splits rows into groups, applies a function, and combines the results: "
            "split-apply-combine.",
            "`.agg` returns one row per group. `.transform` returns one value per original row, "
            "aligned to the original index.",
            "Named aggregation reads clearly: "
            "`df.groupby('dept').agg(total=('salary', 'sum'), avg=('salary', 'mean'))`.",
            "Use `transform` when you need a group statistic on every row, such as each row's "
            "share of its department total.",
        ),
        example="""df.groupby("dept")["salary"].agg(["mean", "max"])
df.groupby("dept").agg(total=("salary", "sum"))
df["dept_mean"] = df.groupby("dept")["salary"].transform("mean")
df.groupby("dept")["salary"].transform("sum")   # same length as df""",
        interviewer_asks=(
            "What is the difference between agg and transform?",
            "How do you add a group-level statistic back to each row?",
            "How do you name the output columns of an aggregation?",
        ),
    ),
    quiz=(
        QuizQuestion(
            prompt=(
                "Predict the output.\n\n"
                "```python\n"
                "df = pd.DataFrame({'dept': ['A', 'A', 'B'], 'pay': [10, 20, 30]})\n"
                "df.groupby('dept')['pay'].sum()\n"
                "```"
            ),
            options=(
                "A Series with `A → 20`, `B → 30`.",
                "A DataFrame with one column per dept.",
                "A Series of length 3: `[30, 30, 30]`.",
                "A Series with `A → 30`, `B → 30`, indexed by dept.",
            ),
            correct_index=3,
            explanations=(
                "20 is the first value in group A, not its total.",
                "Aggregating one Series returns a Series, not a DataFrame.",
                "That is `transform('sum')`, which keeps one value per row.",
                "Group A totals 10+20=30 and group B is 30, with dept labels as the index.",
            ),
            kind="predict",
        ),
        QuizQuestion(
            prompt=(
                "Using the same DataFrame, predict the output.\n\n"
                "```python\n"
                "df.groupby('dept')['pay'].transform('sum')\n"
                "```"
            ),
            options=(
                "A Series of length 3: `[30, 30, 30]`, aligned to the original index.",
                "A Series of length 2, one value per dept.",
                "A DataFrame with columns `dept` and `pay`.",
                "`[10, 20, 30]` — the original values unchanged.",
            ),
            correct_index=0,
            explanations=(
                "`transform` broadcasts each group total back to every row in that group.",
                "One value per group is what `agg('sum')` returns.",
                "`transform` returns a Series aligned to the original index.",
                "Transform replaces the values with the group total, 30 for all three rows.",
            ),
            kind="predict",
        ),
        QuizQuestion(
            prompt=(
                "You need each row to keep its own value plus its department's average salary. "
                "Which do you use?"
            ),
            options=(
                "`agg('mean')`, because it summarizes each group.",
                "`transform('mean')`, because it returns one value per original row.",
                "`pivot_table`, because it reshapes the data.",
                "`drop_duplicates`, because it removes repeated group values.",
            ),
            correct_index=1,
            explanations=(
                "`agg` collapses each group to one row, so the original rows are lost.",
                "`transform` keeps the original shape and aligns the group mean to every row.",
                "Pivot reshapes; it does not attach a statistic to every original row.",
                "Dropping duplicates loses rows and computes nothing.",
            ),
        ),
    ),
    lab=Lab(
        task=(
            "Add a column `share_of_dept` equal to each employee's `salary` divided by their "
            "department's total salary. Then return the frame sorted by `salary` descending with a "
            "fresh 0..n-1 index."
        ),
        starter_code="""# Add share_of_dept, then sort by salary (highest first).
result = ...""",
        hint="`.groupby`, `.transform`, `.sort_values`",
        solution_code="""result = df.copy()
result["share_of_dept"] = result["salary"] / result.groupby("dept")["salary"].transform("sum")
result = result.sort_values("salary", ascending=False).reset_index(drop=True)""",
        fixture=data.dept_salaries_fixture,
    ),
)
