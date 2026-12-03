# v18hub_task-b

This folder is Task B: an automated grading workflow for a small Python assignment. The assignment is a Jupyter notebook. nbgrader 0.9.6 builds the student copy, checks submissions, runs the tests, and writes scores and feedback.

The notebook covers:

- Python functions
- Lists and dictionaries
- Loops and conditional statements
- Exception handling

The total is 36 points. Each of the eight functions has a public test worth 2 points and a hidden test worth 2 points. The written question is worth 4 points and is read by a person.

## What this project does

1. The instructor notebook in `source/` contains the real answers and the hidden tests.
2. `generate_assignment` removes those answers and hidden tests and writes the student notebook in `release/`.
3. A student edits a copy of that notebook and saves it under `submitted/<student_id>/`.
4. `validate` runs the public tests and checks that locked test cells were not edited. It prints the result in the terminal. It does not save a grade.
5. `autograde` puts the hidden tests back, runs the notebook, and stores points in `gradebook.db`.
6. `generate_feedback` writes an HTML report for the student.
7. `export` writes `grades.csv`.

JupyterLab is where a person opens and edits the notebook. It does not grade by itself. Grading starts when the nbgrader commands below are run.

## Architecture

Everything lives in one course folder. The course id is `python_basics_101`. The assignment id is `python_basics`. The notebook name is `python_basics.ipynb`.

```text
instructor notebook (source)
        |
        | generate_assignment
        v
student notebook (release)
        |
        | student saves a copy
        v
submission (submitted/<student_id>)
        |
        | validate          -> terminal message only
        | autograde         -> gradebook.db and autograded/
        | generate_feedback -> feedback/
        | export            -> grades.csv
```

`tools/spec.py` is the single description of the exercises, the instructor solution, the public tests, the hidden tests, and the five demo answers. `tools/build_assignment.py` turns that description into the instructor notebook. nbgrader then owns release, execution, points, and HTML feedback.

Locked cells are the instructions and the tests. Students can edit only the answer cells. During autograde, nbgrader copies the locked cells from `source/` again, so changing a test does not raise the score. Hidden-test cells show a checksum warning during autograde. That warning is expected: the student file has the hidden region removed, and autograde restores it before running the tests.

On this PC, Windows Application Control blocks `nbgrader.exe` and `alembic.exe`. Every command below starts nbgrader with the virtual environment's `python.exe` and `tools/nbgrader_entry.py`. That file forwards nbgrader's database call to `python -m alembic`.

## Setup

