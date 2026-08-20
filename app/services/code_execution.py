"""
Parent Service
"""

import json
import os
import signal
import subprocess
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path
from typing import Literal, cast


# possible execution outcomes
ExecutionStatus = Literal[
    "success",
    "incorrect_solution",
    "learner_error",
    "input_not_supported",
    "test_error",
    "timeout",
    "output_limit",
    "internal_error"
]


# stores the result returned after code execution
@dataclass
class ExecutionResult:
    status: ExecutionStatus
    stdout: str = "" # anything printed by the code
    stderr: str = "" # any captured error output
    error_type: str | None = None
    error_message: str | None = None
    error_line: int | None = None

EXECUTION_TIMEOUT_SECONDS = 3
MAX_OUTPUT_CHARS = 4_000

WORKER_PATH = Path(__file__).with_name("execution_worker.py")

# to validate data:
VALID_STATUSES: set[str] = {
    "success",
    "incorrect_solution",
    "learner_error",
    "input_not_supported",
    "test_error",
    "timeout",
    "output_limit",
    "internal_error"
}

def build_worker_environment(temporary_directory: str) -> dict[str, str]:
    """Creates a minimal environment for the worker process."""

    environment = {
        "HOME": temporary_directory,
        "USERPROFILE": temporary_directory,
        "TEMP": temporary_directory,
        "TMP": temporary_directory,
        "TMPDIR": temporary_directory
    }

    # these may be required when starting Python on Windows
    for variable_name in ("SYSTEMROOT", "WINDIR"):
        value = os.environ.get(variable_name)

        if value:
            environment[variable_name] = value

    return environment


def stop_process_tree(process: subprocess.Popen[str]) -> None:
    """Stops the worker and any processes it started."""

    if process.poll() is not None:
        return

    if os.name == "nt":
        try:
            subprocess.run(
                [
                    "taskkill",
                    "/F",
                    "/T",
                    "/PID",
                    str(process.pid)
                ],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                check=False,
                shell=False
            )

        except OSError:
            process.kill()

    else:
        try:
            os.killpg(process.pid, signal.SIGKILL)

        except ProcessLookupError:
            pass

        except OSError:
            process.kill()

    try:
        process.wait(timeout=1)

    except subprocess.TimeoutExpired:
        process.kill()
        process.wait()


def internal_error(message: str, stderr: str = "") -> ExecutionResult:
    """Creates an internal execution error result."""

    return ExecutionResult(
        status="internal_error",
        stderr=stderr,
        error_type="ExecutionServiceError",
        error_message=message
    )


def parse_worker_result(worker_output: str) -> ExecutionResult:
    """Converts the worker's JSON response into an ExecutionResult."""

    try:
        data = json.loads(worker_output)

    except json.JSONDecodeError:
        return internal_error(
            "The execution worker returned an invalid response."
        )

    if not isinstance(data, dict):
        return internal_error(
            "The execution worker response was not a JSON object."
        )

    status = data.get("status")

    if status not in VALID_STATUSES:
        return internal_error(
            "The execution worker returned an unknown status."
        )

    stdout = data.get("stdout", "")
    stderr = data.get("stderr", "")
    error_type = data.get("error_type")
    error_message = data.get("error_message")
    error_line = data.get("error_line")

    if not isinstance(stdout, str) or not isinstance(stderr, str):
        return internal_error(
            "The execution worker returned invalid output values."
        )
    if error_type is not None and not isinstance(error_type, str):
        return internal_error(
            "The execution worker returned an invalid error type."
        )

    if error_message is not None and not isinstance(error_message, str):
        return internal_error(
            "The execution worker returned an invalid error message."
        )

    if error_line is not None and not isinstance(error_line, int):
        return internal_error(
            "The execution worker returned an invalid error line."
        )

    return ExecutionResult(
        status=cast(ExecutionStatus, status),
        stdout=stdout,
        stderr=stderr,
        error_type=error_type,
        error_message=error_message,
        error_line=error_line
    )


