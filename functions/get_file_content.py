import os
from config import MAX_FILE_CHARS
from google.genai import types

def get_file_content(working_directory, file_path):
    try:
        safe_path = os.path.abspath(os.path.join(working_directory, file_path))
        safe_working_directory = os.path.abspath(working_directory)

        if not safe_path.startswith(safe_working_directory):
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(safe_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(safe_path, "r", encoding="utf-8") as f:
            content = f.read(MAX_FILE_CHARS)

        if os.path.getsize(safe_path) > MAX_FILE_CHARS:
            content += f'\n[...File "{file_path}" truncated at {MAX_FILE_CHARS} characters]'

        return content

    except Exception as e:
        return f"Error: {str(e)}"

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Read the contents of a file.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file to read, relative to the working directory.",
            ),
        },
        required=["file_path"],
    ),
)
