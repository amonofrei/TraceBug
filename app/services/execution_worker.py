"""
This file is executed by a separate Python process. It should:

- read a JSON payload from standard input;
- extract the learner code and optional test code;
- replace standard input so input() cannot wait indefinitely;
- capture printed output and error output;
- compile and execute the learner code;
- run tests in the same namespace when test code is supplied;
- distinguish learner errors from assertion failures;
- return exactly one JSON result to the parent process.
"""

import builtins
import contextlib
import io
import json
import sys
import traceback
from typing import Any


# helper
def function_is_expected(function_name: str | None, starter_code: str) -> bool:
    """Check whether a function appears in the exercise starter code."""

    if function_name is None:
        return False

    for line in starter_code.splitlines():
        line = line.strip()

        if line.startswith(f"def {function_name}("):
            return True

        if line.startswith(f"async def {function_name}("):
            return True

    return False


class OutputLimitExceeded(Exception):
    """Raised when the code produces too much output."""


class InteractiveInputError(Exception):
    """Raised when the code tries to use input()."""


class BoundedTextBuffer(io.TextIOBase):
    """Stores output up to a fixed character limit."""

    def __init__(self, limit: int):
        self.limit = limit
        self.parts: list[str] = []
        self.length = 0

    def writable(self) -> bool:
        return True

    def write(self, value: str) -> int:
        value = str(value)
        remaining = self.limit - self.length

        if remaining <= 0:
            raise OutputLimitExceeded("The code produced too much output.")

        if len(value) > remaining:
            self.parts.append(value[:remaining])
            self.length += remaining

            raise OutputLimitExceeded("The code produced too much output.")

        self.parts.append(value)
        self.length += len(value)

        return len(value)

    def flush(self) -> None:
        pass

    def getvalue(self) -> str:
        return "".join(self.parts)



def blocked_input(prompt: str = "") -> str:
    """Stops input() from waiting for console input."""

    if prompt:
        print(prompt, end="")

    raise InteractiveInputError("Interactive input is not supported in the TraceBug console.")



def make_result(
        status: str,
        stdout_buffer: BoundedTextBuffer,
        stderr_buffer: BoundedTextBuffer,
        error_type: str | None = None,
        error_message: str | None = None,
        error_line: int | None = None
) -> dict[str, Any]:
    """Creates the result returned to the parent process."""

    return {
        "status": status,
        "stdout": stdout_buffer.getvalue(),
        "stderr": stderr_buffer.getvalue(),
        "error_type": error_type,
        "error_message": error_message,
        "error_line": error_line
    }



def exception_came_from_learner(error: BaseException) -> bool:
    """Checks whether an error occurred inside the learner's code."""

    traceback_frames = traceback.extract_tb(error.__traceback__)

    return any(
        frame.filename == "<learner_code>"
        for frame in traceback_frames
    )



