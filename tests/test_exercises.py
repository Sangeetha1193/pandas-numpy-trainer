import pytest

from pandas_numpy_trainer import exercises
from pandas_numpy_trainer.compare import compare


@pytest.mark.parametrize("exercise", exercises.ALL, ids=lambda e: e.id)
def test_reference_is_deterministic(exercise):
    first = exercise.reference(exercise.make_input())
    second = exercise.reference(exercise.make_input())
    ok, message = compare(first, second)
    assert ok, message


@pytest.mark.parametrize("exercise", exercises.ALL, ids=lambda e: e.id)
def test_inputs_are_fresh_objects(exercise):
    # Solutions may mutate their input, so each call must hand out a new object.
    assert exercise.make_input() is not exercise.make_input()


def test_numpy_row_sums_values():
    exercise = exercises.get("numpy-row-sums")
    assert exercise.reference(exercise.make_input()).tolist() == [6.0, 15.0]


def test_pandas_region_totals_shape():
    exercise = exercises.get("pandas-region-totals")
    result = exercise.reference(exercise.make_input())
    assert list(result.columns) == ["region", "revenue"]
    assert result["region"].tolist() == ["east", "north", "south", "west"]
