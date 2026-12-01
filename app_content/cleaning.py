from __future__ import annotations

from . import data
from .models import ConceptCard, Lab, Module, QuizQuestion

MODULE = Module(
    id="cleaning-messy",
    title="Cleaning Messy Data",
    subtitle="Missing values, fill strategies, .str methods, and safe date parsing with .dt.",
    concept=ConceptCard(
        title="Find it, decide, then fix it",
        explanation=(
            "`.isna()` marks missing cells. Add `.sum()` to count them per column, or "
            "`.any(axis=1)` to flag rows that contain any missing value.",
            "`fillna` accepts a scalar, a per-column dict, or `method='ffill'`/`'bfill'`. Choose "
            "based on why the value is missing, not by habit.",
            "`.str` gives vectorized string methods (`strip`, `lower`, `title`, `replace`, "
            "`contains`). `.dt` gives date parts (`year`, `month`, `dayofweek`).",
            "`pd.to_datetime(..., errors='coerce')` turns unparseable values into `NaT` instead of "
            "crashing, so you can inspect them afterwards.",
        ),
        example="""df["city"] = df["city"].str.strip().str.title()
df["age"] = df["age"].fillna(df["age"].median())
df["joined"] = pd.to_datetime(df["joined"], errors="coerce")
df["year"] = df["joined"].dt.year""",
        interviewer_asks=(
            "How do you detect and quantify missing data?",
            "Mean, median, or forward-fill — how do you choose?",
            "How do you parse messy date strings without losing rows?",
        ),
    ),
    quiz=(
        QuizQuestion(
            prompt="Which expression returns the number of missing values per column?",
            options=(
                "`df.isna()`",
                "`df.isna().sum()`",
                "`df.dropna().shape`",
                "`df.fillna(0).sum()`",
            ),
            correct_index=1,
            explanations=(
                "`.isna()` returns a boolean frame; it marks missing cells but does not "
                "count them.",
                "`.isna()` makes True for missing values, and `.sum()` counts those True "
                "values per column.",
                "That counts the rows left after dropping, not the missing values per column.",
                "That replaces missing values with 0 and then sums the numbers.",
            ),
        ),
        QuizQuestion(
            prompt=(
                "Predict the output.\n\n"
                "```python\n"
                "s = pd.Series(['  Pune ', 'MUMBAI'])\n"
                "s.str.strip().str.title().tolist()\n"
                "```"
            ),
            options=(
                "`['pune', 'mumbai']`",
                "`['  Pune ', 'MUMBAI']`",
                "`['Pune', 'Mumbai']`",
                "`['PUNE', 'MUMBAI']`",
            ),
            correct_index=2,
            explanations=(
                "`.title()` capitalizes each word; it does not lowercase the first letter only.",
                "That is the value before `.strip()` and `.title()` run.",
                "`.strip()` removes the surrounding spaces and `.title()` capitalizes the rest.",
                "`.title()` lowercases the remaining letters, giving Mumbai, not MUMBAI.",
            ),
            kind="predict",
        ),
        QuizQuestion(
            prompt=(
                "Predict the output.\n\n"
                "```python\n"
                "pd.to_datetime(['2021-01-01', 'oops'], errors='coerce')\n"
                "```"
            ),
            options=(
                "`DatetimeIndex(['2021-01-01', 'oops'])`",
                "`DatetimeIndex(['2021-01-01', 'NaT'])`",
                "Raises `ValueError` because one value is invalid.",
                "`NaT` for both values.",
            ),
            correct_index=1,
            explanations=(
                "Without `errors='coerce'`, the invalid string stays in an object column.",
                "`errors='coerce'` converts only the bad value to `NaT`; the valid date parses.",
                "`errors='coerce'` prevents the error by replacing bad values with `NaT`.",
                "The first value is valid, so it parses normally.",
            ),
            kind="predict",
        ),
    ),
    lab=Lab(
        task=(
            "Return a cleaned copy of the frame: `city` stripped and title-cased, missing `age` "
            "filled with the column median, and `joined` parsed to datetime with "
            "`errors='coerce'`."
        ),
        starter_code="""# Clean city, age, and joined. Return the whole frame.
result = ...""",
        hint="`.str.strip`, `.str.title`, `.fillna`, `pd.to_datetime`",
        solution_code="""result = df.copy()
result["city"] = result["city"].str.strip().str.title()
result["age"] = result["age"].fillna(result["age"].median())
result["joined"] = pd.to_datetime(result["joined"], errors="coerce")""",
        fixture=data.messy_employees_fixture,
    ),
)
