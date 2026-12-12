import os
import subprocess

schema_run_python_file: dict[str, object] = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Runs a python file with the arguments provided, in a directory relative to the working directory, then returns the STDOUT and STDERR as a string split on multiple lines.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path to the file to run, relative to the working directory (default is the working directory itself)",
                },
                "args": {
                    "type": "array of strings",
                    "description": "Arguments to be passed onto the function to be executed. Equals to None if no arguments were given."

                },
            },
        },
    },
}

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        target_file = os.path.normpath(os.path.join(os.path.abspath(working_directory), file_path))
        working_dir_abs = os.path.abspath(working_directory)
        valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs

        if not valid_target_file:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        absolute_file_path = os.path.join(working_dir_abs, file_path)
        command = ["python", absolute_file_path]
        if args != None:
            command.extend(args)

        output = subprocess.run(command, capture_output=True, timeout=30, text=True, cwd=working_dir_abs)

        output_string = []
        if output.returncode != 0:
            output_string.append(f"Process exited with code {output.returncode}.")
        if output.stdout == "" and output.stderr == "":
            output_string.append("No output produced.")
        if output.stdout != "":
            output_string.append(f"STDOUT: {output.stdout}")
        if output.stderr != "":
            output_string.append(f"STDERR: {output.stderr}")

        return "\n".join(output_string)

    except Exception as e:
        print(f"Error: executing Python file: {e}")
