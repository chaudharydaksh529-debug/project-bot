def chatbot():
    print("🤖 Hello! I'm your tiny AI chatbot. Type 'bye' to exit.")
    while True:
        user_input = input("You: ").strip().lower()
        
        if user_input == "hello":
            print("AI: Hi there! How's your day going?")
        elif user_input in ["hi", "hey"]:
            print("AI: Hey! Nice to see you.")
        elif "how are you" in user_input:
            print("AI: I'm just code, but I'm feeling chatty! 😊")
        elif user_input == "bye":
            print("AI: Goodbye! Have a great day! 👋")
            break
        else:
            print("AI: Hmm... I don't know how to respond to that yet.")

# Run the chatbot
chatbot()