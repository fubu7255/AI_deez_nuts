import os


schema_get_files_info: dict[str, object] = {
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

def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        target_dir = os.path.normpath(os.path.join(os.path.abspath(working_directory), directory))
        working_dir_abs = os.path.abspath(working_directory)
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'

#        print(f'Success: "{directory}" is within the working directory')
        dir_path = os.path.join(os.path.abspath(working_directory), directory)
        dir_contents = []
        for i in os.listdir(dir_path):
            item_path = os.path.join(dir_path, i)
            file_info = f"- {i}: file_size={os.path.getsize(item_path)}, is_dir={os.path.isdir(item_path)}"
            dir_contents.append(file_info)


        return "\n".join(dir_contents)







    except Exception as e:
        return f"Error: {e}"
