import os
import subprocess


def run_python_file(
    working_directory: str,
    file_path: str,
    args: list[str] | None = None,
) -> str:
    try:
        working_dir_abspath = os.path.abspath(working_directory)

        absolute_file_path = os.path.normpath(
            os.path.join(working_dir_abspath, file_path)
        )

        if (
            os.path.commonpath([working_dir_abspath, absolute_file_path])
            != working_dir_abspath
        ):
            return (
                f'Error: Cannot execute "{file_path}" as it is outside '
                "the permitted working directory"
            )

        if not os.path.isfile(absolute_file_path):
            return (
                f'Error: "{file_path}" does not exist or is not a regular file'
            )

        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", absolute_file_path]

        if args is not None:
            command.extend(args)

        completed_process = subprocess.run(
            command,
            cwd=working_dir_abspath,
            capture_output=True,
            text=True,
            timeout=30,
        )

        output_parts = []

        if completed_process.stdout:
            output_parts.append(f"STDOUT:\n{completed_process.stdout}")

        if completed_process.stderr:
            output_parts.append(f"STDERR:\n{completed_process.stderr}")

        if completed_process.returncode != 0:
            output_parts.append(
                f"Process exited with code {completed_process.returncode}"
            )

        if not completed_process.stdout and not completed_process.stderr:
            output_parts.append("No output produced")

        return "\n".join(output_parts)

    except Exception as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Runs a Python file located relative to the working directory and returns its output",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the Python file to execute, relative to the working directory",
                },
                "args": {
                    "type": "array",
                    "items": {
                        "type": "string",
                    },
                    "description": "Optional command-line arguments to pass to the Python file",
                },
            },
        },
    },
}
