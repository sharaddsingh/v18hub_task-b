# Evaluation results

These results were produced by `tools/run_evaluation.py` with nbgrader 0.9.6.

## Validation

| Notebook | Result |
| --- | --- |
| `source/python_basics/python_basics.ipynb` | passed |
| `submitted/correct_impl` | passed |
| `submitted/incorrect_impl` | failed on 8 cell(s) with AssertionError |
| `submitted/missing_impl` | failed on 9 cell(s) with NotImplementedError; written answer blank |
| `submitted/runtime_error` | failed on 8 cell(s) with RuntimeError |
| `submitted/edge_cases` | passed |
| `build/tampered.ipynb (locked test edited)` | failed: a locked test cell was edited |

Student-facing validation runs the public tests only. Hidden tests are not in the student notebook. `nbgrader autograde` puts the instructor copies of the locked cells back, including the hidden tests, before it executes the notebook.

`edge_cases` passes validation and then loses every hidden-test cell during grading. `incorrect_impl` fails the public tests with `AssertionError`. `runtime_error` fails them with `RuntimeError`. `missing_impl` still has `raise NotImplementedError()` and a blank written answer, so validation reports `NotImplementedError` and `You did not provide a response.` Editing a locked test, shown with `build/tampered.ipynb`, is reported as a changed test cell.

While autograding, nbgrader warns that the hidden-test checksums differ from the source notebook. That warning is expected. The student copy has the hidden region removed, and autograde replaces those cells with the instructor version before running them.

The written question is scored by a person. A blank answer receives 0 and the comment `No response.` A replaced answer stays ungraded until `manual_score` is stored in the gradebook. The code score and the written score are independent: `runtime_error` scores 0 on every code cell and 4 on the written question.

## Scores

| Student | Case | Total |
| --- | --- | ---: |
| `correct_impl` | correct | 36 / 36 |
| `incorrect_impl` | incorrect | 1 / 36 |
| `missing_impl` | missing | 0 / 36 |
| `runtime_error` | runtime | 4 / 36 |
| `edge_cases` | edge | 18 / 36 |

### Points by cell

| Cell | correct_impl | incorrect_impl | missing_impl | runtime_error | edge_cases |
| --- | ---: | ---: | ---: | ---: | ---: |
| `clamp_hidden` | 2/2 | 0/2 `AssertionError` | 0/2 `NotImplementedError` | 0/2 `RuntimeError` | 0/2 `AssertionError` |
| `clamp_public` | 2/2 | 0/2 `AssertionError` | 0/2 `NotImplementedError` | 0/2 `RuntimeError` | 2/2 |
| `exception_strategy` | 4/4 | 1/4 | 0/4 no response | 4/4 | 2/4 |
| `fizzbuzz_hidden` | 2/2 | 0/2 `AssertionError` | 0/2 `NotImplementedError` | 0/2 `RuntimeError` | 0/2 `AssertionError` |
| `fizzbuzz_public` | 2/2 | 0/2 `AssertionError` | 0/2 `NotImplementedError` | 0/2 `RuntimeError` | 2/2 |
| `is_even_hidden` | 2/2 | 0/2 `AssertionError` | 0/2 `NotImplementedError` | 0/2 `RuntimeError` | 0/2 `AssertionError` |
| `is_even_public` | 2/2 | 0/2 `AssertionError` | 0/2 `NotImplementedError` | 0/2 `RuntimeError` | 2/2 |
| `parse_positive_int_hidden` | 2/2 | 0/2 `AssertionError` | 0/2 `NotImplementedError` | 0/2 `RuntimeError` | 0/2 `AssertionError` |
| `parse_positive_int_public` | 2/2 | 0/2 `AssertionError` | 0/2 `NotImplementedError` | 0/2 `RuntimeError` | 2/2 |
| `safe_divide_hidden` | 2/2 | 0/2 `AssertionError` | 0/2 `NotImplementedError` | 0/2 `RuntimeError` | 0/2 `AssertionError` |
| `safe_divide_public` | 2/2 | 0/2 `AssertionError` | 0/2 `NotImplementedError` | 0/2 `RuntimeError` | 2/2 |
| `sum_positives_hidden` | 2/2 | 0/2 `AssertionError` | 0/2 `NotImplementedError` | 0/2 `RuntimeError` | 0/2 `AssertionError` |
| `sum_positives_public` | 2/2 | 0/2 `AssertionError` | 0/2 `NotImplementedError` | 0/2 `RuntimeError` | 2/2 |
| `top_scorer_hidden` | 2/2 | 0/2 `AssertionError` | 0/2 `NotImplementedError` | 0/2 `RuntimeError` | 0/2 `AssertionError` |
| `top_scorer_public` | 2/2 | 0/2 `AssertionError` | 0/2 `NotImplementedError` | 0/2 `RuntimeError` | 2/2 |
| `word_counts_hidden` | 2/2 | 0/2 `AssertionError` | 0/2 `NotImplementedError` | 0/2 `RuntimeError` | 0/2 `AssertionError` |
| `word_counts_public` | 2/2 | 0/2 `AssertionError` | 0/2 `NotImplementedError` | 0/2 `RuntimeError` | 2/2 |

### Written-question comments

- `correct_impl`: Clear distinction, with safe_divide as the example.
- `incorrect_impl`: The answer is about avoiding exceptions. It does not explain catching versus propagating.
- `missing_impl`: No response.
- `runtime_error`: The written answer is fine. The code cells failed on their own.
- `edge_cases`: Mentions catching an error, but not when the function should let it propagate.

## Where to read the feedback

- Grade export: `grades.csv`
- HTML feedback: `feedback/<student_id>/python_basics/`
- Executed notebooks: `autograded/<student_id>/python_basics/python_basics.ipynb`
