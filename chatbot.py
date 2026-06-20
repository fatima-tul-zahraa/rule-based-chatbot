"""
Project 1: Rule-Based AI Chatbot
DecodeLabs Industrial Training Kit | Batch 2026

Goal: A chatbot that responds to predefined user inputs using
if-else / dictionary logic, running in a continuous loop.

Author: Fatima Tul Zahra (Fizz)
"""

import random
from datetime import datetime


# ---------------------------------------------------------
# PHASE 2: KNOWLEDGE BASE
# A dictionary acts as our "brain". Each key is a possible
# user intent, each value is the bot's reply (or a list of
# replies, so it doesn't sound robotic every single time).
# ---------------------------------------------------------
responses = {
    "hello": ["Hi there! How can I help you today?", "Hello! Good to see you."],
    "hi": ["Hey! What's up?", "Hi! How can I assist you?"],
    "how are you": ["I'm just a bunch of if-else statements, but I'm doing great! How about you?"],
    "what is your name": ["I'm ChatBot-1, DecodeLabs' Project 1 creation."],
    "who made you": ["I was built as part of the DecodeLabs AI Internship, Project 1."],
    "what can you do": ["Right now I can chat using simple rules. Try asking me the time or telling me a joke request!"],
    "joke": ["Why do programmers prefer dark mode? Because light attracts bugs!"],
    "time": [],  # handled specially below (dynamic content)
    "thank you": ["You're welcome!", "Anytime!"],
    "thanks": ["No problem!", "Glad I could help."],
    "bye": ["Goodbye! Have a great day."],
}

# Default fallback message when no rule matches
FALLBACK = "I do not understand that yet. Try saying 'hello', 'joke', or 'time'."

# Words that will end the conversation loop
EXIT_COMMANDS = {"exit", "quit", "bye", "stop"}


def sanitize(raw_input: str) -> str:
    """
    PHASE 1: INPUT SANITIZATION
    Real users type 'Hello', 'HELLO', '  hello  ' etc.
    We normalize everything to lowercase + stripped text
    so our dictionary lookup works reliably.
    """
    return raw_input.lower().strip()


def get_response(user_input: str) -> str:
    """
    PHASE 3: THE LOGIC SKELETON
    Looks up the cleaned input in our dictionary.
    Uses .get() so lookup + fallback happens in ONE atomic step
    instead of a long, slow if-elif ladder.
    """
    # Dynamic / special-case intent: current time
    if user_input == "time":
        return f"The current time is {datetime.now().strftime('%H:%M:%S')}."

    if user_input in responses and responses[user_input]:
        return random.choice(responses[user_input])

    return FALLBACK


def chat():
    """
    PHASE 4: THE INFINITE LOOP (The Heartbeat)
    Keeps the conversation alive until the user issues
    a kill command (exit/quit/bye/stop).
    """
    print("=" * 50)
    print(" ChatBot-1 | DecodeLabs Project 1")
    print(" Type 'exit' anytime to end the chat.")
    print("=" * 50)

    while True:
        raw = input("\nYou: ")
        clean = sanitize(raw)

        if clean in EXIT_COMMANDS:
            print("Bot: Goodbye! Thanks for chatting.")
            break  # KILL COMMAND -> exits the while loop

        reply = get_response(clean)
        print(f"Bot: {reply}")


if __name__ == "__main__":
    chat()
