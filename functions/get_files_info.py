import os

def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:

        working_dir_abspath = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abspath, directory))

        display_directory = "current" if directory == "." else f"'{directory}'"

        results = [f"Results for {display_directory} directory:"]

        if os.path.commonpath([working_dir_abspath, target_dir]) != working_dir_abspath:
            results.append(f'Error: Cannot list "{directory}" as it is outside the permitted working directory')
            return "\n".join(results)

        if not os.path.isdir(target_dir):
            results.append(f'Error: "{directory}" is not a directory')
            return "\n".join(results)

        target_dir_items = os.listdir(path = target_dir)

        for item in target_dir_items:
            item_path = os.path.join(target_dir, item)
            results.append(f"- {item}: file_size={os.path.getsize(item_path)} bytes, is_dir={os.path.isdir(item_path)}")

        return "\n".join(results)

    except Exception as error:
        return (f"Error: {error}")

schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}
