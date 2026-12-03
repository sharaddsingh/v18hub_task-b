"""Assignment content for the nbgrader Python basics notebook.

The notebook builder, the reference tests, and the sample submissions all
read this module so the instructor solution and the tests stay in one place.
"""

ASSIGNMENT_ID = "python_basics"
NOTEBOOK_ID = "python_basics"
COURSE_ID = "python_basics_101"
PUBLIC_POINTS = 2
HIDDEN_POINTS = 2
MANUAL_POINTS = 4

EXERCISES = [
    {
        "id": "is_even",
        "section": "Python functions",
        "title": "Exercise 1. Even integers",
        "prompt": """\
Write `is_even(n)`.

- `n` is an `int`. It may be negative or zero.
- Return `True` when `n` is even, and `False` otherwise.
- Return a boolean. Do not print the result.
""",
        "signature": '''\
def is_even(n):
    """Return True if n is an even integer.

    n may be negative or zero.
    """
''',
        "solution": """\
    return n % 2 == 0
""",
        "public": """\
assert is_even(0) is True
assert is_even(2) is True
assert is_even(7) is False
""",
        "hidden": """\
assert is_even(-4) is True
assert is_even(-3) is False
assert is_even(1000000) is True
""",
    },
    {
        "id": "clamp",
        "section": "Python functions",
        "title": "Exercise 2. Clamp a number",
        "prompt": """\
Write `clamp(value, low, high)`.

- Assume `low <= high`.
- Return `low` when `value` is below `low`.
- Return `high` when `value` is above `high`.
- Otherwise return `value`.
- The bounds are inclusive. The function must work for `int` and `float`.
""",
        "signature": '''\
def clamp(value, low, high):
    """Return value limited to the inclusive range [low, high]."""
''',
        "solution": """\
    if value < low:
        return low
    if value > high:
        return high
    return value
""",
        "public": """\
assert clamp(5, 0, 10) == 5
assert clamp(15, 0, 10) == 10
assert clamp(10, 0, 10) == 10
""",
        "hidden": """\
assert clamp(-1, 0, 10) == 0
assert clamp(0, 0, 0) == 0
assert clamp(2.5, 0.0, 2.0) == 2.0
assert clamp(-0.5, -1.0, 1.0) == -0.5
""",
    },
    {
        "id": "word_counts",
        "section": "Lists and dictionaries",
        "title": "Exercise 3. Word counts",
        "prompt": """\
Write `word_counts(words)`.

- `words` is a list of strings.
- Return a dictionary mapping each word to the number of times it appears.
- Matching is case-sensitive: `"Cat"` and `"cat"` are different keys.
- An empty list returns an empty dictionary.
""",
        "signature": '''\
def word_counts(words):
    """Return a dict of how many times each word appears."""
''',
        "solution": """\
    counts = {}
    for word in words:
        counts[word] = counts.get(word, 0) + 1
    return counts
""",
        "public": """\
assert word_counts(["cat", "dog", "cat"]) == {"cat": 2, "dog": 1}
assert word_counts(["a"]) == {"a": 1}
""",
        "hidden": """\
assert word_counts([]) == {}
assert word_counts(["Cat", "cat"]) == {"Cat": 1, "cat": 1}
assert word_counts(["a", "a", "a"]) == {"a": 3}
""",
    },
    {
        "id": "top_scorer",
        "section": "Lists and dictionaries",
        "title": "Exercise 4. Highest score",
        "prompt": """\
Write `top_scorer(scores)`.

- `scores` is a dictionary of name (`str`) to score (`int`).
- Return the name with the highest score.
- If two names share that score, return the name that comes first alphabetically.
- If `scores` is empty, raise `ValueError`.
""",
        "signature": '''\
def top_scorer(scores):
    """Return the name with the highest score.

    Ties are broken by alphabetical order.
    Raise ValueError when scores is empty.
    """
''',
        "solution": """\
    if not scores:
        raise ValueError("scores must not be empty")
    best_name = None
    for name, score in scores.items():
        if best_name is None or score > scores[best_name] or (
            score == scores[best_name] and name < best_name
        ):
            best_name = name
    return best_name
""",
        "public": """\
assert top_scorer({"Ann": 3, "Bo": 10, "Cy": 9}) == "Bo"
assert top_scorer({"Sam": 4}) == "Sam"
""",
        "hidden": """\
assert top_scorer({"Zoe": 5, "Amy": 5, "Max": 4}) == "Amy"
assert top_scorer({"bob": 1, "ann": 1}) == "ann"
try:
    top_scorer({})
except ValueError:
    pass
else:
    raise AssertionError("empty scores must raise ValueError")
""",
    },
    {
        "id": "fizzbuzz",
        "section": "Loops and conditional statements",
        "title": "Exercise 5. FizzBuzz",
        "prompt": """\
Write `fizzbuzz(n)`.

- Return a list of strings for the integers `1` through `n`, inclusive.
- A multiple of both 3 and 5 is `"FizzBuzz"`.
- A multiple of 3 is `"Fizz"`.
- A multiple of 5 is `"Buzz"`.
- Every other number is its decimal representation, for example `"1"`.
- If `n` is less than 1, return an empty list.
- Use a loop.
""",
        "signature": '''\
def fizzbuzz(n):
    """Return FizzBuzz labels for 1 through n inclusive."""
''',
        "solution": """\
    if n < 1:
        return []
    result = []
    for i in range(1, n + 1):
        if i % 15 == 0:
            result.append("FizzBuzz")
        elif i % 3 == 0:
            result.append("Fizz")
        elif i % 5 == 0:
            result.append("Buzz")
        else:
            result.append(str(i))
    return result
""",
        "public": """\
assert fizzbuzz(5) == ["1", "2", "Fizz", "4", "Buzz"]
assert fizzbuzz(1) == ["1"]
""",
        "hidden": """\
assert fizzbuzz(0) == []
assert fizzbuzz(-3) == []
assert fizzbuzz(15)[-1] == "FizzBuzz"
assert fizzbuzz(15)[2] == "Fizz"
assert fizzbuzz(15)[4] == "Buzz"
""",
    },
    {
        "id": "sum_positives",
        "section": "Loops and conditional statements",
        "title": "Exercise 6. Sum of positive numbers",
        "prompt": """\
Write `sum_positives(nums)`.

- `nums` is a list of numbers.
- Return the sum of the values that are strictly greater than 0.
- Ignore 0 and negative values.
- An empty list returns 0.
- Use a `for` or `while` loop.
""",
        "signature": '''\
def sum_positives(nums):
    """Return the sum of values in nums that are strictly greater than 0."""
''',
        "solution": """\
    total = 0
    for num in nums:
        if num > 0:
            total = total + num
    return total
""",
        "public": """\
assert sum_positives([1, -2, 3, 4]) == 8
assert sum_positives([5]) == 5
""",
        "hidden": """\
assert sum_positives([]) == 0
assert sum_positives([0, -5, -1]) == 0
assert sum_positives([0, 2, 0]) == 2
""",
    },
    {
        "id": "safe_divide",
        "section": "Exception handling",
        "title": "Exercise 7. Safe division",
        "prompt": """\
Write `safe_divide(a, b)`.

- If `a` and `b` are both `int` or `float` (but not `bool`), return `a / b` as a `float`.
- If `b` is 0, raise `ValueError`. Do not let `ZeroDivisionError` escape.
- If either argument is a `bool`, or is not an `int` or `float`, raise `TypeError`.
""",
        "signature": '''\
def safe_divide(a, b):
    """Return a / b as a float.

    Raise ValueError when b is 0.
    Raise TypeError when an argument is a bool or is not an int or float.
    """
''',
        "solution": """\
    if (
        isinstance(a, bool)
        or isinstance(b, bool)
        or not isinstance(a, (int, float))
        or not isinstance(b, (int, float))
    ):
        raise TypeError("a and b must be int or float, not bool")
    if b == 0:
        raise ValueError("cannot divide by zero")
    return float(a) / float(b)
""",
        "public": """\
assert safe_divide(5, 2) == 2.5
assert safe_divide(4, 4) == 1.0
assert isinstance(safe_divide(1, 2), float)
""",
        "hidden": """\
try:
    safe_divide(1, 0)
except ValueError:
    pass
else:
    raise AssertionError("b == 0 must raise ValueError")

try:
    safe_divide(1, 0)
except ZeroDivisionError:
    raise AssertionError("ZeroDivisionError must not escape")
except ValueError:
    pass

try:
    safe_divide(True, 1)
except TypeError:
    pass
else:
    raise AssertionError("bool must raise TypeError")

try:
    safe_divide("4", 2)
except TypeError:
    pass
else:
    raise AssertionError("non-numeric input must raise TypeError")

assert safe_divide(-6, 2) == -3.0
""",
    },
    {
        "id": "parse_positive_int",
        "section": "Exception handling",
        "title": "Exercise 8. Parse a positive integer",
        "prompt": """\
Write `parse_positive_int(text)`.

- If `text` is not a `str`, raise `TypeError`.
- Strip leading and trailing whitespace.
- If the remaining text is made only of digits and the integer value is at least 1, return that `int`.
- A leading `+` or `-` is invalid.
- `"0"`, `"2.0"`, `"abc"`, and blank text raise `ValueError`.
""",
        "signature": '''\
def parse_positive_int(text):
    """Parse text as an integer greater than or equal to 1.

    Raise TypeError if text is not a str.
    Raise ValueError if text is not a positive integer.
    """
''',
        "solution": """\
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    stripped = text.strip()
    if not stripped.isdigit():
        raise ValueError("not a positive integer")
    value = int(stripped)
    if value < 1:
        raise ValueError("not a positive integer")
    return value
""",
        "public": """\
assert parse_positive_int("12") == 12
assert parse_positive_int("  3  ") == 3
assert parse_positive_int("1") == 1
""",
        "hidden": """\
for bad in ("0", "-2", "2.0", "abc", "", "  ", "+4"):
    try:
        parse_positive_int(bad)
    except ValueError:
        pass
    else:
        raise AssertionError(repr(bad) + " must raise ValueError")

try:
    parse_positive_int(8)
except TypeError:
    pass
else:
    raise AssertionError("a non-string must raise TypeError")
""",
    },
]

