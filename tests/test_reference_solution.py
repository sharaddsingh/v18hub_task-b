"""Run the public and hidden checks against the instructor solution.

These checks are independent of nbgrader. They confirm the reference
implementation before the student notebook is generated.
"""

import unittest

from tools.spec import EXERCISES, instructor_answer


class ReferenceSolutionTests(unittest.TestCase):
    def test_instructor_solution_passes_public_and_hidden_checks(self):
        namespace = {}
        for exercise in EXERCISES:
            exec(instructor_answer(exercise), namespace)
            exec(exercise["public"], namespace)
            exec(exercise["hidden"], namespace)


if __name__ == "__main__":
    unittest.main()
