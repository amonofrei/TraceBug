"""
MCP server launched as a child process.
"""

from typing import Any

from mcp.server.fastmcp import FastMCP

from app import app
from app.services.debugging_profile import build_debugging_profile
from app.services.debugging_journey import build_debugging_journey
from app.services.transfer_exercise_context import build_transfer_exercise_context
from app.services.daily_challenge_context import build_daily_challenge_context

from mcp.types import ToolAnnotations


# create the local TraceBug MCP server
# this is the object that owns and exposes the MCP tools
mcp = FastMCP("TraceBug")

def make_json_safe(value: Any) -> Any:
    """
    Convert data into values that MCP can serialise.

    Dictionaries and nested collections are processed recursively.
    Sets and tuples are converted into lists.
    """
    if isinstance(value, dict):
        return {
            str(key): make_json_safe(item)
            for key, item in value.items()
        }
    if isinstance(value, (list, tuple, set)):
        return [make_json_safe(item) for item in value]

    return value


@mcp.tool(
    annotations=ToolAnnotations(
        title="Get Debugging Profile",
        readOnlyHint=True,
        destructiveHint=False,
        idempotentHint=True,
        openWorldHint=False,
    )
)
def get_debugging_profile(user_id: int) -> dict[str, Any]:
    """
    Return the aggregated debugging profile for one TraceBug learner.

    The tool is read-only. It analyses stored exercise attempts and returns
    progress, strengths, recurring difficulties, hint usage, and milestones.
    """
    if user_id < 1:
        raise ValueError("user_id must be a positive integer")

    # database queries require the Flask application context explicitly
    # because the MCP process is outside Flask's normal request lifecycle
    with app.app_context():
        profile = build_debugging_profile(user_id)

    return make_json_safe(profile)


@mcp.tool(
    annotations=ToolAnnotations(
        title="Get Debugging Journey",
        readOnlyHint=True,
        destructiveHint=False,
        idempotentHint=True,
        openWorldHint=False,
    )
)
def get_debugging_journey(user_id: int, exercise_id: int) -> dict[str, Any]:
    """
    Return the ordered debugging journey for one learner and exercise.
    """
    if user_id <= 0:
        raise ValueError("user_id must be a positive integer.")

    if exercise_id <= 0:
        raise ValueError("exercise_id must be a positive integer.")

    with app.app_context():
        journey = build_debugging_journey(
            user_id=user_id,
            exercise_id=exercise_id
        )
    return make_json_safe(journey)


@mcp.tool(
    annotations=ToolAnnotations(
        title="Get Transfer Exercise Context",
        readOnlyHint=True,
        destructiveHint=False,
        idempotentHint=True,
        openWorldHint=False,
    )
)
def get_transfer_exercise_context(user_id: int, exercise_id: int) -> dict[str, Any]:
    with app.app_context():

        return build_transfer_exercise_context(
            user_id=user_id,
            exercise_id=exercise_id
        )


@mcp.tool(
    annotations=ToolAnnotations(
        title="Get Daily Challenge Context",
        readOnlyHint=True,
        destructiveHint=False,
        idempotentHint=True,
        openWorldHint=False,
    )
)
def get_daily_challenge_context(user_id: int) -> dict:
    """
    Return structured context for one learner's daily challenge.
    """

    with app.app_context():
        return build_daily_challenge_context(user_id)




if __name__ == "__main__":
    # STDIO is appropriate because TraceBug and the MCP server run locally
    mcp.run(transport="stdio")
