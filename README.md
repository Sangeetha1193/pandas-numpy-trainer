# Demo link - 
https://pandas-numpy-trainer.streamlit.app/
# pandas-numpy-trainer

Small, checkable pandas/NumPy exercises. Each exercise ships a prompt and a
reference implementation; you write `solve(data)` in `solutions/<id>.py` and the
CLI tells you whether your result matches.

## Setup

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev,app]"
```

## Use

```powershell
python -m pandas_numpy_trainer list            # all exercise ids
python -m pandas_numpy_trainer list --topic numpy
python -m pandas_numpy_trainer show numpy-zscore
python -m pandas_numpy_trainer new numpy-zscore   # writes solutions/numpy-zscore.py
python -m pandas_numpy_trainer check numpy-zscore
python -m pandas_numpy_trainer check --all
```

`solve(data)` receives a fresh input every call, so it may mutate its argument
safely. Results are compared with `pandas.testing` / `numpy.testing`, not `==`.

## Web app

An interactive version with concept cards, quizzes, and hands-on labs:

```powershell
python -m pip install -e ".[dev,app]"
python -m streamlit run app.py
```

Each of the 5 modules has three tabs: **Concept**, **Quiz**, and **Lab**. In the
lab, assign your answer to `result` and press **Run & check**; the app compares
it with the reference output.

## Tests

```powershell
python -m pytest
python -m pytest tests/test_checker.py::test_correct_solution_passes
```

## Adding an exercise

Append an `Exercise` to `src/pandas_numpy_trainer/exercises/numpy_basics.py` or
`pandas_basics.py`, and add a fixture to `src/pandas_numpy_trainer/data.py` if the
existing ones do not fit. The registry picks it up automatically.
