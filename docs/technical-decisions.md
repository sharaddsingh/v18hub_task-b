# Technical decisions

## 2026-12-03 — Grade the notebook with nbgrader 0.9.6

Decision: use nbgrader 0.9.6 in a project-local virtual environment on Python 3.12.

Reason: the assignment asks for nbgrader's generate, validate, autograde, and feedback commands. Python 3.12.10 was already installed. Jupyter and nbgrader were not.

Alternatives: hand-written pytest outside the notebook, or a hosted grader such as Gradescope. Those would not demonstrate nbgrader.

Consequences: the student file, the hidden tests, the gradebook, and the HTML feedback are the standard nbgrader artifacts.

## 2026-12-03 — Call nbgrader through python.exe

Decision: start nbgrader with `tools/nbgrader_entry.py`, which rewrites the alembic subprocess to `python -m alembic`.

Reason: Windows Application Control blocks `nbgrader.exe` and `alembic.exe`. The official Python interpreter is allowed to run, and `python -m alembic` works.

Alternatives: put a `.cmd` shim ahead of `alembic.exe` on `PATH`. The virtual environment puts `Scripts` at the front of `PATH` when Python starts, so the blocked executable is still found first.

Consequences: documentation and the runner must not tell the user to execute the blocked launchers.

## 2026-12-03 — Separate public and hidden test cells

Decision: each function has one public grade cell and one hidden grade cell, 2 points each.

Reason: a single test cell scores all or nothing. Separate cells let `edge_cases` keep the public points and lose only the hidden points.

Alternatives: one cell with `BEGIN HIDDEN TESTS` under the public asserts. A hidden failure would also remove the public points.

Consequences: the student notebook shows a short locked cell that says the hidden tests are withheld. Autograde warns that those cells' checksums differ, then restores the instructor source.

## 2026-12-03 — Keep the written rubric out of the assignment source folder

Decision: the written answer is a manually graded solution cell. The rubric is `instructor/mark_scheme.md`.

Reason: nbgrader 0.9 accepts a `BEGIN MARK SCHEME` region only inside a task cell. Putting the rubric in `source/python_basics/` would also copy it into the student release, because generate_assignment copies that folder.

Alternatives: a task cell worth the same 4 points. That cell type does not use the solution stub that produces the automatic `No response.` comment.

Consequences: a blank answer scores 0 without a person. A completed answer waits for `manual_score`. The code score and the written score stay independent.
