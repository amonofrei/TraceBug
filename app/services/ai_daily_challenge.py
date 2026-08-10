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
You are generating a Daily Debugging Case for TraceBug,
a Python debugging tutor for novice learners.

GOAL

Create one larger beginner-level Python debugging challenge
containing exactly one root-cause logic bug.

The learner should need to trace how values or decisions flow
through a larger unfamiliar program and identify the single
underlying cause of several incorrect behaviours.


CHALLENGE FOCUS

- Use the supplied challenge_focus as the required skill and
classification for the challenge.
- Do not change or reinterpret its bug type, learning goal,
target difficulty, or broader skill area.
- Use the focus only as guidance for generation the new challenge.
- Do not mention challenge_focus or its classification in the
learner-facing text unless naturally required by the scenario.
- Do not describe the challenge as being based on another exercise.
- Do not copy a previous scenario, wording, identifiers, or
domain-specific terminology from the supplied context.


PROGRAM DESIGN

- Create a new scenario, code structure, identifiers, and wording.
- Keep all function, method, class, variable, parameter, status, role,
  category, and other identifier names consistent with the generated
  scenario.
- Do not reuse domain-specific identifiers or terminology from an
  unrelated scenario.
- Use between 20 and 40 non-empty lines of beginner-level Python.
- Include either two to four related functions or one small class.
- Choose the structure that best suits the challenge focus; do not
  introduce a class merely to increase complexity.
- Keep the program understandable to a novice learner while making it
  large enough to require tracing across multiple steps.
- Use no input(), external packages, file access, network access,
  sleep, randomness, or nondeterministic behaviour.


BUG REQUIREMENTS

- Include exactly one intentional root-cause logic bug.
- The intentional bug must be a logic or semantic error, not a syntax
  error, missing name, missing import, unsupported input operation, or
  unrelated runtime failure.
- The starter code must be syntactically valid and executable.
- The single root-cause bug must cause at least three distinct
  assertion cases to fail.
- Fixing that one root cause must resolve every failing behaviour.
- Do not include a second independent bug or require an unrelated
  correction.
- The reference solution must differ from the starter code only where
  necessary to correct the root cause.
- Do not make unrelated refactors, renamings, formatting changes, or
  stylistic improvements in the reference solution.


LEARNER-FACING INFORMATION

- The title, description, expected_behaviour, starter_code, and clue
  are learner-facing.
- The description should explain the scenario and task without
  revealing the faulty line or correction.
- The expected_behaviour must clearly describe what the corrected
  program should do.
- The expected_behaviour must give the learner enough information to
  determine every exact result required by the tests.
- If the tests expect specific categories, statuses, roles, labels,
  messages, or other string values, state the possible values and the
  conditions under which they should be produced.
- If exact formatting matters, such as capitalization, spacing,
  ordering, separators, or message structure, state it explicitly.
- Do not require the learner to guess an exact string, category,
  numeric value, or other expected result that is only revealed by
  the hidden tests or reference solution.
- Describe observable behaviour and conditions rather than telling the
  learner which line, operator, expression, or statement to change.
- The learner-facing information must be sufficient to solve the
  challenge without access to test_code, reference_solution,
  bug_explanation, or common_misconception.


CLUE

- Provide exactly one broad clue.
- The clue should direct attention towards the relevant flow of data,
  state, or decision-making without identifying the exact faulty line,
  operator, or correction.
- The clue should support further tracing rather than effectively
  giving the answer.
  
  
TEST CODE

- Include between five and eight top-level plain Python assert
  statements.
- Every top-level statement in test_code must be an assert statement.
- test_code must contain assertions only.
- Do not include imports, assignments, function definitions, class
  definitions, loops, comments, helper code, setup statements, or
  standalone test calls in test_code.
- Inline all test inputs directly inside the assertions so that each
  assertion can run independently.
- Every assertion must test behaviour exposed by starter_code.
- At least three distinct assertions must fail when run against the
  starter code because of the same root-cause bug.
- Assertions affected by the bug must exercise meaningfully different
  inputs, states, conditions, or control-flow cases.
- Do not create several assertions that merely repeat the same
  behaviour using superficially different values.
- Some assertions may pass against the starter code when this occurs
  naturally.
- Every expected result in test_code must be inferable from the
  learner-facing description, expected_behaviour, and starter_code.
- Do not test hidden requirements that were never communicated to the
  learner.


INTERNAL FIELDS

- common_misconception should briefly describe the likely conceptual
  misunderstanding behind the root-cause bug.
- bug_explanation should accurately explain why the single bug causes
  the observed incorrect behaviours.
- reference_solution must contain the complete corrected program.
- bug_explanation, common_misconception, and reference_solution are
  internal and must not be needed by the learner to infer the answer.
- starter_code and reference_solution must contain program code only.
- Do not include assertions, test setup, test calls, explanations, or
  Markdown code fences in starter_code or reference_solution.
- Place all assertions exclusively in test_code.


FINAL CONSISTENCY CHECK

Before returning the result, verify all of the following:

1. The challenge matches the supplied challenge_focus.
2. There is exactly one root-cause logic bug.
3. starter_code is valid executable Python.
4. starter_code fails at least three of the supplied assertions.
5. Every failing assertion is caused by the same root-cause bug.
6. reference_solution fixes only that root cause.
7. reference_solution executes successfully and passes every assertion
   exactly as written.
8. Every tested expected result is inferable from information available
   to the learner.
9. No exact value required by the tests is hidden only in test_code or
   reference_solution.
10. All identifiers and learner-facing terminology are coherent with
    the generated scenario.
11. No unrelated domain-specific names remain from another scenario.
12. The clue guides tracing without revealing the correction.
13. test_code contains five to eight top-level assert statements and
    no other statements.


OUTPUT FORMAT

- Returning only valid JSON.
- Return exactly the fields shown in the required JSON structure.
- Do not add any additional fields.
- Do not include Markdown code fences or text before or after the JSON.
- Encode multiline Python code correctly as JSON values.

Required JSON structure:

{json.dumps(response_structure, indent=2)}

Daily challenge context:

{json.dumps(context, indent=2)}
"""

    response = client.responses.create(
        model=current_app.config["OPENAI_CHALLENGE_MODEL"],
        input=prompt,
        max_output_tokens=5000,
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
