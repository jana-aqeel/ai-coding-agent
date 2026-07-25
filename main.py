import os
import argparse
import sys

from dotenv import load_dotenv
from openai import OpenAI
from prompts import system_prompt
from call_function import available_functions, call_function

def main():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    load_dotenv()

    api_key = os.environ.get("OPENROUTER_API_KEY")

    if api_key is None:
        raise RuntimeError("OPENROUTER_API_KEY environment variable is not set")

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

    messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": args.user_prompt,}
    ]

    print(f"User prompt: {args.user_prompt}")

    for _ in range(20): # 20 iterations 0 to 19

        response = client.chat.completions.create(
            model="openrouter/free",
            messages=messages,
            tools=available_functions,
        ) 

        if response.usage is None:
            raise RuntimeError("The API response did not include token usage information.")

        message = response.choices[0].message
        messages.append(message)

        if args.verbose:
            print(f"Prompt tokens: {response.usage.prompt_tokens}")
            print(f"Response tokens: {response.usage.completion_tokens}")

        if message.tool_calls:
            for tool_call in message.tool_calls:
                result_message = call_function(
                tool_call,
                verbose=args.verbose,
                )

                if not result_message["content"]:
                    raise RuntimeError("Function call returned an empty result.")
                
                messages.append(result_message)
                
                if args.verbose:
                    print(f"-> {result_message['content']}")

        else:
            if message.content:
                print(message.content)
                return

            if args.verbose:
                print("Model returned an empty response; continuing...")

            continue
                    
            print(message.content)
            return
    
    print("Error: Agent exceeded the maximum number of iterations.")
    sys.exit(1)
if __name__ == "__main__":
    main()
