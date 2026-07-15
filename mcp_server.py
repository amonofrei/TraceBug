from typing import Any

from mcp.server.fastmcp import FastMCP

from app import app
from app.services.debugging_profile import build_debugging_profile

from mcp.types import ToolAnnotations


### Create the local CodeGuide MCP server
mcp = FastMCP("CodeGuide")

def make_json_safe(value: Any) -> Any:

    ### convert debugging profile data into values that MCP can serialise safely
    ### this handles sets and tuples that have been used while calculating the debugging profile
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

    ### return the aggregated debugging profile for one CodeGuide learner
    ### the tool is read-only; it analyses stored exercise attempts and returns progress, strengths, recurring difficulties, hint usage, and milestones
    ### Args: user_id: database ID of the learner whose profile should be retrieved
    if user_id < 1:
        raise ValueError("user_id must be a positive integer")

    ### database queries require the Flask application context
    with app.app_context():
        profile = build_debugging_profile(user_id)

    return make_json_safe(profile)

if __name__ == "__main__":
    ### STDIO is appropriate because CodeGuide and the MCP server run locally
    mcp.run(transport="stdio")