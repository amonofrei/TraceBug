import json
from typing import Any

from flask import current_app
from openai import OpenAI


def generate_transfer_exercise(context: dict[str, Any]) -> dict[str, Any]:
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
You are generating a transfer-practice Python debugging exercise for
TraceBug, a debugging tutor for novice learners.


PURPOSE

The learner has already solved the source exercise supplied below.

Create one new debugging exercise that requires the learner to apply
the same underlying debugging skill and learning goal in a meaningfully
different situation.

The exercise should test transfer of the same concept rather than
simple recognition of the source exercise.


SOURCE CLASSIFICATION

- Preserve the source exercise's bug type, learning goal, common
  misconception, and difficulty.
- Do not reinterpret the source bug as a different debugging concept.
- Return the same bug_type, learning_goal, common_misconception, and
  difficulty values supplied by the source context.
- Use the source exercise only to determine the concept and appropriate
  level of difficulty.
- Do not mention the source exercise or tell the learner that the new
  exercise was generated from another exercise.


MEANINGFUL TRANSFER

- Create a new scenario, code structure, identifiers, values, and
  learner-facing wording.
- The new task must not be a renamed or lightly edited copy of the
  source exercise.
- Changing only identifiers, literal values, function names, or
  scenario wording is not sufficient.
- The generated starter code must differ from the source starter code
  in at least two meaningful structural ways, chosen where appropriate
  from:
  - function signature or input structure;
  - return value or output representation;
  - control-flow structure;
  - number or arrangement of conditions;
  - use of a collection or other data representation;
  - arrangement of related functions or methods;
  - surrounding logic in which the bug occurs.
- Keep the same category of bug, but place it in a different
  decision-making or data-flow context.
- Do not reproduce the same sequence of statements and operators with
  renamed identifiers or changed values.
- If the source concerns a boundary condition, vary how the boundary is
  expressed rather than merely changing the threshold. For example,
  the boundary may occur within a range, multiple branches, a combined
  condition, or a category decision.
- Introduce variation through the task structure and context rather
  than by requiring unrelated Python concepts that the source exercise
  did not require.
- Keep the generated task appropriate for a novice learner.


PROGRAM QUALITY

- Use beginner-level Python.
- Keep approximately the same amount of conceptual difficulty as the
  source exercise.
- Use a code structure appropriate to the debugging concept. This may
  be one function, several small related functions, or a small class
  when appropriate.
- Do not introduce unnecessary complexity solely to make the exercise
  look different.
- Keep all function, method, class, variable, parameter, status,
  category, and other identifier names coherent with the generated
  scenario.
- Do not reuse domain-specific terminology from an unrelated scenario.
- Do not use input(), external packages, file access, network access,
  sleep, randomness, or other nondeterministic behaviour.


BUG REQUIREMENTS

- Include exactly one intentional root-cause bug.
- The bug must represent the same bug type, learning goal, and common
  misconception as the source exercise.
- Do not introduce a second independent bug.
- The starter code must be syntactically valid and executable unless
  the supplied source debugging concept specifically concerns syntax.
- The intentional bug must cause at least one generated assertion to
  fail.
- Fixing the single root cause must resolve all failing assertions.
- The reference solution must pass every generated assertion.
- The reference solution must differ from the starter code only where
  necessary to correct the intended root cause.
- Do not make unrelated refactors, renamings, formatting changes, or
  stylistic improvements in the reference solution.


LEARNER-FACING INFORMATION

- title, description, expected_behaviour, starter_code, and hints are
  learner-facing.
- The description should clearly explain the new scenario and task
  without revealing the faulty line or correction.
- Do not copy learner-facing wording from the source exercise.
- expected_behaviour must clearly describe what the corrected program
  should do.
- expected_behaviour must give the learner enough information to
  determine every exact result required by the tests.
- If tests expect specific categories, statuses, roles, labels,
  messages, or other string values, state those values and the
  conditions under which they should be produced.
- If exact formatting matters, including capitalization, whitespace,
  ordering, separators, collection structure, or message format, state
  it explicitly.
- Do not require the learner to guess an exact string, number,
  category, status, or other expected value that is revealed only by
  test_code or reference_solution.
- Every tested expected result must be inferable from the
  learner-facing description, expected_behaviour, and starter_code.
- The learner must be able to solve the exercise without access to
  test_code, reference_solution, bug_explanation, or
  common_misconception.
- Describe required behaviour without identifying the exact faulty
  operator, expression, statement, or correction.


TEST CODE

