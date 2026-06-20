def chatbot():
    print("🤖 Hello! I am ChatBot. Type 'quit' to exit.")
    print("=" * 40)

    while True:
        user_input = input("You: ").lower()

        if user_input == "quit":
            print("ChatBot: Goodbye! Have a nice day! 👋")
            break

        elif user_input == "hello" or user_input == "hi":
            print("ChatBot: Hello! How are you? 😊")

        elif user_input == "how are you":
            print("ChatBot: I am fine, thank you! What about you? 😄")

        elif user_input == "good" or user_input == "fine":
            print("ChatBot: Great to hear that! 🎉")

        elif user_input == "what is your name":
            print("ChatBot: My name is ChatBot 🤖")

        elif user_input == "what is your age":
            print("ChatBot: I am just a bot, I have no age! 😄")

        elif user_input == "who made you":
            print("ChatBot: I was made by a Python Developer! 💻")

        elif user_input == "what can you do":
            print("ChatBot: I can chat with you and answer basic questions! 😊")

        elif user_input == "tell me a joke":
            print("ChatBot: Why do programmers prefer dark mode?")
            print("ChatBot: Because light attracts bugs! 😂🐛")

        elif user_input == "what is python":
            print("ChatBot: Python is a popular programming language! 🐍")

        elif user_input == "thank you" or user_input == "thanks":
            print("ChatBot: You're welcome! 😊")

        else:
            print("ChatBot: Sorry, I don't understand that. Try asking something else! 🤔")

if __name__ == "__main__":
    chatbot()