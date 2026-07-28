import json
from typing import Any

from flask import current_app
from openai import OpenAI


def generate_transfer_exercise(
    context: dict[str, Any]
) -> dict[str, str]:
    client = OpenAI()

    prompt = f"""
You are generating a short Python debugging practice exercise for a
novice learner.

The learner has already solved the source exercise described below.

Create one new exercise that tests the same debugging concept and
learning goal in a clearly different scenario.

Requirements:
- Use beginner-level Python.
- Keep approximately the same difficulty.
- Create a different scenario, title, function or class names, and values.
- Include exactly one intentional bug.
- The bug must relate to the supplied bug type and learning goal.
- The faulty code must be syntactically valid unless the source concept
  specifically concerns syntax.
- Do not copy the source exercise wording.
- Do not reveal the correction.
- Do not include test code.
- Do not include Markdown code fences.

Return only a valid JSON object with exactly these fields:
- title
- task_description
- expected_behaviour
- starter_code
- learning_focus

Source exercise context:
{json.dumps(context, indent=2)}
"""

    response = client.responses.create(
        model=current_app.config["OPENAI_MODEL"],
        input=prompt,
        max_output_tokens=700
    )

    generated = json.loads(response.output_text)

    required_fields = {
        "title",
        "task_description",
        "expected_behaviour",
        "starter_code",
        "learning_focus"
    }

    missing_fields = required_fields - generated.keys()

    if missing_fields:
        raise ValueError(
            "Generated exercise is missing fields: "
            + ", ".join(sorted(missing_fields))
        )

    for field in required_fields:
        value = generated[field]

        if not isinstance(value, str) or not value.strip():
            raise ValueError(
                f"Generated exercise field '{field}' is invalid"
            )

    return generated
