import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    safe_path = os.path.abspath(os.path.join(working_directory, directory))
    safe_working_directory = os.path.abspath(working_directory)

    if not safe_path.startswith(safe_working_directory):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

    if not os.path.isdir(safe_path):
        return f'Error: "{directory}" is not a directory'

    try:
        results = []
        for filename in os.listdir(safe_path):
            file_path = os.path.join(safe_path, filename)
            is_dir = os.path.isdir(file_path)
            try:
                size = os.path.getsize(file_path)
            except OSError:
                size = 0
            results.append(f"- {filename}: file_size={size} bytes, is_dir={is_dir}")
        return "\n".join(results)
    except Exception as e:
        return f"Error: {str(e)}"

# Define the schema for the LLM
schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)