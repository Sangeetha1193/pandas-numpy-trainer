from __future__ import annotations

from . import data
from .models import ConceptCard, Lab, Module, QuizQuestion

MODULE = Module(
    id="pandas-selecting",
    title="Pandas Selecting & Filtering",
    subtitle=".loc vs .iloc, boolean conditions, .isin(), and avoiding chained assignment.",
    concept=ConceptCard(
        title="Labels or positions — pick deliberately",
        explanation=(
            "`.loc` selects by label: row labels and column names. `.iloc` selects by integer "
            "position, like slicing a Python list.",
            "Boolean conditions go inside `.loc`: "
            "`df.loc[df['salary'] > 50000, ['name', 'salary']]`.",
            "`.isin([...])` keeps rows whose value is in a list. It is cleaner than chaining "
            "several `==` comparisons with `|`.",
            "Assign through one `.loc[...] = value` call. Chained indexing such as "
            "`df[df['a'] > 1]['b'] = 0` can write to a temporary copy and leave the original "
            "unchanged.",
        ),
        example='''df.loc[df["dept"] == "Eng", ["name", "salary"]]
df.iloc[0:3, 0:2]                    # first 3 rows, first 2 columns
df[df["dept"].isin(["Eng", "Data"])]
df.loc[df["salary"] > 60_000, "level"] = "senior"''',
        interviewer_asks=(
            ".loc vs .iloc — when do you use each one?",
            "Why did my chained assignment not update the DataFrame?",
            "How would you filter on several allowed values without a long OR chain?",
        ),
    ),
    quiz=(
        QuizQuestion(
            prompt=(
                "Predict the output.\n\n"
                "```python\n"
                "df = pd.DataFrame({'a': [10, 20, 30], 'b': [1, 2, 3]},\n"
                "                  index=['x', 'y', 'z'])\n"
                "df.loc['y', 'b']\n"
                "```"
            ),
            options=("`20`", "`2`", "`3`", "`KeyError`"),
            correct_index=1,
            explanations=(
                "20 is `df.loc['y', 'a']`.",
                "Row label y, column label b gives 2.",
                "3 is row z, not row y.",
                "Both labels exist, so there is no error.",
            ),
            kind="predict",
        ),
        QuizQuestion(
            prompt=(
                "Using the same DataFrame, predict the output.\n\n"
                "```python\n"
                "df.iloc[1:, 0]\n"
                "```"
            ),
            options=(
                "A Series `[20, 30]` with index `['y', 'z']`.",
                "A Series `[10, 20]` with index `['x', 'y']`.",
                "A Series `[20, 30]` with index `[1, 2]`.",
                "A DataFrame with two columns.",
            ),
            correct_index=0,
            explanations=(
                "`.iloc[1:, 0]` takes rows from position 1 onward and the first column, "
                "keeping the original row labels.",
                "That starts at position 0, so it includes row x.",
                "`.iloc` selects by position but does not renumber the index; the labels stay "
                "y and z.",
                "Selecting a single column with `.iloc` returns a Series.",
            ),
            kind="predict",
        ),
        QuizQuestion(
            prompt=(
                "Which line safely sets `b` to 0 for rows where `a > 10`?\n\n"
                "```python\n"
                "df = pd.DataFrame({'a': [5, 15, 25], 'b': [1, 2, 3]})\n"
                "```"
            ),
            options=(
                "`df[df['a'] > 10]['b'] = 0`",
                "`df['b'][df['a'] > 10] = 0`",
                "`df.loc[df['a'] > 10, 'b'] = 0`",
                "`df.iloc[df['a'] > 10]['b'] = 0`",
            ),
            correct_index=2,
            explanations=(
                "`df[...]` returns a slice; assigning into it can update a copy and leave `df` "
                "unchanged (SettingWithCopyWarning).",
                "The second `[...]` is applied to a temporary object, so the original may not "
                "change.",
                "One `.loc` call with the row mask and column name writes back to `df` safely.",
                "`.iloc` expects integer positions, not a boolean Series, so this raises.",
            ),
        ),
    ),
    lab=Lab(
        task=(
            "Using `.loc`, return a DataFrame with the columns `name` and `salary` for employees "
            "whose `dept` is in `['Eng', 'Data']` **and** whose `salary > 60_000`."
        ),
        starter_code="""# Columns: name, dept, city, salary, years
result = ...""",
        hint="`.loc`, boolean mask, `.isin()`",
        solution_code="""mask = df["dept"].isin(["Eng", "Data"]) & (df["salary"] > 60_000)
result = df.loc[mask, ["name", "salary"]]""",
        fixture=data.employees_fixture,
    ),
)
