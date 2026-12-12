import os
from dotenv import load_dotenv
import argparse
from prompts import system_prompt
from call_function import available_functions
import json
from call_function import call_function
from openai import OpenAI
import sys



load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")
if api_key == None:
    raise RuntimeError("No api key found.")


client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)



parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()
messages = [
    {"role": "system", "content": system_prompt},
    {"role": "user", "content": args.user_prompt},
]



def main():
    for _ in range(20):
        response = client.chat.completions.create(
            model="openrouter/free",
            messages=messages,
            tools=available_functions,
        )
        message = response.choices[0].message
        messages.append(message)

        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            if response.usage == None:
                raise RuntimeError("Response usage has no value")
            else:
                print(f"Prompt tokens: {response.usage.prompt_tokens}")
                print(f"Response tokens: {response.usage.completion_tokens}")

        if message.tool_calls:
            for tool_call in message.tool_calls:
                if args.verbose:
                    result_message = call_function(tool_call, True)
                else:
                    result_message = call_function(tool_call)

                if result_message['content'] == "":
                    raise Exception("Error: Result message content is empty.")

                messages.append(result_message)

                if args.verbose:
                    print(f"-> {result_message['content']}")

        else:
            print(f"Final response:\n{message.content}")
            return


    print("Maximum number of iterations reached without final response. Exiting with code 1.")
    sys.exit(1)





if __name__ == "__main__":
    main()
