"""Build the five demonstration submissions from the released notebook."""

import shutil
import sys
from pathlib import Path

import nbformat

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from tools.spec import (  # noqa: E402
    ASSIGNMENT_ID,
    EXERCISES,
    NOTEBOOK_ID,
    STUDENTS,
    VARIANTS,
    exercise_by_id,
    solved_answer,
)


def student_body(variant, exercise_id):
    if variant == "correct":
        return exercise_by_id(exercise_id)["solution"]
    if variant == "missing":
        return None
    return VARIANTS[variant][exercise_id]


def apply_variant(notebook, student):
    bodies = {
        exercise["id"]: student_body(student["variant"], exercise["id"])
        for exercise in EXERCISES
    }
    for cell in notebook.cells:
        nbgrader = cell.metadata.get("nbgrader", {})
        grade_id = nbgrader.get("grade_id", "")
        if grade_id.endswith("_answer") and cell.cell_type == "code":
            exercise_id = grade_id[: -len("_answer")]
            body = bodies.get(exercise_id)
            if body is not None:
                cell.source = solved_answer(exercise_by_id(exercise_id), body)
        elif grade_id == "exception_strategy" and student["essay"]:
            if "YOUR ANSWER HERE" not in cell.source:
                raise RuntimeError("student notebook has no written-answer stub")
            cell.source = cell.source.replace("YOUR ANSWER HERE", student["essay"])


def write_submissions():
    release = ROOT / "release" / ASSIGNMENT_ID / f"{NOTEBOOK_ID}.ipynb"
    if not release.exists():
        raise FileNotFoundError(
            "Release notebook is missing. Run nbgrader generate_assignment first."
        )
    for student in STUDENTS:
        destination = (
            ROOT / "submitted" / student["id"] / ASSIGNMENT_ID / f"{NOTEBOOK_ID}.ipynb"
        )
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(release, destination)
        notebook = nbformat.read(destination, as_version=4)
        apply_variant(notebook, student)
        nbformat.write(notebook, destination)
        print(destination)


if __name__ == "__main__":
    write_submissions()
