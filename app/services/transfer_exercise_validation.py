"""
Validate generated transfer exercises before they are stored.

The starter code must fail its generated tests, while the internal
reference solution must pass them.
"""

from typing import Any

from app.services.code_execution import test_solution


ACCEPTABLE_STARTER_RESULTS = {
    "incorrect_solution",
    "learner_error"
}

def validate_transfer_exercise(
        generated: dict[str, Any]
) -> None:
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

    if starter_result.status not in ACCEPTABLE_STARTER_RESULTS:
        raise ValueError(
            "The generated starter code did not "
            "produce the intended failure."
        )

    if reference_result.status != "success":
        raise ValueError(
            "The generated reference solution "
            "did not pass its tests."
        )