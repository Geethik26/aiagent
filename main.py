import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt

# Import schemas AND actual functions
from functions.get_files_info import get_files_info, schema_get_files_info
from functions.get_file_content import get_file_content, schema_get_file_content
from functions.run_python_file import run_python_file, schema_run_python_file
from functions.write_file import write_file, schema_write_file

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

# Map string names to actual python functions
function_map = {
    "get_files_info": get_files_info,
    "get_file_content": get_file_content,
    "run_python_file": run_python_file,
    "write_file": write_file,
}

def call_function(function_call_part, verbose=False):
    function_name = function_call_part.name
    function_args = function_call_part.args
    
    if verbose:
        print(f"Calling function: {function_name}({function_args})")
    else:
        print(f" - Calling function: {function_name}")
    
    if function_name not in function_map:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"error": f"Unknown function: {function_name}"},
                )
            ],
        )
    
    # Inject working directory (security guardrail)
    args_dict = dict(function_args)
    args_dict["working_directory"] = "./calculator"
    
    try:
        function_result = function_map[function_name](**args_dict)
    except Exception as e:
        function_result = f"Error executing function: {e}"

    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_name,
                response={"result": function_result},
            )
        ],
    )

# --- Argument Parsing ---
user_prompt = None
verbose = False

for arg in sys.argv[1:]:
    if arg == "--verbose":
        verbose = True
    else:
        user_prompt = arg

if user_prompt is None:
    print("Error: No prompt provided. Usage: uv run main.py \"Your prompt here\" [--verbose]")
    sys.exit(1)

if verbose:
    print(f"User prompt: {user_prompt}")

# --- API Setup ---
available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_run_python_file,
        schema_write_file,
    ],
)

messages = [
    types.Content(
        role="user",
        parts=[
            types.Part(text=user_prompt)
        ]
    )
]

# --- Main Agent Loop ---
for _ in range(20): # Limit to 20 iterations to prevent infinite loops
    try:
        response = client.models.generate_content(
            model="gemini-2.0-flash-001",
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions],
                system_instruction=system_prompt
            )
        )
        
        # Add the model's response (which might contain tool calls) to history
        # We use .candidates[0].content because it preserves the function call structure
        messages.append(response.candidates[0].content)

        # 1. Handle Function Calls
        if response.function_calls:
            response_parts = []
            
            for function_call_part in response.function_calls:
                # Execute the function
                function_call_result = call_function(function_call_part, verbose)
                
                # Extract the parts to combine them into a single message later
                response_parts.extend(function_call_result.parts)
                
                if verbose:
                    print(f"-> {function_call_result.parts[0].function_response.response['result']}")
            
            # Add the tool outputs to history as a USER message
            # This tells the model "Here is the result of the tool you asked for"
            messages.append(types.Content(role="user", parts=response_parts))
            
            # Continue the loop to let the model look at the results and decide next steps
            continue

        # 2. Handle Text Response (Final Answer)
        if response.text:
            print(response.text)
            
            if verbose:
                print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
                print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
            
            # Break the loop, we are done
            break
            
    except Exception as e:
        print(f"Error during generation: {e}")
        break