def execute_payload(payload: dict[str, Any]) -> dict[str, Any]:
    """Executes learner code and optional exercise tests."""

    mode = payload.get("mode")
    code = payload.get("code")
    test_code = payload.get("test_code")
    starter_code = payload.get("starter_code")
    max_output_chars = payload.get("max_output_chars", 4_000)

    if mode not in {"run", "test"}:
        raise ValueError("The execution mode must be 'run' or 'test'.")

    if not isinstance(code, str):
        raise TypeError("The submitted code must be a string.")

    if mode == "test" and not isinstance(test_code, str):
        raise TypeError("Test code is required in test mode.")

    if mode == "test" and not isinstance(starter_code, str):
        raise TypeError("Starter code is required in test mode.")

    if not isinstance(max_output_chars, int) or max_output_chars <= 0:
        raise ValueError("The output limit must be a positive integer.")

    stdout_buffer = BoundedTextBuffer(max_output_chars)
    stderr_buffer = BoundedTextBuffer(max_output_chars)

    original_stdin = sys.stdin
    original_input = builtins.input

    # prevents code from waiting for interactive input
    sys.stdin = io.StringIO("")
    builtins.input = blocked_input

    try:
        with (
            contextlib.redirect_stdout(stdout_buffer),
            contextlib.redirect_stderr(stderr_buffer)
        ):
            namespace = {"__name__": "__main__"}

            try:
                compiled_code = compile(code, "<learner_code>", "exec")

                exec(compiled_code, namespace)

            except OutputLimitExceeded as error:
                return make_result(
                    status="output_limit",
                    stdout_buffer=stdout_buffer,
                    stderr_buffer=stderr_buffer,
                    error_type=type(error).__name__,
                    error_message=str(error)
                )

            except InteractiveInputError as error:
                return make_result(
                    status="input_not_supported",
                    stdout_buffer=stdout_buffer,
                    stderr_buffer=stderr_buffer,
                    error_type=type(error).__name__,
                    error_message=str(error),
                )

            except BaseException as error:
                if isinstance(error, SyntaxError):
                    error_message = error.msg
                    error_line = error.lineno
                else:
                    error_message = str(error)
                    error_line = None

                return make_result(
                    status="learner_error",
                    stdout_buffer=stdout_buffer,
                    stderr_buffer=stderr_buffer,
                    error_type=type(error).__name__,
                    error_message=error_message,
                    error_line=error_line
                )

            if mode == "run":
                return make_result(
                    status="success",
                    stdout_buffer=stdout_buffer,
                    stderr_buffer=stderr_buffer,
                )

            try:
                compiled_tests = compile(test_code, "<exercise_tests>", "exec")

            except BaseException as error:
                return make_result(
                    status="test_error",
                    stdout_buffer=stdout_buffer,
                    stderr_buffer=stderr_buffer,
                    error_type=type(error).__name__,
                    error_message=str(error)
                )

            try:
                exec(compiled_tests, namespace)

                return make_result(
                    status="success",
                    stdout_buffer=stdout_buffer,
                    stderr_buffer=stderr_buffer
                )

            except AssertionError as error:
                return make_result(
                    status="incorrect_solution",
                    stdout_buffer=stdout_buffer,
                    stderr_buffer=stderr_buffer,
                    error_type=type(error).__name__,
                    error_message=(str(error) or "One or more assertion-based tests failed.")
                )

            except OutputLimitExceeded as error:
                return make_result(
                    status="output_limit",
                    stdout_buffer=stdout_buffer,
                    stderr_buffer=stderr_buffer,
                    error_type=type(error).__name__,
                    error_message=str(error),
                )

            except InteractiveInputError as error:
                return make_result(
                    status="input_not_supported",
                    stdout_buffer=stdout_buffer,
                    stderr_buffer=stderr_buffer,
                    error_type=type(error).__name__,
                    error_message=str(error)
                )

            except BaseException as error:
                # errors raised inside learner functions belong to the learner
                if exception_came_from_learner(error):
                    status = "learner_error"

                # a missing expected function belongs to the learner
                elif isinstance(error, NameError):
                    if function_is_expected(error.name, starter_code):
                        status = "learner_error"
                    else:
                        status = "test_error"

                else:
                    status = "test_error"

                return make_result(
                    status=status,
                    stdout_buffer=stdout_buffer,
                    stderr_buffer=stderr_buffer,
                    error_type=type(error).__name__,
                    error_message=str(error)
                )
    finally:
        # restore the original input mechanisms
        sys.stdin = original_stdin
        builtins.input = original_input



def main() -> None:
    """Reads one request and returns one JSON result."""

    try:
        raw_payload = sys.stdin.read()
        payload = json.loads(raw_payload)

        if not isinstance(payload, dict):
            raise TypeError("The execution payload must be a JSON object.")

        result = execute_payload(payload)

    except BaseException as error:
        result = {
            "status": "internal_error",
            "stdout": "",
            "stderr": "",
            "error_type": type(error).__name__,
            "error_message": str(error)
        }

    # this is the only output sent directly to the parent process
    sys.__stdout__.write(json.dumps(result))
    sys.__stdout__.flush()


if __name__ == "__main__":
    main()
