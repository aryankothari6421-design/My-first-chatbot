
from groq import Groq

print("Connecting to Groq...")

client = Groq(
    timeout=30.0,
    max_retries=0
)

def greet_user(name):
    print(f'Hello {name}! Welcome to my chatbot.')

def get_response(msg):
        if msg.lower().strip() == 'hello':
            return 'Hello!'
        elif msg.lower().strip() == 'bye':
            return 'Goodbye!'
        else:
            response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {"role": "user", "content": msg}
            ]
        )
        return response.choices[0].message.content

greet_user(input("What is your name?\n").strip())
while True:
    msg = input("You: ").strip()

    if msg.lower() == 'exit':
        response = "Goodbye!"
        print("Bot:", response)
        break

    response = get_response(msg)

    print("Bot:", response)
    