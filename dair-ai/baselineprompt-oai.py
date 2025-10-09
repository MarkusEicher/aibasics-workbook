import json
import os
from openai import OpenAI
from dotenv import load_dotenv
from model_settings import print_openai_settings, set_openai_settings, get_openai_settings

# Load the .env file
load_dotenv()

# Get environment variables from the .env file
api_key = os.getenv('OPENAI_API_KEY')
system_prompt = os.getenv('SYSTEM_PROMPT')
user_prompt = os.getenv('USER_PROMPT')
instructions = os.getenv('INSTRUCTIONS')

if not api_key:
    raise ValueError("OPENAI_API_KEY is not set in environment variables.")

# Initialize the OpenAI client with the API key
client = OpenAI(api_key=api_key)

# print_openai_settings()
set_openai_settings(model="gpt-5-nano")
# print_openai_settings()

response = client.responses.create(
    model="gpt-5-nano",
    input=[
        {
            "role": "user",
            "content": [
                {
                    "type": "input_text",
                    "text": user_prompt
                }
            ]
        }
    ],
    instructions=instructions,
    text={
        "format": {
            "type": "text"
        },
        "verbosity": "medium"
    },
    # reasoning={
    #   "effort": "medium"
    # },
    tools=[],
    store=True,
    include=[
        "web_search_call.action.sources"
    ]
)

# Beautified JSON output
print(json.dumps(response.model_dump(), indent=2))

# The prompts are now loaded from .env file at the start of the script

# Create modified output dictionary
output_dict = response.model_dump()
output_dict["prompt_info"] = {
    "system_prompt": system_prompt,
    "user_prompt": user_prompt
}

# Write to file with the additional information
with open("response_output_openai_temp.json", "w") as f:
    json.dump(output_dict, f, indent=2)


