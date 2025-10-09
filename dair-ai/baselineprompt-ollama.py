# To run this code you need to install the following dependencies:
# pip install requests
import json
import os
import requests
from dotenv import load_dotenv

# Load the .env file
load_dotenv()

# Get environment variables
system_prompt = os.getenv('SYSTEM_PROMPT')
user_prompt = os.getenv('USER_PROMPT')
model_name = os.getenv('OLLAMA_MODEL', 'mistral')  # Default to mistral if not specified

if not system_prompt:
    raise ValueError("SYSTEM_PROMPT is not set in environment variables.")
if not user_prompt:
    raise ValueError("USER_PROMPT is not set in environment variables.")

def generate():
    import json

    # Ollama API endpoint
    url = "http://localhost:11434/api/generate"

    # Combine system prompt and user prompt
    combined_prompt = f"{system_prompt}\n\n{user_prompt}"

    # Request payload
    payload = {
        "model": model_name,
        "prompt": combined_prompt,
        "stream": False,  # Get complete response at once
        "options": {
            "temperature": 1,
            "top_p": 1
        }
    }

    try:
        # Make request to Ollama
        response = requests.post(url, json=payload)
        response.raise_for_status()  # Raise exception for non-200 status codes
        
        # Parse response
        response_data = response.json()
        
        # Create output dictionary with similar structure to other implementations
        output_dict = {
            "model": model_name,
            "response": {
                "content": response_data.get("response", ""),
                "done": response_data.get("done", False),
                "total_duration": response_data.get("total_duration", 0),
                "load_duration": response_data.get("load_duration", 0),
                "prompt_eval_duration": response_data.get("prompt_eval_duration", 0),
                "eval_duration": response_data.get("eval_duration", 0),
            },
            "system_prompt": system_prompt,
            "user_prompt": user_prompt
        }

        # Print beautified JSON output
        print(json.dumps(output_dict, indent=2))

        # Write to file
        with open("response_output_ollama.json", "w") as f:
            json.dump(output_dict, f, indent=2)

    except requests.exceptions.RequestException as e:
        print(f"Error connecting to Ollama: {e}")
        if "ConnectionError" in str(e):
            print("Make sure Ollama is running on http://localhost:11434")
        raise

if __name__ == "__main__":
    generate()