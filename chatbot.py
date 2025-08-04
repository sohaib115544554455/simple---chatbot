# -*- coding: utf-8 -*-

def simple_chatbot():
    print("Hello! I'm your chatbot. Type 'bye' to exit.")

    while True:
        user_input = input("You: ").lower()

        if user_input in ["bye", "exit", "quit"]:
            print("Chatbot: Goodbye👍🏻👍🏻")
            break
        elif "hello" in user_input or "hi" in user_input:
            print("Chatbot: Hello there👋🏻")
        elif "how are you" in user_input:
            print("Chatbot: I'm just code, but I'm running fine😊😊😊")
        elif "name" in user_input:
            print("Chatbot: I'm just a simple chatbot🤏🏻.")
        else:
            print("Chatbot: I'm not sure how to respond to that🤐🤐.")

if __name__ == "__main__":
    simple_chatbot()
