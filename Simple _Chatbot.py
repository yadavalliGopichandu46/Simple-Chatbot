def chatbot():
    print("Hi! I'm your chatbot. Type 'bye' to exit.")
    while True:
        user = input("You: ").lower()
        if user == "bye":
            print("Chatbot: Goodbye 👋")
            break
        elif "hello" in user:
            print("Chatbot: Hello! How are you?")
        elif "fine" in user:
            print("Chatbot: Great to hear!")
        else:
            print("Chatbot: Sorry, I don't understand.")

chatbot()
