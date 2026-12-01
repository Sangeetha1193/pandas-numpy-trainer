from __future__ import annotations

from . import data
from .models import ConceptCard, Lab, Module, QuizQuestion

MODULE = Module(
    id="merging-reshaping",
    title="Merging & Reshaping",
    subtitle="pd.merge joins, pivot_table long→wide, and melt wide→long.",
    concept=ConceptCard(
        title="Joins multiply rows; reshaping moves columns",
        explanation=(
            "`pd.merge` joins two frames on key columns. `how='inner'` keeps matches, `'left'` "
            "keeps every left row, and `'outer'` keeps everything.",
            "Duplicate keys multiply rows. Check the row count before and after a merge, and use "
            "`validate=` when you expect a one-to-one or one-to-many relationship.",
            "`pivot_table` goes long → wide and aggregates duplicates. `pivot` does it without "
            "aggregation and errors when keys are duplicated.",
            "`melt` goes wide → long: id columns stay put and value columns become "
            "`variable`/`value` pairs, renameable with `var_name`/`value_name`.",
        ),
        example="""merged = pd.merge(orders, customers, on="customer_id", how="left")
wide = df.pivot_table(index="dept", columns="month", values="sales", aggfunc="sum")
long = df.melt(id_vars="name", value_vars=["q1", "q2"], var_name="quarter", value_name="sales")
merged.groupby("customer_id")["amount"].sum()   # sanity check after the join""",
        interviewer_asks=(
            "Walk me through inner vs left vs outer joins.",
            "Why did my merge produce more rows than I started with?",
            "When would you use melt versus pivot_table?",
        ),
    ),
    quiz=(
        QuizQuestion(
            prompt=(
                "Predict the output.\n\n"
                "```python\n"
                "left = pd.DataFrame({'id': [1, 2], 'x': ['a', 'b']})\n"
                "right = pd.DataFrame({'id': [1, 1], 'y': ['p', 'q']})\n"
                "len(left.merge(right, on='id', how='left'))\n"
                "```"
            ),
            options=("`2`", "`4`", "`3`", "`1`"),
            correct_index=2,
            explanations=(
                "That ignores the duplicate id=1 in `right`.",
                "4 would need more unmatched or duplicate rows than these frames have.",
                "id=1 matches two right rows, and id=2 matches one, so the left join has 3 rows.",
                "Only one id appears in both frames, but matching rows are duplicated.",
            ),
            kind="predict",
        ),
        QuizQuestion(
            prompt=(
                "Predict the shape.\n\n"
                "```python\n"
                "df = pd.DataFrame({\n"
                "    'dept': ['A', 'A', 'B'],\n"
                "    'month': ['Jan', 'Feb', 'Jan'],\n"
                "    'sales': [10, 20, 30],\n"
                "})\n"
                "df.pivot_table(index='dept', columns='month', values='sales',\n"
                "               aggfunc='sum').shape\n"
                "```"
            ),
            options=("`(2, 2)`", "`(3, 3)`", "`(2, 3)`", "`(3, 2)`"),
            correct_index=0,
            explanations=(
                "There are 2 departments (rows) and 2 months (columns) after aggregation.",
                "The three input rows collapse into one cell per dept/month pair.",
                "There are only 2 depts and 2 months in the data.",
                "Rows are depts (2) and columns are months (2), not the reverse.",
            ),
            kind="predict",
        ),
        QuizQuestion(
            prompt="What does `pd.melt` do?",
            options=(
                "Turns long rows into wide columns.",
                "Merges two DataFrames on a shared key.",
                "Fills missing values with the column mean.",
                "Turns wide columns into long rows (`variable`/`value`).",
            ),
            correct_index=3,
            explanations=(
                "That is `pivot_table` or `pivot`.",
                "That is `pd.merge`.",
                "That is `fillna`.",
                "`melt` unpivots: id columns stay and value columns become variable/value pairs.",
            ),
        ),
    ),
    lab=Lab(
        task=(
            "Left-merge `orders` with `customers` on `customer_id`, keep only rows where "
            "`amount > 100`, and return the columns `name` and `amount` sorted by `amount` "
            "descending with a fresh 0..n-1 index."
        ),
        starter_code="""# orders and customers are already loaded.
result = ...""",
        hint="`.merge`, `.loc`, `.sort_values`",
        solution_code="""merged = orders.merge(customers, on="customer_id", how="left")
result = (
    merged.loc[merged["amount"] > 100, ["name", "amount"]]
    .sort_values("amount", ascending=False)
    .reset_index(drop=True)
)""",
        fixture=data.merge_tables_fixture,
        display=("orders", "customers"),
    ),
)
