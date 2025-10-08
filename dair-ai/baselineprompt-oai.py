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
                    "text": (
                        "Classify the sentiment of the following sentences as Positive or Negative:\n"
                        "Output only the final sentiment as a single word.\n"
                        "This is awesome! // Positive\n"
                        "This is bad! // Negative\n"
                        "Wow that movie was rad! // Positive\n"
                        "What a horrible show! //"
                    )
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

# Get the prompts from our request
user_prompt = (
    "Classify the sentiment of the following sentences as Positive or Negative:\n"
    "Output only the final sentiment as a single word.\n"
    "This is awesome! // Positive\n"
    "This is bad! // Negative\n"
    "Wow that movie was rad! // Positive\n"
    "What a horrible show! //"
)
system_prompt = "Your answer is always in JSON format."

# Create modified output dictionary
output_dict = response.model_dump()
output_dict["prompt_info"] = {
    "system_prompt": system_prompt,
    "user_prompt": user_prompt
}

# Write to file with the additional information
with open("response_output_openai_temp.json", "w") as f:
    json.dump(output_dict, f, indent=2)


