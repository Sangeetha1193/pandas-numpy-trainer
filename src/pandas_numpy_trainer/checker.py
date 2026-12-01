from __future__ import annotations

import importlib.util
from pathlib import Path
from typing import Any

from .compare import compare
from .exercises import Exercise


def load_solve(path: Path) -> Any:
    """Import a standalone solution file and return its `solve` callable."""
    if not path.is_file():
        raise FileNotFoundError(path)
    spec = importlib.util.spec_from_file_location(f"_solution_{path.stem}", path)
    if spec is None or spec.loader is None:
        raise ImportError(f"cannot load {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    solve = getattr(module, "solve", None)
    if not callable(solve):
        raise AttributeError(f"{path} must define solve(data)")
    return solve


def check(exercise: Exercise, solutions_dir: Path) -> tuple[bool, str]:
    path = solutions_dir / f"{exercise.id}.py"
    if not path.is_file():
        return False, f"missing {path} (run: new {exercise.id})"
    try:
        solve = load_solve(path)
    except Exception as exc:
        return False, f"could not import {path.name}: {type(exc).__name__}: {exc}"

    try:
        actual = solve(exercise.make_input())
    except NotImplementedError:
        return False, "solve() is not implemented yet"
    except Exception as exc:
        return False, f"solve() raised {type(exc).__name__}: {exc}"

    expected = exercise.reference(exercise.make_input())
    return compare(actual, expected)
