# pmpt_68e67aff3b208193bb352ac1826ff8730b07525a2343375c
import json
from openai import OpenAI
from dotenv import load_dotenv
import os

# Load the .env file
load_dotenv()

# Get the OPENAI_API_KEY from the .env file
api_key = os.getenv('OPENAI_API_KEY')

# Initialize the OpenAI client with the API key
client = OpenAI(api_key=api_key)

response = client.responses.create(
  model="gpt-5-nano",
  input=[
    {
      "role": "developer",
      "content": [
        {
          "type": "input_text",
          "text": "Your answer is always in JSON format"
        }
      ]
    },
    {
      "role": "user",
      "content": [
        {
          "type": "input_text",
          "text": "Write a one-sentence bedtime story about a unicorn"
        }
      ]
    }
  ],
  text={
    "format": {
      "type": "text"
    },
    "verbosity": "medium"
  },
  reasoning={
    "effort": "medium"
  },
  tools=[],
  store=True,
  include=[
    "web_search_call.action.sources"
  ]
)

# Beautified JSON output
print(json.dumps(response.model_dump(), indent=4))

with open("response_output.json", "w") as f:
    json.dump(response.model_dump(), f, indent=2)
