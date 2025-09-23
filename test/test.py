from openai import OpenAI
client = OpenAI()

response = client.responses.create(
    model="gpt-5-nano",
    input="Write a one-sentence bedtime story about a unicorn."
)

print(response.output_text)

# completion = client.chat.completions.create(
#     model='gpt-5-nano',
#     messages=[
#         {"role": "system", "content": "You are a helpful assistant."},
#         {
#             "role": "user",
#             "content": "Write a haiku about python programming."
#         }
#     ]
# )

# print(completion.choices[0].message.content)