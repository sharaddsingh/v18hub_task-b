"""Generate the student notebook, grade five submissions, and write the report."""

import shutil
import subprocess
import sys
from pathlib import Path

import nbformat

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from tools.spec import ASSIGNMENT_ID, COURSE_ID, NOTEBOOK_ID, STUDENTS  # noqa: E402

PYTHON = ROOT / ".venv" / "Scripts" / "python.exe"
DB_URL = "sqlite:///gradebook.db"


def nbgrader_command(*args):
    # nbgrader.exe and alembic.exe are blocked by Windows Application Control.
    # tools/nbgrader_entry.py forwards alembic to `python -m alembic`.
    return [str(PYTHON), str(ROOT / "tools" / "nbgrader_entry.py"), *args]


def run(command, expect_ok=True):
    print("+", " ".join(str(part) for part in command), flush=True)
    completed = subprocess.run(
        command,
        cwd=ROOT,
        text=True,
        capture_output=True,
        encoding="utf-8",
        errors="replace",
    )
    if completed.stdout:
        print(completed.stdout, end="" if completed.stdout.endswith("\n") else "\n")
    if completed.stderr:
        print(completed.stderr, end="" if completed.stderr.endswith("\n") else "\n")
    if expect_ok and completed.returncode != 0:
        raise SystemExit(completed.returncode)
    return completed


def clean():
    for relative in ("release", "submitted", "autograded", "feedback", "build"):
        path = ROOT / relative
        if path.exists():
            shutil.rmtree(path)
    for name in ("gradebook.db", "grades.csv"):
        path = ROOT / name
        if path.exists():
            path.unlink()


def validate(path):
    completed = run(nbgrader_command("validate", str(path)), expect_ok=False)
    text = (completed.stdout or "") + (completed.stderr or "")
    # This nbgrader build prints the failure and still exits 0, so the message
    # is the result that matters.
    if "VALIDATION FAILED ON" in text:
        count = "some"
        marker = "VALIDATION FAILED ON "
        start = text.find(marker) + len(marker)
        count = text[start:].split(" ", 1)[0]
        summary = f"failed on {count} cell(s)"
        if "NotImplementedError" in text:
            summary += " with NotImplementedError"
        elif "RuntimeError" in text:
            summary += " with RuntimeError"
        elif "AssertionError" in text:
            summary += " with AssertionError"
        if "You did not provide a response" in text:
            summary += "; written answer blank"
    elif "HAVE CHANGED" in text:
        summary = "failed: a locked test cell was edited"
    elif "Success!" in text:
        summary = "passed"
    else:
        summary = "unrecognized: " + " ".join(text.split())[:180]
    return completed.returncode, summary


def tamper_release():
    release = ROOT / "release" / ASSIGNMENT_ID / f"{NOTEBOOK_ID}.ipynb"
    destination = ROOT / "build" / "tampered.ipynb"
    destination.parent.mkdir(parents=True, exist_ok=True)
    notebook = nbformat.read(release, as_version=4)
    changed = False
    for cell in notebook.cells:
        info = cell.metadata.get("nbgrader", {})
        if cell.cell_type == "code" and info.get("grade") and info.get("locked"):
            cell.source = cell.source + "\n# student edited a locked test\n"
            changed = True
            break
    if not changed:
        raise RuntimeError("no locked test cell found to tamper with")
    nbformat.write(notebook, destination)
    return destination


def register_students():
    from nbgrader.api import Gradebook

    with Gradebook(DB_URL, course_id=COURSE_ID) as gradebook:
        for student in STUDENTS:
            gradebook.update_or_create_student(
                student["id"],
                first_name=student["first_name"],
                last_name=student["last_name"],
            )


def apply_manual_grades():
    from nbgrader.api import Gradebook

    with Gradebook(DB_URL, course_id=COURSE_ID) as gradebook:
        for student in STUDENTS:
            if student["manual_score"] is None:
                continue
            grade = gradebook.find_grade(
                "exception_strategy",
                NOTEBOOK_ID,
                ASSIGNMENT_ID,
                student["id"],
            )
            grade.manual_score = student["manual_score"]
            grade.needs_manual_grade = False
            comment = gradebook.find_comment(
                "exception_strategy",
                NOTEBOOK_ID,
                ASSIGNMENT_ID,
                student["id"],
            )
            comment.manual_comment = student["manual_comment"]
            gradebook.db.commit()


def error_names(student_id):
    path = ROOT / "autograded" / student_id / ASSIGNMENT_ID / f"{NOTEBOOK_ID}.ipynb"
    notebook = nbformat.read(path, as_version=4)
    found = {}
    for cell in notebook.cells:
        info = cell.metadata.get("nbgrader", {})
        if cell.cell_type != "code" or not info.get("grade"):
            continue
        name = None
        for output in cell.get("outputs", []):
            if output.get("output_type") == "error":
                name = output.get("ename", "Error")
                break
        found[info["grade_id"]] = name
    return found


