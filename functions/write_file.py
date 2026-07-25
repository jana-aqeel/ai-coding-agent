import os


def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        working_dir_abspath = os.path.abspath(working_directory)

        target_file = os.path.normpath(
            os.path.join(working_dir_abspath, file_path)
        )

        if (
            os.path.commonpath([working_dir_abspath, target_file])
            != working_dir_abspath
        ):
            return (
                f'Error: Cannot write to "{file_path}" as it is outside '
                "the permitted working directory"
            )

        if os.path.isdir(target_file):
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        parent_directory = os.path.dirname(target_file)

        os.makedirs(parent_directory, exist_ok=True)

        with open(target_file, "w", encoding="utf-8") as file:
            file.write(content)

        return (
            f'Successfully wrote to "{file_path}" '
            f"({len(content)} characters written)"
        )

    except Exception as error:
        return f"Error: {error}"

schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Writes content to a specified file relative to the working directory",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the file to write, relative to the working directory",
                },
                "content": {
                    "type": "string",
                    "description": "Content to write to the file",
                },
            },
        },
    },
}
