def get_reply(message):
    if message in ("hello", "hi", "hey"):
        return "Hi!"
    elif message == "how are you":
        return "I'm fine, thanks!"
    elif message == "what is your name":
        return "I'm a simple Python chatbot."
    elif message == "help":
        return "Try: hello, how are you, what is your name, bye"
    elif message == "bye":
        return "Goodbye!"
    else:
        return "Sorry, I don't understand. Type 'help'."


def chat():
    print("Chatbot started. Type 'bye' to exit.")
    while True:
        message = input("You: ").strip().lower().rstrip("?!. ")
        print("Bot:", get_reply(message))
        if message == "bye":
            break


if __name__ == "__main__":
    chat()