# subprocess controller/manager
def run_in_subprocess(
        mode: Literal["run", "test"],
        code: str,
        test_code: str | None = None,
        starter_code: str | None = None
) -> ExecutionResult:
    """Sends code to the separate execution worker."""

    if not isinstance(code, str):
        return internal_error(
            "The submitted code must be a string."
        )

    if mode == "test" and not isinstance(test_code, str):
        return internal_error(
            "The test code is required when testing a solution."
        )

    if mode == "test" and not isinstance(starter_code, str):
        return internal_error(
            "Starter code is required when testing a solution."
        )

    if not WORKER_PATH.is_file():
        return internal_error(
            "The execution worker file could not be found."
        )

    # the information that will be sent to the worker
    payload = {
        "mode": mode,
        "code": code,
        "test_code": test_code,
        "starter_code": starter_code,
        "max_output_chars": MAX_OUTPUT_CHARS
    }

    command = [
        sys.executable,
        "-I", # Python isolated mode
        str(WORKER_PATH)
    ]

    try:
        # create temporary folder specifically for this execution
        with tempfile.TemporaryDirectory(
            prefix="tracebug_execution_"
        ) as temporary_directory:

            # this dictionary controls how the worker is launched
            process_options = {
                "stdin": subprocess.PIPE, # allows the parent worker to send data into the worker
                "stdout": subprocess.PIPE, # captures whatever the worker writes back as its normal output
                "stderr": subprocess.PIPE, # captures worker-level errors
                "text": True,
                "encoding": "utf-8",
                "errors": "replace",
                "cwd": temporary_directory, # set the worker's current working directory to the temporary directory
                "env": build_worker_environment(
                    temporary_directory
                ), # gives it the small environment that was created earlier
                "shell": False, # Python launches the specified command directly
                "close_fds": True
            }

            if os.name == "nt": # if this is windows -> create new process group
                process_options["creationflags"] = (
                    getattr(
                        subprocess,
                        "CREATE_NEW_PROCESS_GROUP",
                        0
                    )
                    | getattr(
                        subprocess,
                        "CREATE_NO_WINDOW", # avoid opening a console window
                        0
                    )
                )

            else: # settings for Unix-like systems
                process_options["start_new_session"] = True

            # START THE WORKER
            process = subprocess.Popen(
                command,
                **process_options
            )

            try: # send payload to the worker
                worker_output, worker_error = process.communicate(
                    input=json.dumps(payload), # convert Python dict into JSON text
                    timeout=EXECUTION_TIMEOUT_SECONDS
                )
            # if execution takes longer than 3 seconds
            except subprocess.TimeoutExpired:
                stop_process_tree(process) # kills the worker and any process created

                try:
                    _, worker_error = process.communicate(timeout=1)

                except subprocess.TimeoutExpired:
                    worker_error = ""

                return ExecutionResult(
                    status="timeout",
                    stderr=worker_error,
                    error_type="TimeoutError",
                    error_message=(
                        "Execution exceeded the allowed time limit."
                    )
                )

            if process.returncode != 0: # 0 means process completed normally
                return internal_error(
                    message=(
                    "The execution worker stopped unexpectedly."
                    ),
                    stderr=worker_error
                )

            return parse_worker_result(worker_output)

    except OSError as error:
        return ExecutionResult(
            status="internal_error",
            error_type=type(error).__name__,
            error_message=str(error)
        )


def run_code(code:str) -> ExecutionResult:
    """Executes only the code visible in the editor."""

    return run_in_subprocess(
        mode="run",
        code=code
    )


def test_solution(
        code: str,
        test_code: str,
        *,
        starter_code: str
) -> ExecutionResult:
    """Executes learner code followed by the exercise tests."""

    return run_in_subprocess(
        mode="test",
        code=code,
        test_code=test_code,
        starter_code=starter_code
    )
