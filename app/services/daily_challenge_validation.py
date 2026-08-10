import ast
from typing import Any

from app.services.code_execution import test_solution

MIN_ASSERTIONS = 5
MAX_ASSERTIONS = 8
MIN_FAILING_ASSERTIONS = 3


def _extract_assertions(test_code: str) -> list[str]:
    try:
        tree = ast.parse(test_code)
    except SyntaxError as error:
        raise ValueError("The generated challenge tests are invalid Python.") from error

    if not all(isinstance(statement, ast.Assert)
               for statement in tree.body
    ):
        raise ValueError("Challenge test must contain only assert statements.")

    if not (
        MIN_ASSERTIONS
        <= len(tree.body)
        <= MAX_ASSERTIONS
    ):
        raise ValueError(
            "The challenge must contain between "
            "five and eight assertions."
        )

    return [
        ast.unparse(statement)
        for statement in tree.body
    ]


def validate_daily_challenge(generated: dict[str, Any]) -> None:
    assertions = _extract_assertions(generated["test_code"])

    failing_assertions = 0

    for assertion in assertions:
        starter_result = test_solution(
            code=generated["starter_code"],
            test_code=assertion,
            starter_code=generated["starter_code"]
        )

        reference_result = test_solution(
            code=generated["reference_solution"],
            test_code=assertion,
            starter_code=generated["starter_code"]
        )

        if reference_result.status != "success":
            error_details = " ".join(
                part
                for part in (
                    reference_result.error_type,
                    reference_result.error_message
                )
                if part
            )
            raise ValueError(
                "The reference solution failed this assertion: "
                f"{assertion}. "
                f"Status: {reference_result.status}. "
                f"{error_details or 'No execution details were returned.'}"
            )

        if starter_result.status == "incorrect_solution":
            failing_assertions += 1

        elif starter_result.status == "success":
            continue

        else:
            # include the rejected assertion and execution error in the log
            error_details = " ".join(
                part
                for part in (
                    starter_result.error_type,
                    starter_result.error_message
                )
                if part
            )

            raise ValueError(
                "The starter program produced "
                f"{starter_result.status} for this test: "
                f"{assertion}. "
                f"{error_details or 'No execution details were returned.'}"
            )

    if failing_assertions < MIN_FAILING_ASSERTIONS:
        raise ValueError(
            "The challenge root cause did not affect enough "
            "tested behaviours."
        )

    combined_starter_result = test_solution(
        code=generated["starter_code"],
        test_code=generated["test_code"],
        starter_code=generated["starter_code"]
    )

    if combined_starter_result.status != "incorrect_solution":
        raise ValueError(
            "The challenge starter program did not fail "
            "the combined tests."
        )

    combined_reference_result = test_solution(
        code=generated["reference_solution"],
        test_code=generated["test_code"],
        starter_code=generated["starter_code"]
    )

    if combined_reference_result.status != "success":
        raise ValueError(
            "The challenge reference solution did not pass "
            "the combined tests."
        )
