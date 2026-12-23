# Nova — Rule-Based AI Chatbot

**DecodeLabs Industrial Training — Project 1**

## Project overview
Nova is a simple rule-based chatbot built with Python. It responds to predefined messages using `if`, `elif`, and `else` conditions. A `while` loop keeps the conversation running until the user enters an exit command.

## Requirements covered
- Handles greetings such as `hello`, `hi`, and `good morning`.
- Handles exit commands: `bye`, `goodbye`, `exit`, `quit`, and `stop`.
- Uses if-elif-else decision logic for responses.
- Runs continuously in a loop.
- Includes additional responses for help, name, time, date, Python, AI, machine learning, thanks, and jokes.
- Handles empty input and unknown messages.

## Technology
- Python 3
- Python standard library only (`random`, `datetime`)
- No installation of third-party packages is required.

## How to run
1. Install Python 3 from https://www.python.org/ if it is not already installed.
2. Extract the ZIP file.
3. Open a terminal in the project folder.
4. Run:

   ```bash
   python chatbot.py
   ```

   On some systems, use:

   ```bash
   python3 chatbot.py
   ```

5. Start chatting with Nova. Type `help` for supported topics and `bye` to exit.

## Example conversation

```text
Nova - RULE-BASED AI CHATBOT
Bot: Hello! I'm Nova. Type 'help' to see what I can do.
You: hello
Bot: Hey there! Nice to meet you.
You: what is AI?
Bot: Artificial Intelligence helps machines perform tasks that usually need human intelligence.
You: tell me a joke
Bot: Why did the computer go to the doctor? Because it had a virus!
You: bye
Bot: Goodbye! It was nice talking to you. Have a great day!
```

## How it works
1. The program displays a welcome message.
2. The `while True` loop asks the user for input repeatedly.
3. The input is converted to lowercase and cleaned.
4. An `if-elif-else` chain checks for known words or phrases.
5. The matching predefined response is displayed.
6. If the input is an exit command, `break` stops the loop.

## Customization
Add more `elif` conditions inside `get_response()` to teach Nova new responses. Keep more specific conditions before broader keyword checks.

## Project files
- `chatbot.py` — complete chatbot source code.
- `README.md` — setup and usage instructions.
- `PROJECT_REPORT.md` — short project report for submission.
- `test_chatbot.py` — basic automated tests.