# Bodies only. None means "use the instructor solution".
# The missing submission does not replace the generated stub.
VARIANTS = {
    "correct": None,
    "incorrect": {
        "is_even": "    return n % 2 == 1\n",
        "clamp": "    return value\n",
        "word_counts": """\
    counts = {}
    for word in words:
        counts[word] = 1
    return counts
""",
        "top_scorer": "    return min(scores, key=scores.get)\n",
        "fizzbuzz": "    return [str(i) for i in range(1, n + 1)]\n",
        "sum_positives": """\
    total = 0
    for num in nums:
        total = total + num
    return total
""",
        "safe_divide": "    return 0\n",
        "parse_positive_int": "    return len(text)\n",
    },
    "runtime": {
        "is_even": '    raise RuntimeError("runtime failure in is_even")\n',
        "clamp": '    raise RuntimeError("runtime failure in clamp")\n',
        "word_counts": '    raise RuntimeError("runtime failure in word_counts")\n',
        "top_scorer": '    raise RuntimeError("runtime failure in top_scorer")\n',
        "fizzbuzz": '    raise RuntimeError("runtime failure in fizzbuzz")\n',
        "sum_positives": '    raise RuntimeError("runtime failure in sum_positives")\n',
        "safe_divide": '    raise RuntimeError("runtime failure in safe_divide")\n',
        "parse_positive_int": '    raise RuntimeError("runtime failure in parse_positive_int")\n',
    },
    "edge": {
        "is_even": """\
    if n < 0:
        return False
    return n % 2 == 0
""",
        "clamp": """\
    if value > high:
        return high
    return value
""",
        "word_counts": """\
    if len(words) == 0:
        return None
    counts = {}
    for word in words:
        counts[word] = counts.get(word, 0) + 1
    return counts
""",
        "top_scorer": "    return max(scores, key=scores.get)\n",
        "fizzbuzz": """\
    if n < 1:
        return None
    result = []
    for i in range(1, n + 1):
        if i % 15 == 0:
            result.append("FizzBuzz")
        elif i % 3 == 0:
            result.append("Fizz")
        elif i % 5 == 0:
            result.append("Buzz")
        else:
            result.append(str(i))
    return result
""",
        "sum_positives": """\
    total = 0
    for num in nums:
        if num > 0:
            total = total + num
    if total == 0:
        return None
    return total
""",
        "safe_divide": """\
    if b == 0:
        return None
    return float(a) / float(b)
""",
        "parse_positive_int": """\
    if not isinstance(text, str):
        return int(text)
    return int(text.strip())
""",
    },
}

