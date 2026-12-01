# AGENTS.md

Hands-on pandas/NumPy exercise trainer: learners implement `solve(data)` in
`solutions/<exercise-id>.py`; the CLI compares it to a reference implementation.

## Commands

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev,app]"

python -m pytest
python -m pytest tests/test_checker.py::test_correct_solution_passes   # single test
python -m ruff check .
python -m pandas_numpy_trainer list            # or: pnt list
python -m pandas_numpy_trainer check --all
python -m streamlit run app.py
```

- `pytest` works from the repo root even without installing (tests/conftest.py
  prepends `src/` and the repo root to `sys.path`).
- Running `python -m pandas_numpy_trainer` does **not** work uninstalled: the
  `src/` layout means you need `pip install -e .` or `PYTHONPATH=src`.
- Run ruff before tests; there is no separate typecheck step and no CI.

## Web app (Streamlit)

- `app.py` is UI only. Module content lives in `app_content/`, one file per module;
  `app_content/__init__.py` defines the ordered `MODULES` registry. Adding a
  module means creating `app_content/<name>.py` with `MODULE = Module(...)` and
  registering it there.
- `app_logic.py` must stay Streamlit-free: it executes lab code, compares results,
  and grades quizzes, so tests run without a browser. Do not import `streamlit`
  into `app_content/` or `app_logic.py`.
- Labs preload `np`, `pd`, and a fresh fixture dict, and expect the learner's answer
  in `result`. `compare_values` ignores index and column order but enforces row
  order, values, and shape.
- `app_content/models.py` validates content at import time: exactly 3 quiz
  questions per module, one explanation per option, and hints that do not contain
  `=`. Fixtures must return new objects on every call.
- Streamlit smoke tests use `streamlit.testing.v1.AppTest` and skip when Streamlit
  is not installed; install the `app` extra to run them.

## CLI trainer layout and invariants

- `src/pandas_numpy_trainer/` is the package. `exercises/__init__.py` builds the
  registry from `numpy_basics.EXERCISES` and `pandas_basics.EXERCISES` only —
  a new exercise module must be imported there or it silently never appears.
- `data.py` fixtures must return a **fresh object per call**: solutions are
  allowed to mutate their input, and `checker.py` calls `make_input()` separately
  for the learner and the reference.
- `Exercise.reference` is the expected answer (not a test). `compare.py` uses
  `pandas.testing`/`numpy.testing`, so results are compared structurally, not
  with `==`.
- Solution files are loaded by path via `importlib` and are not a package. They
  must define `solve(data)`. `solutions/*.py` is git-ignored (see `.gitignore`).
- The global `--solutions-dir` flag must come **before** the subcommand, e.g.
  `pnt --solutions-dir tmp check numpy-zscore` (argparse top-level option).

## Adding an exercise

1. Add/reuse a fixture in `src/pandas_numpy_trainer/data.py`.
2. Append an `Exercise` to the matching module in `exercises/`.
3. Add a value assertion in `tests/test_exercises.py` if the reference is
   non-obvious; the parametrized tests cover determinism automatically.
4. `python -m pytest` then `python -m ruff check .`.
