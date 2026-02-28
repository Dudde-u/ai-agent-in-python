import os
from dotenv import load_dotenv
from google import genai
import argparse
from google.genai import types

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")


def main():
    parser = argparse.ArgumentParser(description="Chatbot")
    _ = parser.add_argument("user_prompt", type=str, help="User prompt")
    _ = parser.add_argument("--verbose", action="store_true", help="Enable verbose output")

    args = parser.parse_args()
    load_dotenv()
    client = genai.Client(api_key=api_key)

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    result = client.models.generate_content(model="gemini-2.5-flash",contents=messages)
    if result.usage_metadata is not None:
        
        if args.verbose:
            print("User prompt:", args.user_prompt)
            print("Prompt tokens: ", result.usage_metadata.prompt_token_count)
            print("Response tokens: ", result.usage_metadata.candidates_token_count)
        print("Response: \n ", result.text)

if __name__ == "__main__":
    main()
