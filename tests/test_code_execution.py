from textwrap import dedent

from app.services.code_execution import run_code, test_solution as execute_solution


def test_run_code_captures_standard_output():
    result = run_code('print("Hello from TraceBug")')

    assert result.status == "success"
    assert result.stdout.strip() == "Hello from TraceBug"


def test_run_code_succeeds_without_output():
    result = run_code("number = 5 + 3")

    assert result.status == "success"
    assert result.stdout == ""


def test_run_code_succeeds_when_function_returns_without_printing():
    code = dedent(
        """
        def multiply(first, second):
            return first * second
        
        multiply(4, 5)
        """
    )

    result = run_code(code)

    assert result.status == "success"
    assert result.stdout == ""


def test_run_code_reports_syntax_error():
    result = run_code("if True print('Hello')")

    assert result.status == "learner_error"
    assert result.error_type == "SyntaxError"
    assert result.error_line == 1
    assert result.error_message is not None
    assert "<learner_code>" not in result.error_message


def test_run_code_reports_runtime_error():
    result = run_code("result = 10 / 0")

    assert result.status == "learner_error"
    assert result.error_type == "ZeroDivisionError"


def test_run_code_preserves_output_before_runtime_error():
    code = dedent(
        """
        print("Starting")
        result = 10 / 0
        """
    )

    result = run_code(code)

    assert result.status == "learner_error"
    assert result.error_type == "ZeroDivisionError"
    assert result.stdout.strip() == "Starting"


def test_run_code_rejects_input():
    result = run_code('name = input("Enter your name: ")')

    assert result.status == "input_not_supported"


def test_correct_solution_passes_assertion_tests():
    starter_code = dedent(
        """
        def add_numbers(first, second):
            return first - second
        """
    )

    submitted_code = dedent(
        """
        def add_numbers(first, second):
            return first + second
        """
    )

    test_code = dedent(
        """
        assert add_numbers(2, 3) == 5
        assert add_numbers(-1, 1) == 0
        """
    )

    result = execute_solution(code=submitted_code, test_code=test_code, starter_code=starter_code)

    assert result.status == "success"


def test_incorrect_solution_fails_assertion_tests():
    starter_code = dedent(
        """
        def add_numbers(first, second):
            return first - second
        """
    )

    submitted_code = dedent(
        """
        def add_numbers(first, second):
            return first - second
        """
    )

    test_code = dedent(
        """
        assert add_numbers(2, 3) == 5
        assert add_numbers(-1, 1) == 0
        """
    )

    result = execute_solution(code=submitted_code, test_code=test_code, starter_code=starter_code)

    assert result.status == "incorrect_solution"


# the following 2 tests are particularly important
# since, together, they verify that TraceBug distinguishes
# learner_error from stored test_error
def test_solution_reports_learner_code_error():
    starter_code = dedent(
        """
        def calculate_total(numbers):
            return sum(numbers)
        """
    )

    submitted_code = dedent(
        """
        def calculate_total(numbers):
            return sum(numbers)
        
        calculate_total(None)
        """
    )

    test_code = dedent(
        """
        assert calculate_total([1, 2, 3]) == 6
        """
    )

    result = execute_solution(code=submitted_code, test_code=test_code, starter_code=starter_code)

    assert result.status == "learner_error"
    assert result.error_type == "TypeError"


def test_solution_reports_test_definition_error():
    starter_code = dedent(
        """
        def add_numbers(first, second):
            return first - second
        """
    )

    submitted_code = dedent(
        """
        def add_numbers(first, second):
            return first + second
        """
    )

    test_code = dedent(
        """
        assert add_numbers(2, 3) == 5
        missing_test_function()
        """
    )

    result = execute_solution(code=submitted_code, test_code=test_code, starter_code=starter_code)

    assert result.status == "test_error"
    assert result.error_type == "NameError"


def test_solution_reports_missing_learner_function():
    starter_code = dedent(
        """
        def add_numbers(first, second):
            return first - second
        """
    )

    submitted_code = "number = 5"

    test_code = dedent(
        """
        assert add_numbers(2, 3) == 5
        """
    )

    result = execute_solution(code=submitted_code, test_code=test_code, starter_code=starter_code)

    assert result.status == "learner_error"
    assert result.error_type == "NameError"


def test_solution_reports_error_inside_learner_function():
    starter_code = dedent(
        """
        def divide_number(value):
            return 10 / value
        """
    )

    submitted_code = dedent(
        """
        def divide_number(value):
            return 10 / value
        """
    )

    test_code = dedent(
        """
        assert divide_number(0) == 0
        """
    )

    result = execute_solution(code=submitted_code, test_code=test_code, starter_code=starter_code)

    assert result.status == "learner_error"
    assert result.error_type == "ZeroDivisionError"


def test_run_code_stops_infinite_loop():
    code = dedent(
        """
        while True:
            pass
        """
    )

    result = run_code(code)

    assert result.status == "timeout"


def test_solution_stops_infinite_loop():
    submitted_code = dedent(
        """
        while True:
            pass
        """
    )

    test_code = "assert True"

    result = execute_solution(code=submitted_code, test_code=test_code, starter_code=submitted_code)

    assert result.status == "timeout"


def test_run_code_limits_excessive_output():
    result = run_code('print("x" * 1000000)')

    assert result.status == "output_limit"


def test_solution_limits_excessive_output():
    submitted_code = "print('x' * 1000000)"

    test_code = "assert True"

    result = execute_solution(code=submitted_code, test_code=test_code, starter_code=submitted_code)

    assert result.status == "output_limit"



# to run the file
# python -m pytest tests/test_code_execution.py -v

# to run specific test
# python -m pytest tests/test_code_execution.py::test_run_code_reports_syntax_error -v

# to run everything
# python -m pytest tests/ -v