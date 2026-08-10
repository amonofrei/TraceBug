"""
Validate generated transfer exercises before they are stored.

The starter code must fail its generated tests, while the internal
reference solution must pass them.
"""

import ast

from typing import Any

from app.services.code_execution import test_solution


def validate_transfer_exercise(generated: dict[str, Any], context: dict[str, Any]) -> None:
    starter_result = test_solution(
        code=generated["starter_code"],
        test_code=generated["test_code"],
        starter_code=generated["starter_code"]
    )

    reference_result = test_solution(
        code=generated["reference_solution"],
        test_code=generated["test_code"],
        starter_code=generated["starter_code"]
    )

    # a generated starter may fail its tests logically or may produce
    # an intentional learner-facing runtime error
    if starter_result.status not in {
        "incorrect_solution",
        "learner_error"
    }:
        raise ValueError(
           "The generated starter code did not "
            "produce an appropriate learner-facing failure."
        )

    # only allow a syntax error when the source exercise
    # itself intentionally contains invalid syntax
    if starter_result.status == "learner_error" and starter_result.error_type == "SyntaxError":
        try:
            ast.parse(context["starter_code"])
        except SyntaxError:
            pass
        else:
            raise ValueError(
                "The generated transfer exercise introduced "
                "an unexpected syntax error."
            )

    if reference_result.status != "success":
        raise ValueError(
            "The generated reference solution "
            "did not pass its tests."
        )
