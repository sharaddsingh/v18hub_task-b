# Current state

## Implemented

- Instructor notebook `source/python_basics/python_basics.ipynb` with locked instructions, autograded answers, public tests, and hidden tests.
- Written question `exception_strategy`, graded manually from `instructor/mark_scheme.md`.
- Student release in `release/python_basics/`.
- Five graded submissions and one tampered notebook used only for validation.
- HTML feedback, `grades.csv`, and `gradebook.db`.
- Independent check of the instructor solution in `tests/test_reference_solution.py`.
- Platform integration notes in `docs/platform-integration.md`.

## Incomplete

No assignment requirement is left open.

## Known limitations

- `nbgrader.exe` and `alembic.exe` cannot be launched on this PC. Use `.venv\Scripts\python.exe` and `tools/nbgrader_entry.py`.
- `nbgrader validate` exits 0 even when it prints a failure. Callers must read the output.
- Autograde prints a checksum warning for every hidden-test cell because the student copy does not contain the hidden region. Grading still uses the instructor tests.
- The gradebook is a single SQLite file, `gradebook.db`. It is suitable for this demo, not for concurrent workers.

## Integrations

nbgrader 0.9.6, Jupyter notebook execution through ipykernel, and the local gradebook. No external service is connected.

## Architecture

One course directory at the repository root. `tools/spec.py` is the source of the exercise text, the reference solution, and the sample answers. nbgrader owns release generation, execution, points, and feedback HTML.
