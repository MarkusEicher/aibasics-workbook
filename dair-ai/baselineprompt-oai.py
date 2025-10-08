import json
import os
from openai import OpenAI
from dotenv import load_dotenv
from model_settings import print_openai_settings, set_openai_settings, get_openai_settings

# Load the .env file
load_dotenv()

# Get the OPENAI_API_KEY from the .env file
api_key = os.getenv('OPENAI_API_KEY')

# Initialize the OpenAI client with the API key
client = OpenAI(api_key=api_key)

print_openai_settings()
set_openai_settings(model="gpt-5-nano")
print_openai_settings()


response = client.responses.create(
    model="gpt-5-nano",
    input=[
        {
            "role": "user",
            "content": [
                {
                    "type": "input_text",
                    "text": "Complete the sentence: 'The sky is' and output two different sentences."
                }
            ]
        }
    ],
    instructions="Your answer is always in JSON format.",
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

with open("response_output_openai_temp.json", "w") as f:
    json.dump(response.model_dump(), f, indent=2)
