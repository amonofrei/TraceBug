from app.services.code_execution import run_code, test_solution as execute_solution_tests


def test_run_code_captures_standard_output():
    result = run_code('print("Hello from CodeGuide")')

    assert result.status == "success"
    assert result.stdout.strip() == "Hello from CodeGuide"


def test_run_code_succeeds_without_output():
    result = run_code("number = 5 + 3")

    assert result.status == "success"
    assert result.stdout == ""


def test_run_code_reports_syntax_error():
    result = run_code("if True print('Hello')")

    assert result.status == "learner_error"
    assert result.error_type == "SyntaxError"


def test_run_code_reports_runtime_error():
    result = run_code("result = 10 / 0")

    assert result.status == "learner_error"
    assert result.error_type == "ZeroDivisionError"


def test_run_code_rejects_input():
    result = run_code('name = input("Enter your name: ")')

    assert result.status == "input_not_supported"


def test_correct_solution_passes_assertion_tests():
    submitted_code = """
def add_numbers(first, second):
    return first + second
"""

    test_code = """
assert add_numbers(2, 3) == 5
assert add_numbers(-1, 1) == 0
"""

    result = execute_solution_tests(
        submitted_code,
        test_code,
    )

    assert result.status == "success"


def test_incorrect_solution_fails_assertion_tests():
    submitted_code = """
def add_numbers(first, second):
    return first - second
"""

    test_code = """
assert add_numbers(2, 3) == 5
assert add_numbers(-1, 1) == 0
"""

    result = execute_solution_tests(
        submitted_code,
        test_code,
    )

    assert result.status == "incorrect_solution"


def test_run_code_stops_infinite_loop():
    result = run_code(
        """
while True:
    pass
"""
    )

    assert result.status == "timeout"


def test_run_code_limits_excessive_output():
    result = run_code('print("x" * 10000)')

    assert result.status == "output_limit"


# to run the file
# python -m pytest tests/test_code_execution.py -v

# to run specific test
# python -m pytest tests/test_code_execution.py::test_run_code_reports_syntax_error -v
