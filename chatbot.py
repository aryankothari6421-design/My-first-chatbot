def greet_user(name):
    print(f'Hello {name}! Welcome to my chatbot.')

def get_response(msg):
        if msg == 'hello':
            return 'Hello!'
        elif msg == 'bye':
            return 'Goodbye!'
        else:
            return "I don't understand"

greet_user(input())
while True:
    msg = input().strip().lower()
    if msg == 'exit':
         print('Goodbye!')
         break
    print(get_response(msg))
