import os
import json
import asyncio
import sys
from pathlib import Path
from typing import Any

from mcp import ClientSession, StdioServerParameters, types
from mcp.client.stdio import stdio_client


def _validate_dict_result(
    result: Any,
    tool_description: str
) -> dict[str, Any]:
    if isinstance(result, str):
        try:
            result = json.loads(result)
        except json.JSONDecodeError as error:
            raise RuntimeError(
                f"The MCP {tool_description} tool returned invalid JSON."
            ) from error

    if not isinstance(result, dict):
        raise RuntimeError(
            f"The MCP {tool_description} tool returned an invalid result."
        )

    return result


PROJECT_ROOT = Path(__file__).resolve().parents[2] # parents[2] refers to the project root TraceBug (because TraceBug/app/services/mcp_client.py)
MCP_SERVER_PATH = PROJECT_ROOT / "mcp_server.py"

async def _call_mcp_tool(tool_name: str, arguments: dict[str, Any]) -> Any:
    """
    Start the local MCP server, call one tool, and return its result.

    Args:
        tool_name: Name of the MCP tool to call.
        arguments: Input values required by the tool.

    Returns:
        The structured data or text returned by the requested MCP tool.
    """
    if not MCP_SERVER_PATH.exists():
        raise FileNotFoundError(
            f'MCP server could not be found at {MCP_SERVER_PATH}'
        )
    mcp_env = {}

    database_uri = os.environ.get("DATABASE_URI")

    if database_uri:
        mcp_env["DATABASE_URI"] = database_uri

    # this defines how to start the MCP server
    # use the current Python interpreter, run mcp_server.py locally, communicate with it locally
    server_params = StdioServerParameters(
        # use the same Python executable currently running TraceBug
        # this should be the Python executable from the active .venv (because I normally run TraceBug using my virtual environment)
        command=sys.executable, # above comments refer to this line
        args=[str(MCP_SERVER_PATH)],
        cwd=str(PROJECT_ROOT),
        env=mcp_env or None
    )

    # the main STDIO connection
    # launches the MCP server process, opens an input/output channel, gives the client a read stream and a write streams
    async with stdio_client(server_params) as (read_stream, write_stream):
        async with ClientSession(read_stream, write_stream) as session:
            # complete the MCP client-server connection
            await session.initialize()

            # ask the server to execute the requested tool
            result = await session.call_tool(
                tool_name,
                arguments=arguments,
            )

    if result.isError:
        error_messages = [
            content.text
            for content in result.content
            if isinstance(content, types.TextContent)
        ]

        message = "\n".join(error_messages) or (
            f"MCP tool '{tool_name}' returned an error."
        )

        raise RuntimeError(message)

    # prefer structured .json data when the tool provides it
    if result.structuredContent is not None:
        return result.structuredContent

    # allow future MCP tools to return ordinary text instead
    text_results = [
        content.text
        for content in result.content
        if isinstance(content, types.TextContent)
    ]

    if len(text_results) == 1:
        return text_results[0]

    if text_results:
        return text_results

    raise RuntimeError(
        f"MCP tool '{tool_name}' returned no supported content."
    )

def call_mcp_tool(
        tool_name: str,
        arguments: dict[str, Any],
) -> Any:
    """
    Call an MCP tool from synchronous Flask code.

    Args:
        tool_name: Name of the MCP tool to call.
        arguments: Input values required by the tool.

    Returns:
        The structured data or text returned by the MCP tool.
    """
    return asyncio.run(
        _call_mcp_tool(
            tool_name=tool_name,
            arguments=arguments,
        )
    )


# client wrapper for debugging profile
def get_debugging_profile_via_mcp(
        user_id: int,
) -> dict[str, Any]:
    """
    Retrieve a learner's debugging profile through the MCP server.
    """
    if user_id <= 0:
        raise ValueError("user_id must be a positive integer.")

    result = call_mcp_tool(
        tool_name="get_debugging_profile",
        arguments={"user_id": user_id},
    )

    return _validate_dict_result(
        result=result,
        tool_description="debugging profile"
    )


# client wrapper for debugging journey
def get_debugging_journey_via_mcp(
        user_id: int,
        exercise_id: int,
) -> dict[str, Any]:
    """
    Retrieve one learner's exercise journey through MCP.
    """
    if user_id <= 0:
        raise ValueError("user_id must be a positive integer.")

    if exercise_id <= 0:
        raise ValueError("exercise_id must be a positive integer.")

    result = call_mcp_tool(
        tool_name="get_debugging_journey",
        arguments={
            "user_id": user_id,
            "exercise_id": exercise_id
        }
    )

    return _validate_dict_result(
        result=result,
        tool_description="debugging journey"
    )


# client wrapper for transfer exercise context
def get_transfer_exercise_context_via_mcp(
        user_id: int,
        exercise_id: int
) -> dict[str, Any]:
    """
    Retrieve the source exercise context for transfer practice through MCP.
    """
    if user_id <= 0:
        raise ValueError("user_id must be a positive integer.")

    if exercise_id <= 0:
        raise ValueError("exercise_id must be a positive integer.")

    result = call_mcp_tool(
        tool_name="get_transfer_exercise_context",
        arguments={
            "user_id": user_id,
            "exercise_id": exercise_id
        }
    )

    return _validate_dict_result(
        result=result,
        tool_description="transfer exercise context"
    )


# client wrapper for daily challenge
def get_daily_challenge_context_via_mcp(user_id: int) -> dict[str, Any]:
    """
    Retrieve the learner context used to generate a daily challenge.
    """

    if user_id <= 0:
        raise ValueError("user_id must be a positive integer.")

    result = call_mcp_tool(
        "get_daily_challenge_context",
        {
            "user_id": user_id
        }
    )

    context = _validate_dict_result(
        result=result,
        tool_description="daily challenge context"
    )

    challenge_focus = context.get("challenge_focus")

    if not isinstance(challenge_focus, dict):
        raise ValueError("The daily challenge context must include a challenge_focus object.")

    required_fields = {
        "topic_id",
        "bug_type",
        "learning_goal",
        "skill_area",
        "target_difficulty"
    }

    missing_fields = required_fields - challenge_focus.keys()

    if missing_fields:
        raise ValueError(
            "The daily challenge focus is missing: "
            + ", ".join(sorted(missing_fields))
        )

    return context


# tested:
# python -c “from app.services.mcp_client import get_debugging_profile_via_mcp; print(get_debugging_profile_via_mcp(0)) - for user_id = 0 -> error -> success
# python -c “from app.services.mcp_client import get_debugging_profile_via_mcp; print(get_debugging_profile_via_mcp(1)) - for user_id = 1 -> returns data -> success


