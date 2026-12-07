# AI Chatbot by Boujemaa Saroui

def chatbot():
    print("Hi! I'm your AI Chatbot")
    print("Type 'bye' to exit")

    while True:
        user = input("You: ").lower()

        if user == "bye":
            print("Bot: Goodbye! See you soon")
            break
        elif "hello" in user or "hi" in user or "salam" in user:
            print("Bot: Salam! How are you?")
        elif "name" in user:
            print("Bot: My name is Boujemaa AI Bot")
        elif "morocco" in user:
            print("Bot: Morocco is beautiful! Agadir is the best")
        elif "ai" in user:
            print("Bot: AI is the future!")
        else:
            print("Bot: I understand, tell me more...")

if __name__ == "__main__":
    chatbot()
