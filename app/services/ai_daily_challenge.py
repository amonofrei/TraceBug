import json
from typing import Any

from flask import current_app
from openai import OpenAI


def generate_daily_challenge(context: dict[str, Any]) -> dict[str, Any]:
    client = OpenAI()

    response_structure = {
        "title": "Challenge title",
        "description": "Learner-facing challenge description",
        "expected_behaviour": "What the corrected program should do",
        "starter_code": "Faulty Python program",
        "test_code": "Five to eight plain assert statements",
        "reference_solution": "Complete corrected program",
        "common_misconception": "Likely misunderstanding",
        "bug_explanation": "Explanation of the single root cause",
        "clue": "Broad clue that does not reveal the correction"
    }

    prompt = f"""
- You are generating a Daily Debugging Case for TraceBug, a Python
  debugging tutor for novice learners.

- Create one larger debugging challenge containing exactly one
  root-cause logic bug.

- The learner must trace a larger unfamiliar program and identify the
  single cause of several failing behaviours.

Requirements:
- Use the supplied challenge_focus as the required skill and classification for the challenge.
- Do not change or reinterpret its bug type, learning goal, target difficulty, or broader skill area.
- The focus is guidance for generation only.
- Do not refer to another exercise or describe the challenge as being based on another exercise.
- Create a new scenario, code structure, identifiers, and wording.
- Use between 20 and 40 non-empty lines of beginner-level Python.
- Include either two to four related functions or one small class.
- Include exactly one intentional root-cause logic bug.
- The starter code must be syntactically valid and executable.
- The single bug must cause at least three assertion cases to fail.
- Include between five and eight plain Python assert statements.
- Every top-level test statement must be an assert statement.
- Some tests may pass, but at least three must fail for the starter code.
- The reference solution must pass every assertion.
- The reference solution should differ from the starter only where
  needed to correct the root cause.
- Fixing the root cause must resolve all failing behaviours.
- Do not add multiple independent corrections.
- Use no input(), external packages, file access, network access,
  sleep, randomness, or nondeterministic behaviour.
- Do not reveal the correction in the description.
- Provide one broad clue that points to the relevant flow of data or
  logic without naming the exact faulty line or correction.
- The bug explanation and reference solution are internal and will only be shown
  after successful completion.
- starter_code and reference_solution must contain only the program.
- Place all tests exclusively in test_code.
- The test_code field must contain between five and eight top-level
  assert statements and nothing else.
- Do not include variable assignments, imports, function definitions,
  loops, comments, or setup statements in test_code.
- Inline all test inputs directly inside each assertion so that every
  assertion can run independently.
- Do not include assertions, test setup, or test calls in either field.
- Design at least three distinct assertions whose results are directly
  affected by the same root-cause bug.
- Before returning the JSON, verify that the starter code fails at
  least three assertions and that the reference solution passes all
  assertions.
- Do not include assertions that merely repeat the same input and
  expected result in slightly different forms.
- The reference solution must execute successfully and pass every
  assertion exactly as written.
- Do not include Markdown code fences.
- Return only valid JSON with exactly the required structure.

Required JSON structure:

{json.dumps(response_structure, indent=2)}

Daily challenge context:

{json.dumps(context, indent=2)}
"""

    response = client.responses.create(
        model=current_app.config["OPENAI_CHALLENGE_MODEL"],
        input=prompt,
        max_output_tokens=2500,
        store=False
    )

    raw_output = response.output_text.strip()

    if not raw_output:
        raise ValueError("The AI returned an empty daily challenge.")

    try:
        generated = json.loads(raw_output)
    except json.JSONDecodeError as error:
        raise ValueError("The AI did not return valid JSON.") from error

    if not isinstance(generated, dict):
        raise ValueError(
            "The generated daily challenge must be an object."
        )

    required_fields = set(response_structure)
    returned_fields = set(generated)

    missing_fields = required_fields - returned_fields
    unexpected_fields = returned_fields - required_fields

    if missing_fields:
        raise ValueError(
            "The generated daily challenge is missing: "
            + ", ".join(sorted(missing_fields))
        )

    if unexpected_fields:
        raise ValueError(
            "The generated daily challenge contains "
            "unexpected fields: "
            + ", ".join(sorted(unexpected_fields))
        )

    for field in required_fields:
        value = generated[field]

        if not isinstance(value, str) or not value.strip():
            raise ValueError(
                f"The daily challenge field '{field}' "
                "must contain text."
            )

    return generated
