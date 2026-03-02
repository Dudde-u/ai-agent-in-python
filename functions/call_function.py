from . import get_file_content;
from . import get_files_info;
from . import run_python_file;
from . import write_file;
from google.genai import types

def call_function(function_call: types.FunctionCall, verbose=False):
    if verbose:
        print(f"Calling function: {function_call.name}({function_call.args})")
    else:
        print(f" - Calling function: {function_call.name}")

    function_name = function_call.name or ""
    function_map = {
    "get_file_content": get_file_content.get_file_content,
    "get_file_info":get_files_info.get_files_info,
    "run_python_file":run_python_file.run_python_file,
    "write_file": write_file.write_file,
    }
    function_to_run = function_map.get(function_name)
    if function_to_run is None:
        return types.Content(
            role="tool",
            parts=[ types.Part.from_function_response(name=function_name,response={"error": f"Unknown function: {function_name}"},)], )
    args = dict(function_call.args) if function_call.args else {}
    args.__setitem__("working_directory","./calculator")
    function_result=function_to_run(**args)
    return types.Content(
    role="tool",
    parts=[
        types.Part.from_function_response(
            name=function_name,
            response={"result": function_result},
        )
    ],
)
