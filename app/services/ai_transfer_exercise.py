import json
from typing import Any

from flask import current_app
from openai import OpenAI


def generate_transfer_exercise(
    context: dict[str, Any]
) -> dict[str, Any]:
    client = OpenAI()

    response_structure = {
        "title": "Exercise title",
        "description": "Learner-facing task description",
        "expected_behaviour": (
            "What the corrected code should do"
        ),
        "starter_code": "Faulty Python code",
        "test_code": "Plain Python assert statements",
        "reference_solution": "A correct version of the code",
        "difficulty": "Easy, Medium, or Hard",
        "bug_type": "The debugging concept being practised",
        "learning_goal": (
            "What the learner should understand"
        ),
        "common_misconception": (
            "A likely misunderstanding"
        ),
        "bug_explanation": "Why the bug occurs",
        "hints": [
            {
                "level": 1,
                "content": "Broad conceptual guidance"
            },
            {
                "level": 2,
                "content": "More focused guidance"
            },
            {
                "level": 3,
                "content": (
                    "Specific guidance without giving "
                    "the full solution"
                )
            }
        ]
    }

    prompt = f"""
You are generating a short Python debugging practice exercise for a
novice learner.

The learner has already solved the source exercise described below.

Create one new exercise that tests the same debugging concept and
learning goal in a clearly different scenario.

Requirements:
- Use beginner-level Python.
- Keep approximately the same difficulty as the source exercise.
- Preserve the same underlying bug type, learning goal, and common
  misconception as the source exercise.
- Create a genuinely different debugging task rather than a renamed
  version of the source exercise.
- Changing only the scenario, identifiers, function name, or literal
  values is not sufficient.
- The generated starter code must differ from the source starter code
  in at least two meaningful ways, chosen from:
  - function signature or input structure;
  - return value or output representation;
  - control-flow structure;
  - number or arrangement of conditions;
  - use of a collection or other data representation;
  - surrounding logic in which the bug appears.
- Keep the same category of bug, but place that bug within a different
  code structure or decision-making context.
- Do not reproduce the same sequence of statements and operators with
  only renamed identifiers or changed values.
- For a boundary-condition exercise, vary how the boundary is expressed.
  It may appear within a range, multiple branches, a combined condition,
  or a category decision. Do not simply replace one threshold and
  variable name with another.
- Include exactly one intentional bug.
- The bug must relate to the supplied bug type and learning goal.
- The faulty starter code must be syntactically valid unless the source concept
  specifically concerns syntax.
- The starter code must fail at least one generated assertion.
- The reference solution must pass every generated assertion.
- The starter code and reference solution must use the same function
  name and parameters.
- The test code must use plain Python assert statements.
- Do not use input(), external packages, file access, network access,
  sleep, or nondeterministic behaviour.
- Do not copy the source exercise wording.
- Do not include Markdown code fences.
- Do not reveal the correction in the learner-facing description or
  graduated hints.
- The reference_solution is used internally for validation and must
  contain the complete corrected code.
- Hint 1 must give broad conceptual guidance.
- Hint 2 must direct attention towards the relevant logic.
- Hint 3 must give more specific guidance without providing the complete
  corrected solution.
- Replace every example value in the required structure with actual
  exercise content. Do not return the placeholder text.
- Before returning the result, compare the generated starter code with
  the source starter code. If the exercise could be converted back into
  the source exercise by only renaming identifiers or changing literal
  values, redesign it before returning the JSON.

Return only a valid JSON object with exactly this structure:

{json.dumps(response_structure, indent=2)}

Source exercise context:

{json.dumps(context, indent=2)}
"""

    response = client.responses.create(
        model=current_app.config["OPENAI_TRANSFER_MODEL"],
        input=prompt,
        max_output_tokens=1500
    )

    try:
        generated = json.loads(response.output_text)
    except (json.JSONDecodeError, TypeError) as error:
        raise ValueError(
            "The generated transfer exercise was not valid JSON."
        ) from error

    if not isinstance(generated, dict):
        raise ValueError(
            "The generated transfer exercise must be a JSON object."
        )

    required_fields = {
        "title",
        "description",
        "expected_behaviour",
        "starter_code",
        "test_code",
        "reference_solution",
        "difficulty",
        "bug_type",
        "learning_goal",
        "common_misconception",
        "bug_explanation",
        "hints"
    }

    generated_fields = set(generated.keys())

    missing_fields = required_fields - generated_fields

    if missing_fields:
        raise ValueError(
            "Generated exercise is missing fields: "
            + ", ".join(sorted(missing_fields))
        )

    unexpected_fields = generated_fields - required_fields

    if unexpected_fields:
        raise ValueError(
            "Generated exercise contains unexpected fields: "
            + ", ".join(sorted(unexpected_fields))
        )

    # validate text fields - all fields except hints must contain non-empty strings
    text_fields = required_fields - {"hints"}

    for field in text_fields:
        value = generated[field]

        if not isinstance(value, str) or not value.strip():
            raise ValueError(
                f"Generated exercise field '{field}' is invalid."
            )

    if generated["difficulty"] not in {
        "Easy",
        "Medium",
        "Hard"
    }:
        raise ValueError(
            "Generated exercise difficulty must be "
            "Easy, Medium, or Hard."
        )

    # validate hints
    hints = generated["hints"]

    if not isinstance(hints, list) or len(hints) != 3:
        raise ValueError(
            "Generated exercise must contain exactly three hints."
        )

    hint_levels: set[int] = set()

    for hint in hints:
        if not isinstance(hint, dict):
            raise ValueError(
                "Each generated hint must be an object."
            )

        expected_hint_fields = {
            "level",
            "content"
        }

        if set(hint.keys()) != expected_hint_fields:
            raise ValueError(
                "Each hint must contain only level and content."
            )

        level = hint.get("level")
        content = hint.get("content")

        if level not in {1, 2, 3}:
            raise ValueError(
                "Each hint level must be 1, 2, or 3."
            )

        if not isinstance(content, str) or not content.strip():
            raise ValueError(
                f"Generated hint level {level} has invalid content."
            )

        hint_levels.add(level)

    if hint_levels != {1, 2, 3}:
        raise ValueError(
            "Generated hints must contain levels 1, 2, and 3."
        )

    return generated
