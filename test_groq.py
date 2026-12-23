
from groq import Groq

print("Connecting to Groq...")

client = Groq(
    timeout=30.0,
    max_retries=0
)

print("Sending request...")

response = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {
            "role": "user",
            "content": "What is the age of the Sun?"
        }
    ]
)

print("Response received!")
print(response.choices[0].message.content)