Open PowerShell in this folder.

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -m ipykernel install --sys-prefix --name=python3 --display-name="Python 3"
```

`.venv` is not part of the git repository. Create it on each new machine with the commands above.

## Commands

Run these from this folder. Do not type `generate_assignment` or `nbgrader` by themselves. PowerShell does not know those names.

### Open the notebook in JupyterLab

```powershell
.venv\Scripts\python.exe -m jupyterlab
```

### Build the instructor notebook from tools/spec.py

```powershell
.venv\Scripts\python.exe tools\build_assignment.py
```

### Check the instructor solution without nbgrader

```powershell
.venv\Scripts\python.exe -m unittest tests.test_reference_solution
```

### Generate the student version

```powershell
.venv\Scripts\python.exe tools\nbgrader_entry.py generate_assignment python_basics --force
```

This writes `release/python_basics/python_basics.ipynb`. Running it again replaces that file and removes any answers typed into it.

### Validate a submission

```powershell
.venv\Scripts\python.exe tools\nbgrader_entry.py validate submitted\correct_impl\python_basics\python_basics.ipynb
```

`Success!` means the public tests passed. `VALIDATION FAILED` means at least one public test failed. The result stays in the terminal. Validate does not update `grades.csv` or the HTML feedback.

### Autograde one student and write feedback

```powershell
.venv\Scripts\python.exe tools\nbgrader_entry.py autograde python_basics --student correct_impl --force
.venv\Scripts\python.exe tools\nbgrader_entry.py generate_feedback python_basics --student correct_impl --force
```

Replace `correct_impl` with the student id. The HTML report is `feedback/<student_id>/python_basics/python_basics.html`.

### Export every stored score

```powershell
.venv\Scripts\python.exe tools\nbgrader_entry.py export
```

This writes `grades.csv`.

### Run the full demonstration again

```powershell
.venv\Scripts\python.exe tools\run_evaluation.py
```

This rebuilds the instructor notebook, the student notebook, the five demo submissions, the validation record, the grades, and the HTML feedback. It deletes `submitted/my_attempt` if that folder exists. Use it when you want the official five-student demo, not when you want to keep a personal attempt.

## Answer the assignment as a student

1. Generate the student notebook with the command above, or use the copy already in `release/`.
2. Copy it into a submission folder. Autograde only reads `submitted/<student_id>/python_basics/python_basics.ipynb`.

```powershell
New-Item -ItemType Directory -Force submitted\my_attempt\python_basics
Copy-Item release\python_basics\python_basics.ipynb submitted\my_attempt\python_basics\python_basics.ipynb -Force
```

3. Open `submitted\my_attempt\python_basics\python_basics.ipynb` in JupyterLab.
4. In each answer cell, keep the `def` line and the docstring. Delete only `# YOUR CODE HERE` and `raise NotImplementedError()`, then write the function body.
5. For the written question, replace `YOUR ANSWER HERE` inside that same cell. Do not add a new cell under it.
6. Save the notebook.
7. Check the public tests:

```powershell
.venv\Scripts\python.exe tools\nbgrader_entry.py validate submitted\my_attempt\python_basics\python_basics.ipynb
```

8. Grade that saved file:

```powershell
.venv\Scripts\python.exe tools\nbgrader_entry.py autograde python_basics --student my_attempt --force
.venv\Scripts\python.exe tools\nbgrader_entry.py generate_feedback python_basics --student my_attempt --force
```

9. Open `feedback\my_attempt\python_basics\python_basics.html` in a browser.