MANUAL_PROMPTS = """\
## Written question (graded by a person)

In two to four sentences, explain when a function should catch an exception and when it should let that exception propagate to the caller. Use `safe_divide` or `parse_positive_int` as an example.

This cell is not autograded. A grader reads your answer and assigns the points.
"""

MANUAL_SOLUTION = """\
A function should catch an exception when it can translate a low-level failure into the error its caller was promised. `safe_divide` should catch division by zero and raise `ValueError` instead of leaking `ZeroDivisionError`. It should let an exception propagate when the caller is the right place to decide how to recover, or when the failure is outside the function's contract.
"""

STUDENTS = [
    {
        "id": "correct_impl",
        "first_name": "Correct",
        "last_name": "Implementation",
        "variant": "correct",
        "essay": (
            "A function should catch an exception when it can translate a low-level "
            "failure into the error the caller was promised. safe_divide should catch "
            "division by zero and raise ValueError instead of leaking ZeroDivisionError. "
            "It should let an exception propagate when the caller has the context to "
            "decide how to recover, or when the failure is outside the function's contract."
        ),
        "manual_score": 4,
        "manual_comment": "Clear distinction, with safe_divide as the example.",
    },
    {
        "id": "incorrect_impl",
        "first_name": "Incorrect",
        "last_name": "Implementation",
        "variant": "incorrect",
        "essay": (
            "Exceptions are slow, so they should be avoided. I check every value with "
            "if statements and I never use try or raise."
        ),
        "manual_score": 1,
        "manual_comment": "The answer is about avoiding exceptions. It does not explain catching versus propagating.",
    },
    {
        "id": "missing_impl",
        "first_name": "Missing",
        "last_name": "Implementation",
        "variant": "missing",
        "essay": None,
        "manual_score": None,
        "manual_comment": None,
    },
    {
        "id": "runtime_error",
        "first_name": "Runtime",
        "last_name": "Error",
        "variant": "runtime",
        "essay": (
            "Catch an exception when the function can handle it or replace it with a "
            "clearer error. safe_divide should turn a zero divisor into ValueError. "
            "Let the exception propagate when the caller has the context to recover, "
            "for example the code that shows parse_positive_int failures to a user."
        ),
        "manual_score": 4,
        "manual_comment": "The written answer is fine. The code cells failed on their own.",
    },
    {
        "id": "edge_cases",
        "first_name": "Edge",
        "last_name": "Cases",
        "variant": "edge",
        "essay": (
            "Use try and except when something might fail, such as division. "
            "I am not sure when the caller should see the original exception."
        ),
        "manual_score": 2,
        "manual_comment": "Mentions catching an error, but not when the function should let it propagate.",
    },
]


def instructor_answer(exercise):
    """Code cell source stored in the instructor notebook."""
    return (
        exercise["signature"].rstrip()
        + "\n    ### BEGIN SOLUTION\n"
        + exercise["solution"].rstrip()
        + "\n    ### END SOLUTION\n"
    )


def solved_answer(exercise, body):
    """Code cell source for a submission that replaced the stub."""
    return exercise["signature"].rstrip() + "\n" + body.rstrip() + "\n"


def exercise_by_id(exercise_id):
    for exercise in EXERCISES:
        if exercise["id"] == exercise_id:
            return exercise
    raise KeyError(exercise_id)
