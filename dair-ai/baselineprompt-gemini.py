# To run this code you need to install the following dependencies:
# pip install google-genai

import base64
import os
from google import genai
from google.genai import types
from dotenv import load_dotenv

# Load the .env file
load_dotenv()

api_key = os.environ.get("GEMINI_API_KEY")
if not api_key:
        raise ValueError("GEMINI_API_KEY is not set in environment variables.")

def generate():
    

    with genai.Client(api_key=api_key) as client:
        
        model = "gemini-2.5-flash-lite"
        contents = [
            types.Content(
                role="user",
                parts=[
                    types.Part.from_text(text="""Write a one-sentence bedtime story about a unicorn"""),
                ],
            ),
        ]
        generate_content_config = types.GenerateContentConfig(
            thinking_config=types.ThinkingConfig(
                thinking_budget=0,
            ),
            system_instruction=[
                types.Part.from_text(text="""Your answer is always in JSON format"""),
            ],
        )

        for chunk in client.models.generate_content_stream(
            model=model,
            contents=contents,
            config=generate_content_config,
        ):
            print(chunk.text, end="")

if __name__ == "__main__":
    generate()
