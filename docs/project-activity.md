# Project activity

## 2026-12-03 — nbgrader Python assignment

Objective: build a small Python notebook assignment and grade it with nbgrader, including correct, incorrect, missing, runtime-error, and edge-case submissions.

Implementation summary: created an instructor notebook with eight autograded functions and one written question, generated the student notebook, validated five submissions plus one tampered notebook, autograded them, recorded written scores, and exported grades and HTML feedback.

Files created:

- `source/python_basics/python_basics.ipynb`
- `release/python_basics/python_basics.ipynb`
- `submitted/<student_id>/python_basics/python_basics.ipynb` for five student ids
- `autograded/`, `feedback/`, `gradebook.db`, `grades.csv`
- `nbgrader_config.py`, `requirements.txt`, `tools/`, `tests/test_reference_solution.py`
- `instructor/mark_scheme.md`, `README.md`, `docs/platform-integration.md`, `docs/evaluation-results.md`

Technical decisions: nbgrader 0.9.6 in a local virtual environment; public and hidden tests in separate cells; written rubric kept outside `source/` so it is not released; `tools/nbgrader_entry.py` used because Windows Application Control blocks `nbgrader.exe` and `alembic.exe`.

Tests:

- `python -m unittest tests.test_reference_solution` passed.
- `nbgrader validate` on the instructor notebook passed.
- Autograde scores: correct 36/36, incorrect 1/36, missing 0/36, runtime 4/36, edge 18/36.
- Validation: incorrect failed with AssertionError, missing failed with NotImplementedError, runtime failed with RuntimeError, edge passed public tests, a tampered locked cell was reported as changed.

Pending: none for this assignment. Re-run with `python tools/run_evaluation.py` using the virtual environment interpreter.

## 2026-12-04 — Silence undefined get_config in course config

Objective: clear the type-checker error `"get_config" is not defined` in `nbgrader_config.py` without changing how nbgrader loads the course.

Implementation summary: import `get_config` only when `TYPE_CHECKING` is true. At runtime the name stays the function traitlets injects into the config file.

Files modified: `nbgrader_config.py`.

Technical decision: a normal import would replace the injected function. That function returns the loader’s config object; the public `get_config()` can return a different object.

Tests: loaded `nbgrader_config.py` with `PyFileConfigLoader`. Course id `python_basics_101`, root `D:\TASKb`, timeout 60, and `interrupt_on_timeout` True. Editor diagnostics for the file were clean.

Pending: none.
