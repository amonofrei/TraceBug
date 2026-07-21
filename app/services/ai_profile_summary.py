import json
from typing import Any

from openai import OpenAI
from flask import current_app

# this design sends only the aggregated profile, not the learner's
# email, username, password, or submitted code
# (this level of control avoids some security concerns)

client = OpenAI()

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
    if not profile.get("has_activity"):
        return (
            "Complete some debugging attempts before generating"
            "a personalised progress summary."
        )

    profile_data = json.dumps(profile, indent=2)

    response = client.responses.create(
        # the same model currently used by the AI hint service is used here
        model=current_app.config["OPENAI_MODEL"],
        instructions=(
            "You are the progress-summary component of CodeGuide, "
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
            "Treat success_rate as the percentage of attempted exercises "
            "eventually solved, not the percentage of individual attempts passed. "
            "Include three short sections: overall progress, demonstrated "
            "strengths, and the most useful next focus. "
            "Use plain text without Markdown symbols."
        ),
        input=(
            "Generate a progress summary from this debugging-profile data:\n\n"
            f"{profile_data}"
        ),
    )

    summary = response.output_text.strip()

    if not summary:
        raise RuntimeError(
            "The AI service did not return a progress summary."
        )

    return summary


### Syntax checked with:
# python -m py_compile app/services/ai_profile_summary.py