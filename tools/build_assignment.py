"""Write the instructor notebook from tools.spec."""

import sys
from pathlib import Path

import nbformat
from nbformat.v4 import new_code_cell, new_markdown_cell, new_notebook

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from tools.spec import (  # noqa: E402
    ASSIGNMENT_ID,
    EXERCISES,
    HIDDEN_POINTS,
    MANUAL_POINTS,
    MANUAL_PROMPTS,
    MANUAL_SOLUTION,
    NOTEBOOK_ID,
    PUBLIC_POINTS,
    instructor_answer,
)

AUTO_POINTS = (PUBLIC_POINTS + HIDDEN_POINTS) * len(EXERCISES)
TOTAL_POINTS = AUTO_POINTS + MANUAL_POINTS


def meta(grade_id, grade=False, solution=False, locked=False, points=None, task=False):
    nbgrader = {
        "grade": grade,
        "grade_id": grade_id,
        "locked": locked,
        "schema_version": 3,
        "solution": solution,
        "task": task,
    }
    if grade:
        nbgrader["points"] = points
    return {"nbgrader": nbgrader}


def markdown(source, grade_id, locked=False, grade=False, solution=False, points=None):
    cell = new_markdown_cell(source.strip() + "\n")
    cell.metadata = meta(
        grade_id,
        grade=grade,
        solution=solution,
        locked=locked,
        points=points,
    )
    return cell


def code(source, grade_id, grade=False, solution=False, locked=False, points=None):
    cell = new_code_cell(source.rstrip() + "\n")
    cell.metadata = meta(
        grade_id,
        grade=grade,
        solution=solution,
        locked=locked,
        points=points,
    )
    return cell


def intro():
    return f"""\
# Python basics

This assignment is graded with **nbgrader**. The autograded part is worth **{AUTO_POINTS} points**. The written question is worth **{MANUAL_POINTS} points**. The total is **{TOTAL_POINTS} points**.

## How to complete the notebook

1. Read each exercise. The contract of the function is the list of rules under the heading.
2. Replace the stub in each answer cell. The stub raises `NotImplementedError`.
3. Run the public test cell under your answer. Those tests cover ordinary inputs.
4. Do not edit locked cells. Locked cells include the instructions and the tests. If you change one, `nbgrader validate` reports a checksum error and the grader restores the original tests.
5. Hidden tests are not shown. They check the edge cases named in the instructions, and they run only when the assignment is graded.
6. The last question is read by a person. Autograding leaves that score blank until a grader enters it.
7. Before you submit, run `nbgrader validate {NOTEBOOK_ID}.ipynb` from the folder that contains this notebook.

Return values from functions. Printing the answer does not pass the tests.
"""


def build():
    cells = [
        markdown(intro(), "intro", locked=True),
    ]
    current_section = None
    for index, exercise in enumerate(EXERCISES, start=1):
        if exercise["section"] != current_section:
            current_section = exercise["section"]
            cells.append(
                markdown(
                    f"# {current_section}",
                    f"section_{index}",
                    locked=True,
                )
            )
        cells.append(
            markdown(
                f"## {exercise['title']}\n\n{exercise['prompt']}",
                f"{exercise['id']}_prompt",
                locked=True,
            )
        )
        cells.append(
            code(
                instructor_answer(exercise),
                f"{exercise['id']}_answer",
                solution=True,
            )
        )
        cells.append(
            code(
                "# Public tests. Run this cell to check the ordinary cases.\n"
                + exercise["public"].rstrip(),
                f"{exercise['id']}_public",
                grade=True,
                locked=True,
                points=PUBLIC_POINTS,
            )
        )
        cells.append(
            code(
                "# Hidden tests run during grading and are not shown in the student notebook.\n"
                "### BEGIN HIDDEN TESTS\n"
                + exercise["hidden"].rstrip()
                + "\n### END HIDDEN TESTS",
                f"{exercise['id']}_hidden",
                grade=True,
                locked=True,
                points=HIDDEN_POINTS,
            )
        )

    cells.append(markdown("# Exception handling: written answer", "section_written", locked=True))
    # nbgrader 0.9 only allows a mark-scheme region inside a task cell.
    # This answer is a manually graded solution cell. The rubric lives in
    # instructor/mark_scheme.md so it is not copied into the student release.
    manual = (
        MANUAL_PROMPTS.rstrip()
        + "\n\n### BEGIN SOLUTION\n"
        + MANUAL_SOLUTION.strip()
        + "\n### END SOLUTION\n"
    )
    cells.append(
        markdown(
            manual,
            "exception_strategy",
            grade=True,
            solution=True,
            points=MANUAL_POINTS,
        )
    )

    notebook = new_notebook(
        cells=cells,
        metadata={
            "kernelspec": {
                "display_name": "Python 3",
                "language": "python",
                "name": "python3",
            },
            "language_info": {
                "name": "python",
                "pygments_lexer": "ipython3",
            },
        },
    )
    destination = ROOT / "source" / ASSIGNMENT_ID / f"{NOTEBOOK_ID}.ipynb"
    destination.parent.mkdir(parents=True, exist_ok=True)
    nbformat.write(notebook, destination)
    print(destination)


if __name__ == "__main__":
    build()
