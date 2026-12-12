import os
from dotenv import load_dotenv
from google import genai
import argparse
import functions.tools as func_tools
import functions.call_function as local_run_func
from google.genai import types
system_prompt = """You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Read file contents
- Execute Python files with optional arguments
- Write or overwrite files
All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons."""



def load_apikey_from_env():
    load_dotenv()
    global api_key
    api_key = os.environ.get("GEMINI_API_KEY")



def main():
    parser = argparse.ArgumentParser(description="Chatbot")
    _ = parser.add_argument("user_prompt", type=str, help="User prompt")
    _ = parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    load_apikey_from_env()
    client = genai.Client(api_key=api_key)

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    
    result = client.models.generate_content(model="gemini-2.5-flash",contents=messages,config=types.GenerateContentConfig(tools=[func_tools.available_functions] ,system_instruction=system_prompt))

    list_of_function_results = []

    if result.function_calls is not None:
            for function_call in result.function_calls:
                print(f"Calling function: {function_call.name}({function_call.args})")
                function_call_result = local_run_func.call_function(function_call, args.verbose)
                if function_call_result.parts is None:
                    raise Exception
                if function_call_result.parts[0].function_response is None:
                    raise Exception
                if function_call_result.parts[0].function_response.response is None:
                    raise Exception
                if args.verbose:
                    print(f"-> {function_call_result.parts[0].function_response.response}")
                list_of_function_results.append(function_call_result.parts[0])

    if result.usage_metadata is not None:
        
        if args.verbose:
            print("User prompt:", args.user_prompt)
            print("Prompt tokens: ", result.usage_metadata.prompt_token_count)
            print("Response tokens: ", result.usage_metadata.candidates_token_count)
        if result.function_calls is None:
            print("Response: \n ", result.text)

if __name__ == "__main__":
    main()
