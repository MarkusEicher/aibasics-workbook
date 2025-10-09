# To run this code you need to install the following dependencies:
# pip install google-genai
import os
from google import genai
from google.genai import types
from dotenv import load_dotenv
from model_settings import print_model_settings, set_model_settings # Import the new function

# Load the .env file
load_dotenv()

# Get environment variables
api_key = os.environ.get("GEMINI_API_KEY")
system_prompt_text = os.environ.get("SYSTEM_PROMPT")
user_prompt_text = os.environ.get("USER_PROMPT")

if not api_key:
    raise ValueError("GEMINI_API_KEY is not set in environment variables.")
# if not system_prompt_text:
#     raise ValueError("SYSTEM_PROMPT is not set in environment variables.")
# if not user_prompt_text:
#     raise ValueError("USER_PROMPT is not set in environment variables.")

def generate():

    import json

    # Print model settings
    # print_model_settings()
    set_model_settings(temperature=1, top_p=1)
    # print_model_settings()

    with genai.Client(api_key=api_key) as client:
        model = "gemini-2.5-flash-lite"
        contents = [
            types.Content(
            role="user",
            parts=[
                types.Part.from_text(
                text=user_prompt_text,
                ),
            ],
            ),
        ]
        generate_content_config = types.GenerateContentConfig(
            thinking_config=types.ThinkingConfig(
                thinking_budget=0,
            ),
            system_instruction=[
                types.Part.from_text(text=system_prompt_text),
            ],
        )

        # Collect the full response (not streaming)
        response = client.models.generate_content(
            model=model,
            contents=contents,
            config=generate_content_config,
        )

        # Convert response to dict for JSON output
        if hasattr(response, "model_dump"):
            response_dict = response.model_dump()
        elif hasattr(response, "__dict__"):
            response_dict = response.__dict__
        else:
            response_dict = str(response)

        # Add both system and user prompts to the output
        if isinstance(response_dict, dict):
            response_dict["system_prompt"] = system_prompt_text
            response_dict["user_prompt"] = user_prompt_text
        else:
            response_dict = {
                "response": response_dict,
                "system_prompt": system_prompt_text,
                "user_prompt": user_prompt_text
            }

        # Print the full response as beautified JSON
        print(json.dumps(response_dict, indent=2))

        # Write the full response to response_output.json
        with open("response_output_gemini.json", "w") as f:
            json.dump(response_dict, f, indent=2)

if __name__ == "__main__":
    generate()
