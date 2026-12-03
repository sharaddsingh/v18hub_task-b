# Integrating this nbgrader workflow into a learning platform

The local project already is the grading pipeline. A learning platform does not replace nbgrader. It stores notebooks, starts the same commands, and sends the resulting score back to the course the student is enrolled in.

This assignment is the concrete example: assignment id `python_basics`, notebook `python_basics.ipynb`, maximum score 36, course id `python_basics_101`.

## Roles

| Piece | Responsibility |
| --- | --- |
| Authoring service | Stores `source/python_basics/python_basics.ipynb` and `instructor/mark_scheme.md` |
| Release store | Stores the notebook produced by `nbgrader generate_assignment` |
| Submission store | Stores one uploaded notebook per student |
| Grade worker | Runs validate and autograde in an isolated container |
| Gradebook | `gradebook.db` for nbgrader, plus the platform's own grade record |
| Grader UI | Shows the written cell when `needs_manual_grade` is true |
| Learning system | Receives the final score, for example through LTI Assignment and Grade Services |

Students never receive the `source/` tree. That tree contains the solutions and the hidden tests.

## Publish

When an instructor publishes the assignment, a worker with the instructor files runs:

```text
python tools/nbgrader_entry.py generate_assignment python_basics --force
```

The platform saves `release/python_basics/python_basics.ipynb` as the file students download or open. It does not publish `source/`, `gradebook.db`, or `instructor/mark_scheme.md`.

Before publish, the same worker runs:

```text
python -m unittest tests.test_reference_solution
python tools/nbgrader_entry.py validate source/python_basics/python_basics.ipynb
```

Publish is rejected if the instructor solution does not pass its own tests.

## Submit

The student edits only the answer cells. In this project those cells are the eight function cells and `exception_strategy`. The student can run the public tests locally, or the platform can run:

```text
python tools/nbgrader_entry.py validate submitted/<student_id>/python_basics/python_basics.ipynb
```

Validation here executes the public tests only. The results in `docs/evaluation-results.md` show what the platform should display:

| Submission | Validation message | What grading later does |
| --- | --- | --- |
| `correct_impl` | passed | full credit |
| `incorrect_impl` | 8 cells failed with `AssertionError` | 0 on every code cell |
| `missing_impl` | 9 cells failed with `NotImplementedError`, written answer blank | 0, comment `No response.` |
| `runtime_error` | 8 cells failed with `RuntimeError` | 0 on code cells; written score is separate |
| `edge_cases` | passed | public tests keep their points; hidden tests score 0 |

A passed validation is not a final grade. `edge_cases` is the example: the public tests pass, and the hidden tests fail only after autograde restores them.

If the student edits a locked test cell, validate reports that the test cell changed, as it did for `build/tampered.ipynb`. The platform can reject that upload. Autograde also overwrites locked cells from `source/`, so deleting or weakening a test does not raise the score.

On this version of nbgrader, `validate` prints the failure and still exits 0. The worker has to read the output for `VALIDATION FAILED` and `HAVE CHANGED`, which is what `tools/run_evaluation.py` does.

## Grade

A queue worker, not the web server, grades one submission at a time. The job directory looks like this repository:

```text
submitted/<student_id>/python_basics/python_basics.ipynb
source/python_basics/python_basics.ipynb
nbgrader_config.py
```

The worker runs:

```text
python tools/nbgrader_entry.py autograde python_basics --force
```

nbgrader copies the submission to `autograded/`, replaces locked cells with the instructor versions, executes the notebook, and writes points into `gradebook.db`. `ExecutePreprocessor.timeout` in `nbgrader_config.py` is 60 seconds per cell. A cell that exceeds that limit is recorded as a timeout error and scores 0.

The worker should run in a container with:

- no outbound network
- a CPU and memory limit
- a non-root user
- a writable directory only for `submitted/`, `autograded/`, `feedback/`, and the gradebook
- the instructor `source/` tree mounted read-only

Student code must not run inside the platform's API process. The five demonstration notebooks are enough to show why: a runtime error is expected student behavior, and the worker has to keep going after it. nbgrader already does that (`allow_errors` is on), so one crashing answer does not skip the rest of the notebook.

After autograde, code cells have an `auto_score`. The written cell `exception_strategy` has no `auto_score` when the student replaced `YOUR ANSWER HERE`. The platform opens that cell in the grader UI, the person applies `instructor/mark_scheme.md`, and the worker stores the result the same way `tools/run_evaluation.py` does:

- `grade.manual_score` is the points awarded, from 0 to 4
- `grade.needs_manual_grade` is set to false
- `comment.manual_comment` is the feedback sentence

A blank written answer is already 0. The comment is `No response.` and no person has to open it.

The worker then runs:

```text
python tools/nbgrader_entry.py generate_feedback python_basics --force
python tools/nbgrader_entry.py export
```

`feedback/<student_id>/python_basics/python_basics.html` is the page the student sees. It includes the score of each cell and the traceback. For `runtime_error` that page shows notebook score 4.0 / 36.0 and written score 4.0 / 4.0, with `RuntimeError` on the code cells. `grades.csv` is the flat export: one row per student, with `score` and `max_score`.

## Sending the grade to the learning system

For LTI Advantage, the assignment is one line item with `scoreMaximum` 36. After the gradebook row is final:

- `scoreGiven` is the nbgrader `score` (`grades.csv` column `score`)
- `activityProgress` is `Completed`
- `gradingProgress` is `PendingManual` while `exception_strategy` still needs a person, and `FullyGraded` after `manual_score` is set or the answer was blank
- the comment shown to the student can be a link to the HTML feedback

The same numbers work for a platform that does not use LTI. The platform reads `gradebook.db` or `grades.csv` and writes its own grade table. nbgrader remains the scorer. The platform remains the system of record for enrollment, due dates, and the grade the student sees on the course page.

`gradebook.db` in this demo holds one course. A platform that hosts many courses should use one gradebook file or database schema per course, and should pass the same `course_id` that `nbgrader_config.py` sets (`python_basics_101`). Sharing one SQLite file across concurrent workers is not safe. The worker for a course should be the only writer, or the platform should use a server database that nbgrader can open with a SQLAlchemy URL.

## What the platform stores versus what nbgrader stores

| Data | Where it lives |
| --- | --- |
| Enrollment and names | Platform. This demo registers `first_name` and `last_name` only so the export is readable |
| Due date and late penalty | Platform, or nbgrader's due-date fields if the platform chooses to set them |
| Notebook bytes | Object storage, copied into `submitted/` for the job |
| Hidden tests and solutions | Instructor storage only |
| Per-cell points and comments | `gradebook.db` |
| Student-visible feedback | The generated HTML |
| Official course grade | The learning system's gradebook, copied from `score` / `max_score` |

## Failure behavior the platform can rely on

These are the behaviors already measured in this project.

- A wrong return value fails the assertion. That cell scores 0, and the traceback in the HTML is `AssertionError`. Other cells still run.
- A raised exception inside the function also scores 0. The traceback names the exception. In the demo it is `RuntimeError`. The written score is unaffected.
- An untouched stub stays `raise NotImplementedError()`. The cell scores 0. The solution checksum is unchanged, so the comment is `No response.`
- Edge cases that were specified in the instructions, but not shown in the public tests, score 0 on the hidden cell only. The student keeps the public points.
- A changed locked test is detected by validate and is replaced during autograde, so the instructor tests are the ones that run.

The platform's job status can mirror those outcomes: `tests_failed`, `runtime_error`, `no_response`, `partial_credit`, and `needs_manual_grade`. The numeric grade still comes only from the gradebook.
