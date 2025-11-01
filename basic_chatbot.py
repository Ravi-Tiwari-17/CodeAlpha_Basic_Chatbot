# CodeAlpha Task 4: Basic Chatbot

def chatbot():
    print("🤖 ChatBot: Hi! I'm your friendly chatbot.")
    print("Type 'bye' to exit.\n")

    while True:
        user_input = input("You: ").lower()

        if user_input in ["hi", "hello"]:
            print("ChatBot: Hello there!")
        elif user_input in ["how are you", "how are you?"]:
            print("ChatBot: I'm just a bunch of code, but I'm doing great!")
        elif user_input in ["what is your name", "who are you"]:
            print("ChatBot: I'm a simple chatbot created using Python.")
        elif user_input in ["bye", "exit", "quit"]:
            print("ChatBot: Goodbye! Have a nice day 😊")
            break
        else:
            print("ChatBot: Sorry, I didn't understand that.")

# Run chatbot
if __name__ == "__main__":
    chatbot()