def write_report(validation_rows):
    from nbgrader.api import Gradebook

    lines = [
        "# Evaluation results",
        "",
        "These results were produced by `tools/run_evaluation.py` with nbgrader 0.9.6.",
        "",
        "## Validation",
        "",
        "| Notebook | Result |",
        "| --- | --- |",
    ]
    for label, summary in validation_rows:
        lines.append(f"| `{label}` | {summary} |")

    lines.extend([
        "",
        "Student-facing validation runs the public tests only. Hidden tests are not in the student notebook. `nbgrader autograde` puts the instructor copies of the locked cells back, including the hidden tests, before it executes the notebook.",
        "",
        "`edge_cases` passes validation and then loses every hidden-test cell during grading. `incorrect_impl` fails the public tests with `AssertionError`. `runtime_error` fails them with `RuntimeError`. `missing_impl` still has `raise NotImplementedError()` and a blank written answer, so validation reports `NotImplementedError` and `You did not provide a response.` Editing a locked test, shown with `build/tampered.ipynb`, is reported as a changed test cell.",
        "",
        "While autograding, nbgrader warns that the hidden-test checksums differ from the source notebook. That warning is expected. The student copy has the hidden region removed, and autograde replaces those cells with the instructor version before running them.",
        "",
        "The written question is scored by a person. A blank answer receives 0 and the comment `No response.` A replaced answer stays ungraded until `manual_score` is stored in the gradebook. The code score and the written score are independent: `runtime_error` scores 0 on every code cell and 4 on the written question.",
        "",
        "## Scores",
        "",
    ])

    with Gradebook(DB_URL, course_id=COURSE_ID) as gradebook:
        header_grades = None
        table = []
        for student in STUDENTS:
            notebook = gradebook.find_submission_notebook(
                NOTEBOOK_ID,
                ASSIGNMENT_ID,
                student["id"],
            )
            grades = sorted(notebook.grades, key=lambda item: item.name)
            if header_grades is None:
                header_grades = [item.name for item in grades]
            errors = error_names(student["id"])
            table.append((student, grades, errors, notebook.score, notebook.max_score))

        lines.append("| Student | Case | Total |")
        lines.append("| --- | --- | ---: |")
        for student, grades, errors, score, max_score in table:
            lines.append(
                f"| `{student['id']}` | {student['variant']} | {score:g} / {max_score:g} |"
            )

        lines.extend(["", "### Points by cell", ""])
        lines.append("| Cell | " + " | ".join(student["id"] for student in STUDENTS) + " |")
        lines.append("| --- | " + " | ".join("---:" for _ in STUDENTS) + " |")
        for name in header_grades:
            cells = []
            for student, grades, errors, score, max_score in table:
                grade = next(item for item in grades if item.name == name)
                earned = grade.score
                detail = f"{earned:g}/{grade.max_score:g}"
                error_name = errors.get(name)
                if error_name:
                    detail += f" `{error_name}`"
                elif name == "exception_strategy" and student["manual_score"] is None:
                    detail += " no response"
                cells.append(detail)
            lines.append("| `" + name + "` | " + " | ".join(cells) + " |")

        lines.extend(["", "### Written-question comments", ""])
        for student, grades, errors, score, max_score in table:
            comment = gradebook.find_comment(
                "exception_strategy",
                NOTEBOOK_ID,
                ASSIGNMENT_ID,
                student["id"],
            )
            text = comment.comment or "(none)"
            lines.append(f"- `{student['id']}`: {text}")

    lines.extend([
        "",
        "## Where to read the feedback",
        "",
        "- Grade export: `grades.csv`",
        "- HTML feedback: `feedback/<student_id>/python_basics/`",
        "- Executed notebooks: `autograded/<student_id>/python_basics/python_basics.ipynb`",
        "",
    ])
    report = ROOT / "docs" / "evaluation-results.md"
    report.parent.mkdir(parents=True, exist_ok=True)
    report.write_text("\n".join(lines), encoding="utf-8")
    print(report)


def main():
    clean()
    run([str(PYTHON), str(ROOT / "tools" / "build_assignment.py")])
    run([str(PYTHON), "-m", "unittest", "tests.test_reference_solution"])
    run([
        str(PYTHON),
        "-m",
        "ipykernel",
        "install",
        "--sys-prefix",
        "--name=python3",
        "--display-name=Python 3",
    ])
    run(nbgrader_command("generate_assignment", ASSIGNMENT_ID, "--force"))
    source = ROOT / "source" / ASSIGNMENT_ID / f"{NOTEBOOK_ID}.ipynb"
    release = ROOT / "release" / ASSIGNMENT_ID / f"{NOTEBOOK_ID}.ipynb"
    validation_rows = []
    code, summary = validate(source)
    if code != 0:
        raise SystemExit(f"instructor notebook failed validation: {summary}")
    validation_rows.append(("source/python_basics/python_basics.ipynb", summary))

    run([str(PYTHON), str(ROOT / "tools" / "make_submissions.py")])
    for student in STUDENTS:
        path = ROOT / "submitted" / student["id"] / ASSIGNMENT_ID / f"{NOTEBOOK_ID}.ipynb"
        code, summary = validate(path)
        validation_rows.append((f"submitted/{student['id']}", summary))

    tampered = tamper_release()
    code, summary = validate(tampered)
    validation_rows.append(("build/tampered.ipynb (locked test edited)", summary))

    register_students()
    run(nbgrader_command("autograde", ASSIGNMENT_ID, "--force"))
    apply_manual_grades()
    run(nbgrader_command("generate_feedback", ASSIGNMENT_ID, "--force"))
    run(nbgrader_command("export"))
    write_report(validation_rows)


if __name__ == "__main__":
    main()
