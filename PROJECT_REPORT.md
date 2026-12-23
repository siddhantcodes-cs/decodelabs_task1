# Project Report: Rule-Based AI Chatbot

**Project:** Project 1 — Rule-Based AI Chatbot  
**Training kit:** DecodeLabs Industrial Training Kit, Batch 2026  
**Language:** Python 3  
**Project type:** Beginner-level Artificial Intelligence

## 1. Aim
To create a simple rule-based chatbot that responds to predefined user inputs using conditional statements and runs continuously until the user chooses to exit.

## 2. Introduction
A rule-based chatbot is a program that gives responses according to rules written by the programmer. It does not learn from data. It checks the user's message and selects a response using conditions.

## 3. Objectives
- Understand basic chatbot logic.
- Use `if`, `elif`, and `else` statements.
- Use a loop to continue a conversation.
- Handle greetings and exit commands.
- Practice input handling and string operations.

## 4. Tools and technologies
- Python 3
- Built-in `random` module for choosing between predefined responses.
- Built-in `datetime` module for date and time responses.
- Any Python editor or terminal.

## 5. Working
First, the chatbot displays a welcome message. It then takes input from the user inside a `while` loop. The input is converted to lowercase so that messages with different capitalization can be handled. The program checks the input using `if-elif-else` conditions and displays the matching response. If the user enters `bye`, `exit`, `quit`, or another exit command, the loop ends.

## 6. Main features
1. Greeting responses.
2. Exit command handling.
3. Help and chatbot identity responses.
4. Basic responses about Python, AI, and machine learning.
5. Date and time responses.
6. Joke and thank-you responses.
7. Fallback response for unknown messages.

## 7. Concepts used
- **Input:** `input()` accepts a message from the user.
- **String handling:** `lower()` and `strip()` normalize the message.
- **Conditional statements:** `if`, `elif`, and `else` choose a response.
- **Loop:** `while True` keeps the conversation active.
- **Break:** `break` ends the loop when an exit command is entered.
- **Functions:** `get_response()` and `main()` organize the program.

## 8. Sample output
```text
Bot: Hello! I'm Nova. Type 'help' to see what I can do.
You: hi
Bot: Hello! I'm Nova. How can I help you today?
You: what is machine learning
Bot: Machine learning is a part of AI where computers learn patterns from data.
You: bye
Bot: Goodbye! It was nice talking to you. Have a great day!
```

## 9. Limitations
- The chatbot can respond only to the rules programmed into it.
- It does not understand the meaning of every sentence.
- It does not learn automatically from previous conversations.
- Similar words outside its predefined rules may receive a fallback response.

## 10. Future scope
More rules, languages, topics, a graphical interface, and a database of responses can be added in future versions.

## 11. Conclusion
The project demonstrates the basic working of a rule-based AI chatbot. It uses conditional logic to select responses and a continuous loop to support a conversation. It provides practical experience with control flow and basic AI concepts.
