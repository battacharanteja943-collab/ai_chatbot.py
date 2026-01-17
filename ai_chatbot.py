print("🤖 Welcome to AI Chatbot")
print("Type 'exit' to end the chat\n")

while True:
    user_input = input("You: ").lower()

    if user_input == "exit":
        print("Bot: Goodbye! Best wishes for your future 😊")
        break

    elif "scholarship" in user_input:
        print("Bot: Scholarships provide financial support to students for higher education.")

    elif "python" in user_input:
        print("Bot: Python is a popular programming language used in AI, web development, and data science.")

    elif "ai" in user_input:
        print("Bot: AI stands for Artificial Intelligence. It enables machines to simulate human intelligence.")

    elif "project" in user_input:
        print("Bot: This chatbot itself is a Python-based AI project using rule-based logic.")

    elif "help" in user_input:
        print("Bot: I can answer questions about AI, Python, projects, and scholarships.")

    elif user_input == "hi" or user_input == "hello":
        print("Bot: Hello! How can I help you today?")

    else:
        print("Bot: Sorry, I did not understand that. Please try another question.")
