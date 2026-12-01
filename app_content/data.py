"""Fixtures for the Streamlit app.

Every call builds new objects so learner code may mutate its input without
affecting the next run or another module.
"""

from __future__ import annotations

from typing import Any

import pandas as pd

NAMES = ["Aarav", "Bela", "Chen", "Divya", "Eli", "Farah", "Gus", "Hana", "Ivan", "Jia"]


def scores_fixture() -> dict[str, Any]:
    df = pd.DataFrame(
        {
            "name": NAMES,
            "team": ["red", "blue", "red", "blue", "red", "blue", "red", "blue", "red", "blue"],
            "score": [78, 92, 65, 88, 54, 95, 81, 70, 90, 60],
            "hours": [12, 25, 30, 18, 22, 28, 15, 20, 26, 10],
        }
    )
    return {"df": df, "arr": df[["score", "hours"]].to_numpy()}


def employees_fixture() -> dict[str, Any]:
    df = pd.DataFrame(
        {
            "name": NAMES,
            "dept": [
                "Eng",
                "Data",
                "Sales",
                "Eng",
                "Design",
                "Data",
                "Sales",
                "Eng",
                "Design",
                "Data",
            ],
            "city": [
                "Pune",
                "Mumbai",
                "Pune",
                "Delhi",
                "Mumbai",
                "Pune",
                "Delhi",
                "Mumbai",
                "Pune",
                "Delhi",
            ],
            "salary": [72000, 65000, 58000, 81000, 60000, 59000, 64000, 55000, 70000, 88000],
            "years": [3, 5, 2, 7, 4, 6, 1, 8, 5, 4],
        }
    )
    return {"df": df}


def messy_employees_fixture() -> dict[str, Any]:
    df = pd.DataFrame(
        {
            "name": NAMES,
            "city": [
                " pune ",
                "PUNE",
                "mumbai ",
                " Delhi",
                "pune",
                None,
                "MUMBAI",
                "delhi ",
                "Pune",
                "mumbai",
            ],
            "age": [28, None, 35, 41, 29, 33, 26, None, 38, 31],
            "joined": [
                "2021-03-01",
                "2019-07-15",
                "not a date",
                None,
                "2020-01-20",
                "2018-11-05",
                "2022-06-30",
                "2017-02-14",
                "2023-09-01",
                "2016-04-22",
            ],
            "salary": [50000, 62000, 58000, 71000, 45000, 66000, 39000, 82000, 74000, 60000],
        }
    )
    return {"df": df}


def dept_salaries_fixture() -> dict[str, Any]:
    df = employees_fixture()["df"][["name", "dept", "salary"]].copy()
    return {"df": df}


def merge_tables_fixture() -> dict[str, Any]:
    customers = pd.DataFrame(
        {
            "customer_id": [1, 2, 3, 4, 5, 6, 7, 8],
            "name": ["Aarav", "Bela", "Chen", "Divya", "Eli", "Farah", "Gus", "Hana"],
            "city": ["Pune", "Mumbai", "Delhi", "Pune", "Mumbai", "Delhi", "Pune", "Mumbai"],
        }
    )
    orders = pd.DataFrame(
        {
            "order_id": [101, 102, 103, 104, 105, 106, 107, 108, 109, 110],
            "customer_id": [1, 2, 1, 3, 9, 4, 2, 5, 6, 3],
            "amount": [250, 80, 120, 300, 90, 150, 60, 400, 110, 75],
            "product": [
                "widget",
                "gadget",
                "gadget",
                "widget",
                "widget",
                "gadget",
                "widget",
                "widget",
                "gadget",
                "widget",
            ],
        }
    )
    return {"orders": orders, "customers": customers}
