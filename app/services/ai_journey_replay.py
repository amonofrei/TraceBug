import json
from difflib import unified_diff
from typing import Any

from flask import current_app
from openai import OpenAI


# internal helper (not intended to be called directly from outside this module)
def _prepare_journey_for_ai(
        journey: dict[str, Any],
) -> dict[str, Any]:
    """
    Compare each code submission with the previous version and record only
    the lines that changed, reducing repeated code sent to the AI.
    """

    previous_code = journey["exercise"]["starter_code"]
    prepared_attempts: list[dict[str, Any]] = []

    for attempt in journey["attempts"]:
        submitted_code = attempt["submitted_code"]

        code_diff = "\n".join(
            unified_diff(
                previous_code.splitlines(),
                submitted_code.splitlines(),
                fromfile="previous_version",
                tofile=f"attempt_{attempt['attempt_number']}",
                lineterm=""
            )
        )

        prepared_attempts.append(
            {
                "attempt_number": attempt["attempt_number"],
                "passed": attempt["passed"],
                "feedback": attempt["feedback"],
                "feedback_type": attempt["feedback_type"],
                "hints_used_before_submission": attempt["hints_used_before_submission"],
                "submitted_at": attempt["submitted_at"],
                "code_changes": (
                    code_diff
                    if code_diff
                    else "No code changes from the previous version."
                )
            }
        )

        previous_code = submitted_code

    return {
        "exercise": journey["exercise"],
        "attempt_count": journey["attempt_count"],
        "eventually_solved": journey["eventually_solved"],
        "first_successful_attempt_number": (
            journey["first_successful_attempt_number"]
        ),
        "total_hints_used": journey["total_hints_used"],
        "attempts": prepared_attempts,
    }


def generate_debugging_journey_replay(
        journey: dict[str, Any],
) -> str:
    """
    Generate a learner-facing reflection from structured journey data.
    """
    if not journey.get("has_attempts"):
        raise ValueError(
            "A debugging journey cannot be generated without attempts."
        )

    prepared_journey = _prepare_journey_for_ai(journey)

    instructions = """
You are generating a reflective debugging journey for a novice Python learner.

Use only the supplied exercise and attempt data.

Address the learner directly using "you" and "your" throughout. Do not
refer to them as "the learner", "the user", or in the third person.

Describe:
1. how your code changed across attempts;
2. approaches or misunderstandings that appeared repeatedly;
3. where you used hints and what changed afterwards;
4. what changed in your first successful attempt, if one exists;
5. one or two principles you can remember for similar problems.

Rules:
- Do not reproduce the complete corrected solution.
- Do not invent motivations, emotions, intentions, or unseen reasoning.
- Do not claim that a hint caused an improvement merely because it was used.
  Use careful wording such as "After you used a hint, your next attempt..."
- If the exercise was not solved, state this neutrally and focus on useful next steps.
- Refer to evidence from the attempts and feedback.
- Use supportive but factual language.
- Write approximately 150 to 250 words.
- Return plain text only.
- Do not use Markdown symbols such as #, *, -, or backticks.
- Write headings as normal text followed by a colon.
"""

    client = OpenAI(
        api_key=current_app.config.get("OPENAI_API_KEY")
    )

    response = client.responses.create(
        model=current_app.config["OPENAI_ANALYSIS_MODEL"],
        instructions=instructions,
        input=json.dumps(
            prepared_journey,
            ensure_ascii=False,
            indent=2,
        ),
        max_output_tokens=700,
    )

    replay = response.output_text.strip()

    if not replay:
        raise RuntimeError(
            "The AI service returned an empty debugging journey."
        )

    return replay

# used the same model config as the hint service rather than hard-coding
# a second model name
# the current official python library identifies the Responses API
# as the primary API for model interaction and exposes generated text
# through the response object
