from pathlib import Path

from pandas_numpy_trainer import exercises
from pandas_numpy_trainer.checker import check

EXERCISE = exercises.get("numpy-row-sums")


def test_missing_solution(tmp_path: Path):
    ok, message = check(EXERCISE, tmp_path)
    assert not ok
    assert "missing" in message


def test_correct_solution_passes(tmp_path: Path):
    (tmp_path / "numpy-row-sums.py").write_text(
        "def solve(data):\n    return data.sum(axis=1)\n", encoding="utf-8"
    )
    ok, message = check(EXERCISE, tmp_path)
    assert ok, message


def test_wrong_solution_fails(tmp_path: Path):
    (tmp_path / "numpy-row-sums.py").write_text(
        "def solve(data):\n    return data.sum(axis=0)\n", encoding="utf-8"
    )
    ok, message = check(EXERCISE, tmp_path)
    assert not ok
    assert message


def test_unimplemented_solution_is_reported(tmp_path: Path):
    (tmp_path / "numpy-row-sums.py").write_text(
        "def solve(data):\n    raise NotImplementedError\n", encoding="utf-8"
    )
    ok, message = check(EXERCISE, tmp_path)
    assert not ok
    assert "not implemented" in message


def test_solution_raising_is_reported(tmp_path: Path):
    (tmp_path / "numpy-row-sums.py").write_text(
        "def solve(data):\n    return data.nope\n", encoding="utf-8"
    )
    ok, message = check(EXERCISE, tmp_path)
    assert not ok
    assert "solve() raised" in message
