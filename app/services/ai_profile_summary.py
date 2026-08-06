import json
from typing import Any

from openai import OpenAI
from flask import current_app

# send only structured profile data, such as aggregate metrics,
# skill areas, exercise titles, and milestone states. Do not send
# the learner's account details, passwords, or submitted code.


def generate_ai_profile_summary(
        profile: dict[str, Any],
) -> str:
    """
    Generate a learner-friendly summary from structured debugging-profile data.

    Args:
         profile: Debugging-profile data retrieved through MCP.

    Returns:
        A personalised plain-text progress summary.

    Raises:
        RuntimeError: If no summary is returned by the API.
    """
    if not profile.get("has_attempt_activity"):
        return (
            "Complete some debugging attempts before generating"
            "a personalised progress summary."
        )

    profile_data = json.dumps(profile, indent=2)

    transfer_practice = profile.get(
        "transfer_practice",
        {}
    )

    has_attempt_activity = (
            profile.get("has_core_activity", False)
            or transfer_practice.get("attempted", 0) > 0
    )

    if not has_attempt_activity:
        return (
            "Complete some debugging attempts before generating "
            "a personalised progress summary."
        )

    profile_data = json.dumps(
        profile,
        indent=2
    )

    client = OpenAI()

    response = client.responses.create(
        # the same model currently used by the AI hint service is used here
        model=current_app.config["OPENAI_ANALYSIS_MODEL"],
        instructions=(
            "You are the progress-summary component of TraceBug, "
            "a Python debugging tutor for novice learners. "
            "Write an accurate, supportive, and concise progress summary. "
            "Use only the supplied debugging-profile data. "
            "Do not invent achievements, difficulties, or recommendations. "
            
            "Use the supplied learner-facing debugging skill areas when describing "
            "strengths and suggested practice areas. "
            "Do not repeat internal field names verbatim. "
            "Translate bug types into clear, learner-friendly descriptions of broader "
            "debugging skills. "
            
            "For an area to improve where solved is 0, do not reveal the precise bug "
            "diagnosis; provide only broad practice guidance. "
            "Do not overstate evidence from only one attempted exercise. "
            "When a demonstrated strength is based on only one completed "
            "exercise, describe it as early evidence of that skill rather "
            "than an established strength. "
            "If there is not enough evidence to identify a "
            "demonstrated strength, state that more completed "
            "exercises are needed rather than inventing one. "
            
            "Treat success_rate as the percentage of attempted exercises "
            "eventually solved, not the percentage of individual attempts passed. "
            
            "Treat the existing overall progress, skill, difficulty, and "
            "curriculum milestone fields as standard core-exercise data. "
            "Treat transfer_practice as a separate category of generated "
            "additional practice. Do not combine transfer-practice counts "
            "with core exercise totals, topic completion, strengths, or "
            "suggested practice areas. "
            "Only claim milestones whose achieved value is true. "

            "Organise the summary into three short plain-text sections: "
            "Overall progress, Demonstrated strengths, and Next focus. "
            "When transfer-practice activity exists, add a separate "
            "section between Demonstrated strengths and Next focus "
            "called Transfer practice. "

            "Use plain text without Markdown symbols. "
        ),
        input=(
            "Generate a progress summary from this debugging-profile data:\n\n"
            f"{profile_data}"
        ),
        store=False
    )

    summary = response.output_text.strip()

    if not summary:
        raise RuntimeError(
            "The AI service did not return a progress summary."
        )

    return summary


### Syntax checked with:
# python -m py_compile app/services/ai_profile_summary.py