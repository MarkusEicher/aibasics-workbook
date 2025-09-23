from openai import OpenAI
import base64
import requests
import os

client = OpenAI()

result = client.images.generate(
    model="dall-e-2",
    prompt="a white siamese cat",
    size="512x512",
    # quality="standard",
    n=1,
)

# print(result.data[0].url)

url = result.data[0].url
response = requests.get(url)

# Create the temp folder if it doesn't exist
temp_folder = "./temp"
if not os.path.exists(temp_folder):
    os.makedirs(temp_folder)

# Save the image to the temp folder
image_path = os.path.join(temp_folder, "generated_image.png")
with open(image_path, "wb") as file:
    file.write(response.content)

print(f"Image saved to {image_path}")