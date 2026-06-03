print("Welcome to Chatbot")

while True:

    message = input("You: ").lower()

    if message == "hello":
        print("Bot: Hi")

    elif message == "how are you":
        print("Bot: I am fine")

    elif message == "bye":
        print("Bot: Goodbye")
        break

    else:
        print("Bot: I don't understand")