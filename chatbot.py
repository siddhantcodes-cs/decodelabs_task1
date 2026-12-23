"""
Rule-Based AI Chatbot - DecodeLabs Project 1
A beginner-friendly chatbot built using if-elif-else decision logic
and a continuous conversation loop. No external libraries required.
"""

import random
from datetime import datetime


BOT_NAME = "Nova"


def get_response(user_input):
    """Return a predefined response based on the user's message."""
    message = user_input.lower().strip()
    message = message.replace("?", "").replace("!", "").replace(".", "").replace(",", "")

    # Exit commands are handled by the main loop.
    if message in ["hi", "hello", "hey", "good morning", "good afternoon", "good evening"]:
        return random.choice([
            f"Hello! I'm {BOT_NAME}. How can I help you today?",
            "Hey there! Nice to meet you.",
            "Hi! What would you like to talk about?"
        ])

    elif "how are you" in message or "how are u" in message:
        return "I'm doing great! Thanks for asking. How are you?"

    elif "your name" in message or "who are you" in message:
        return f"I'm {BOT_NAME}, a simple rule-based AI chatbot."

    elif "what can you do" in message or "help" == message:
        return ("I can chat with you, tell you the time and date, "
                "share a fun fact, and answer a few common questions.")

    elif "time" in message:
        return "The current time is " + datetime.now().strftime("%I:%M %p") + "."

    elif "date" in message or "day is it" in message:
        return "Today's date is " + datetime.now().strftime("%d %B %Y") + "."

    elif "your creator" in message or "who made you" in message:
        return "I was created as a beginner Python project to demonstrate rule-based AI."

    elif "thank" in message:
        return random.choice(["You're welcome!", "No problem!", "Happy to help!"])

    elif "joke" in message:
        return "Why did the computer go to the doctor? Because it had a virus!"

    elif "python" in message:
        return "Python is a popular programming language known for its simple syntax."

    elif "machine learning" in message:
        return "Machine learning is a part of AI where computers learn patterns from data."

    elif "ai" in message or "artificial intelligence" in message:
        return "Artificial Intelligence helps machines perform tasks that usually need human intelligence."

    elif "how old are you" in message:
        return "I don't have an age. I'm a small program, but I'm always ready to chat!"

    elif "good" in message and ("morning" in message or "afternoon" in message or "evening" in message):
        return "Thank you! I hope you have a wonderful day too."

    else:
        return random.choice([
            "I'm not sure I understand. Could you say that another way?",
            "That's interesting! Tell me a little more.",
            "I don't know that yet, but I'm learning how to respond to more topics.",
            "Sorry, I can answer only the topics I have been programmed for. Type 'help' to see what I can do."
        ])


def main():
    """Start and maintain the chatbot conversation."""
    print("=" * 52)
    print(f"             {BOT_NAME} - RULE-BASED AI CHATBOT")
    print("=" * 52)
    print("Bot: Hello! I'm Nova. Type 'help' to see what I can do.")
    print("Bot: Type 'bye', 'exit', or 'quit' whenever you want to stop.")
    print("-" * 52)

    while True:
        user_input = input("You: ").strip()

        if not user_input:
            print("Bot: Please type something so I can respond.")
            continue

        if user_input.lower().strip() in ["bye", "goodbye", "exit", "quit", "stop"]:
            print(f"Bot: Goodbye! It was nice talking to you. Have a great day!")
            break

        response = get_response(user_input)
        print(f"Bot: {response}")


if __name__ == "__main__":
    main()