- Use only plain Python assert statements.
- Every top-level statement in test_code must be an assert statement.
- Do not include imports, variable assignments, function definitions,
  class definitions, loops, comments, helper code, or setup statements
  in test_code.
- Inline test inputs directly in each assertion where possible so that
  assertions can run independently.
- Test meaningful behaviours of the generated exercise rather than
  implementation details that the learner was not asked to preserve.
- Include assertions that distinguish the faulty behaviour from the
  correct behaviour.
- Do not create several tests that merely repeat the same case with
  superficially different literal values.
- Do not test hidden requirements that were not communicated to the
  learner.
- The starter code must fail at least one assertion.
- The reference solution must pass every assertion exactly as written.


GRADUATED HINTS

Generate exactly three hints with levels 1, 2, and 3.

All hints must help the learner reason about the faulty starter code
without providing the correction.

Hint 1:
- Start from the expected behaviour or an observable case.
- Encourage the learner to trace what happens.
- Give broad conceptual guidance.
- Do not identify the precise faulty location.

Hint 2:
- Narrow attention to the relevant function, method, condition,
  calculation, loop, collection operation, or flow of data.
- Help the learner compare what that part currently does with the
  expected behaviour.
- Do not state the exact correction.

Hint 3:
- Give a more specific clue about the relationship, condition, value,
  or operation that should be inspected.
- You may identify the specific function or logical decision involved.
- You may state which part of the current logic appears correct so
  that attention can be focused on the remaining issue.
- Add a diagnostic insight that was not already given at Hint 2.
- Still require the learner to determine the actual code change.

For all hints:

- Do not provide corrected code or corrected code fragments.
- Do not state an exact replacement operator, value, expression, or
  return statement.
- Do not say "change X to Y", "replace X with Y", or equivalent direct
  instructions.
- Do not reveal the complete bug explanation.
- Each level must provide meaningfully more focused guidance than the
  previous level.
- Do not merely repeat the same idea using different wording.
- Keep each hint concise and appropriate for a novice learner.


INTERNAL FIELDS

- reference_solution must contain the complete corrected program.
- bug_explanation should clearly explain the single root cause and why
  it produces the incorrect behaviour.
- common_misconception describes the underlying misconception being
  practised and should remain consistent with the source exercise.
- learning_goal and bug_type should remain consistent with the source
  exercise.
- Do not include assertions, test setup, explanations, or Markdown code
  fences in starter_code or reference_solution.


FINAL CONSISTENCY CHECK

Before returning the result, verify all of the following:

1. The exercise practises the same bug type, learning goal, common
   misconception, and difficulty as the source exercise.
2. The generated task is meaningfully different from the source task
   and differs structurally in at least two relevant ways.
3. The variation does not depend on introducing unrelated Python
   concepts or unnecessary difficulty.
4. There is exactly one intentional root-cause bug.
5. The starter code is valid and executable unless syntax itself is the
   supplied debugging concept.
6. The starter code fails at least one supplied assertion because of
   that root-cause bug.
7. reference_solution fixes only that root cause and passes every
   assertion.
8. Every tested expected value is inferable from information visible
   to the learner.
9. No hidden requirement exists only in test_code or
   reference_solution.
10. All identifiers and terminology are coherent with the new
    scenario.
11. The three hints form a genuine progression from broad guidance to
    more focused guidance without revealing the correction.
12. The generated exercise could not be converted back into the source
    exercise merely by renaming identifiers or changing literal
    values.


OUTPUT FORMAT

- Return only valid JSON.
- Return exactly the fields shown in the required JSON structure.
- Replace every placeholder value with actual generated content.
- Do not add additional fields.
- Do not include Markdown code fences or text before or after the JSON.
- Encode multiline Python code correctly as JSON string values.
- All learner-facing text values must use plain text only.
- Do not use Markdown formatting in learner-facing text, including backticks, asterisks, Markdown headings, or Markdown lists.
- When showing exact strings or expected output in learner-facing text, use normal quotation marks rather than backticks.
- Do not use angle-bracket placeholders such as <name> or <value>; use plain-text placeholders such as NAME or VALUE instead.

Required JSON structure:

{json.dumps(response_structure, indent=2)}

Source exercise context:

{json.dumps(context, indent=2)}
"""

    response = client.responses.create(
        model=current_app.config["OPENAI_TRANSFER_MODEL"],
        input=prompt,
        max_output_tokens=1500,
        store=False
    )

    raw_output = response.output_text.strip()

    if not raw_output:
        raise ValueError(
            "The AI returned an empty transfer exercise."
        )

    try:
        generated = json.loads(raw_output)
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