`validate` can also be pointed at `release\python_basics\python_basics.ipynb` if that is the file you edited. `autograde` still needs the copy under `submitted\`.

## The five demonstration results

These submissions show how the grader treats different kinds of work. The numbers are in `grades.csv` and `docs/evaluation-results.md`.

| Student id | What was submitted | Score |
| --- | --- | ---: |
| `correct_impl` | Answers that match the exercise rules | 36 / 36 |
| `incorrect_impl` | Functions that return the wrong value | 1 / 36 |
| `missing_impl` | The untouched student notebook | 0 / 36 |
| `runtime_error` | Functions that raise `RuntimeError`, plus a written answer | 4 / 36 |
| `edge_cases` | Ordinary cases pass and the hidden edge cases fail | 18 / 36 |

`incorrect_impl` receives 1 point only for a weak written answer. `runtime_error` receives 4 points only for the written answer. Code score and written score are separate. `edge_cases` passes `validate`, because hidden tests are not in the student file, and then loses those 16 points during `autograde`.

`build/tampered.ipynb` is a student notebook with one locked test edited. `validate` reports that the test cell changed.

## What the feedback contains

Each HTML file shows the total score, the score of every test cell, and the error traceback when a test fails. A correct code cell has a score and no extra sentence.

nbgrader writes the comment `No response.` when an answer cell is still the original stub. A person can also store a comment on the written question. Those comments are in the demo feedback:

- `correct_impl`: "Clear distinction, with safe_divide as the example."
- `incorrect_impl`: "The answer is about avoiding exceptions. It does not explain catching versus propagating."
- `runtime_error`: "The written answer is fine. The code cells failed on their own."
- `edge_cases`: "Mentions catching an error, but not when the function should let it propagate."
- `missing_impl`: `No response.`

The rubric used for the written question is `instructor/mark_scheme.md`. It is kept outside `source/` so `generate_assignment` does not copy it into the student notebook.

## What every file and folder does

| Path | What it does |
| --- | --- |
| `README.md` | This guide. |
| `requirements.txt` | The Python packages to install, including nbgrader 0.9.6, notebook, and JupyterLab. |
| `nbgrader_config.py` | Tells nbgrader the course id, the course folder, and the 60-second limit for each notebook cell. |
| `.gitignore` | Keeps `.venv`, Python cache files, and Jupyter checkpoint files out of git. |
| `AGENTS.md` | Short notes for a later editing session. |
| `tools/spec.py` | Exercise text, instructor solution, public tests, hidden tests, and the five demo answers. |
| `tools/build_assignment.py` | Writes `source/python_basics/python_basics.ipynb` from `tools/spec.py`. |
| `tools/make_submissions.py` | Copies the release notebook and fills in the five demo answers. |
| `tools/nbgrader_entry.py` | Starts nbgrader without the blocked `nbgrader.exe` and `alembic.exe` launchers. |
| `tools/run_evaluation.py` | Runs the full generate, validate, autograde, feedback, and export sequence. |
| `tests/test_reference_solution.py` | Runs the public and hidden checks on the instructor solution without nbgrader. |
| `instructor/mark_scheme.md` | The 4-point rubric for the written question. |
| `source/python_basics/python_basics.ipynb` | Instructor notebook. It contains solutions and hidden tests. |
| `release/python_basics/python_basics.ipynb` | Student notebook produced by `generate_assignment`. |
| `submitted/<student_id>/python_basics/python_basics.ipynb` | One saved submission. This is the file `autograde` reads. |
| `autograded/<student_id>/python_basics/python_basics.ipynb` | The submission after hidden tests were restored and the notebook was executed. |
| `feedback/<student_id>/python_basics/python_basics.html` | The score and feedback page for that student. |
| `gradebook.db` | The SQLite database where nbgrader stores points and comments. |
| `grades.csv` | One row per student, with `score` and `max_score`. |
| `build/tampered.ipynb` | Example of a submission whose locked test was edited. |
| `docs/evaluation-results.md` | Validation messages and the score of every cell for the five demo students. |
| `docs/platform-integration.md` | How a learning site would call this same workflow after a student submits. |
| `docs/technical-decisions.md` | Why these grading choices were made. |
| `docs/current-state.md` | What is finished and what the known limits are. |
| `docs/project-activity.md` | Record of the work done on this task. |
| `docs/session-handover.md` | Where to resume if the work is continued later. |

## Workflow in one pass

```powershell
.venv\Scripts\python.exe tools\build_assignment.py
.venv\Scripts\python.exe -m unittest tests.test_reference_solution
.venv\Scripts\python.exe tools\nbgrader_entry.py generate_assignment python_basics --force
.venv\Scripts\python.exe tools\nbgrader_entry.py validate source\python_basics\python_basics.ipynb
.venv\Scripts\python.exe tools\nbgrader_entry.py autograde python_basics --force
.venv\Scripts\python.exe tools\nbgrader_entry.py generate_feedback python_basics --force
.venv\Scripts\python.exe tools\nbgrader_entry.py export
```

`autograde` without `--student` grades every student folder under `submitted/`. The five demo folders must already exist. `tools/run_evaluation.py` creates them and then runs this sequence.

## A larger learning platform

A course website would not replace nbgrader. It would store the notebooks and start the same commands:

- On publish, run `generate_assignment` and give students only the file from `release/`.
- On submit, store the upload at `submitted/<student_id>/python_basics/python_basics.ipynb`.
- A background job, not the website process, runs `autograde` and `generate_feedback`.
- The site reads `score` and `max_score` from `grades.csv` or `gradebook.db` and shows the HTML feedback to the student.

The written question stays unmarked until a person enters `manual_score`. Details, including LTI grade passback and running student code in a container, are in `docs/platform-integration.md`.
