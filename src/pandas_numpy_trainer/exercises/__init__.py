"""Exercise registry. Importing this module is the only place exercises are collected."""

from __future__ import annotations

from . import numpy_basics, pandas_basics
from ._types import Exercise

ALL: tuple[Exercise, ...] = (*numpy_basics.EXERCISES, *pandas_basics.EXERCISES)
BY_ID: dict[str, Exercise] = {exercise.id: exercise for exercise in ALL}


def get(exercise_id: str) -> Exercise:
    try:
        return BY_ID[exercise_id]
    except KeyError:
        raise KeyError(f"unknown exercise id: {exercise_id!r}") from None
