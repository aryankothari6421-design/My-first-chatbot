from google import genai

print("Connecting to Gemini...")

client = genai.Client()

print("Sending request...")

response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents="What is the age of the Sun?"
)

print("Response received!")
print(response.text)