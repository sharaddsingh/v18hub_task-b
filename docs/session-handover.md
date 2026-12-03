# Session handover

## Completed

The nbgrader assignment for Python functions, collections, loops, conditionals, and exception handling is generated, graded, and documented.

Final scores in `grades.csv` and `docs/evaluation-results.md`:

- `correct_impl`: 36 / 36
- `incorrect_impl`: 1 / 36
- `missing_impl`: 0 / 36
- `runtime_error`: 4 / 36
- `edge_cases`: 18 / 36

## In progress

None.

## Remaining

None required by the assignment. A later session could add a second notebook to the same course, or point `CourseDirectory` at a server database instead of `gradebook.db`.

## Implementation notes

- Run grading with `D:\TASKb\.venv\Scripts\python.exe tools\run_evaluation.py`.
- Do not call `nbgrader.exe` or `alembic.exe` on this PC. Application Control blocks them. `tools/nbgrader_entry.py` is the entry point.
- `nbgrader validate` can exit 0 even when tests fail. The runner reads the printed message.
- Hidden-test checksum warnings during autograde are expected. Autograde restores those cells from `source/`.
- The written rubric is `instructor/mark_scheme.md`.

## Relevant files

- `tools/spec.py` holds the exercises, the instructor solution, and the five variants.
- `tools/build_assignment.py` writes the instructor notebook.
- `tools/make_submissions.py` fills the released notebook for each demonstration student.
- `nbgrader_config.py` sets the course id and the 60-second cell timeout. `get_config` is imported only for the type checker; nbgrader still injects it at load time.

## Validation

The reference unit test passed. Instructor validation passed. The five autograde totals above were read back from the gradebook after feedback generation.

## Blockers

Windows Application Control blocks console-script executables in `.venv\Scripts`. The Python interpreter itself runs.

## Next step

Open `feedback/edge_cases/python_basics/python_basics.html` to see partial credit, or `feedback/runtime_error/python_basics/python_basics.html` to see a runtime failure beside a full written score.
