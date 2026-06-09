print("===== AI Chatbot =====")
print("Type 'bye' to exit")

while True:
    user = input("You: ").lower().strip()

    # Greetings
    if "hello" in user or "hi" in user or "hey" in user:
        print("Bot: Hello! Nice to meet you.")

    # How are you
    elif "how are you" in user:
        print("Bot: I'm doing great! Thanks for asking.")

    # Name
    elif "your name" in user or "who are you" in user:
        print("Bot: I am a Rule-Based Chatbot created using Python.")

    # User name
    elif "my name is" in user:
        name = user.replace("my name is", "").strip()
        print(f"Bot: Nice to meet you, {name.title()}!")

    # Age
    elif "your age" in user or "how old are you" in user:
        print("Bot: I don't have an age. I was created recently.")

    # Time
    elif "time" in user:
        from datetime import datetime
        current_time = datetime.now().strftime("%I:%M %p")
        print(f"Bot: Current time is {current_time}")

    # Date
    elif "date" in user:
        from datetime import datetime
        current_date = datetime.now().strftime("%d-%m-%Y")
        print(f"Bot: Today's date is {current_date}")

    # AI
    elif "ai" in user or "artificial intelligence" in user:
        print("Bot: AI is the simulation of human intelligence by machines.")

    # Python
    elif "python" in user:
        print("Bot: Python is a popular programming language used in AI, Web Development, Data Science and more.")

    # Internship
    elif "internship" in user:
        print("Bot: Internships help you gain practical experience and improve your skills.")

    # College
    elif "college" in user:
        print("Bot: College is a great place to learn, build projects and grow your career.")

    # Study Tips
    elif "study" in user:
        print("Bot: Study consistently, practice coding daily and work on projects.")

    # Programming
    elif "programming" in user or "coding" in user:
        print("Bot: Coding becomes easier with regular practice.")

    # Weather
    elif "weather" in user:
        print("Bot: Sorry, I cannot check live weather.")

    # Joke
    elif "joke" in user:
        print("Bot: Why do programmers prefer dark mode? Because light attracts bugs!")

    # Motivation
    elif "motivate" in user or "motivation" in user:
        print("Bot: Success is the sum of small efforts repeated every day.")

    # Help
    elif "help" in user:
        print("""
Bot: I can answer questions about:
- Greetings
- AI
- Python
- Coding
- College
- Internship
- Date & Time
- Motivation
- Jokes
""")

    # Thanks
    elif "thank you" in user or "thanks" in user:
        print("Bot: You're welcome!")

    # Bye
    elif user == "bye":
        print("Bot: Goodbye! Have a wonderful day.")
        break

    # Unknown
    else:
        print("Bot: Sorry, I didn't understand that. Try asking something else.")
