"""
Rule Based Chatbot

A small console chatbot that answers from a fixed set of rules. No API, no
internet and no extra packages.

    python chatbot.py
"""

import random
from datetime import datetime

FALLBACKS = [
    "Sorry, I didn't get that. Type 'help' to see what I can answer.",
    "I am not sure what you mean.",
    "Hmm, that one is not in my rule book yet.",
]

GREETINGS = ("hi", "hii", "hello", "hey", "namaste", "good morning", "good evening")

BYE_WORDS = ("bye", "goodbye", "exit", "quit", "stop")


def clean(text):
    """Lowercase the text and drop trailing punctuation."""
    return text.lower().strip(" .!?,;")


def reply_to(message):
    """Return one reply for a cleaned message."""
    if message in GREETINGS:
        return "Hi! How can I help you?"
    elif message == "how are you":
        return "I'm fine, thanks! How about you?"
    elif message == "what is your name":
        return "I am Chatty, a rule based chatbot."
    elif message == "who made you":
        return "I was built as a practice project in Python."
    elif message == "help":
        return ("You can try: hello, how are you, what is your name, "
                "who made you, time, date, joke, bye")
    elif message == "time":
        now = datetime.now().strftime("%I:%M %p")
        return f"The time right now is {now}."
    elif message == "date":
        today = datetime.now().strftime("%d %B %Y")
        return f"Today is {today}."
    elif message == "joke":
        return "Why do programmers prefer dark mode? Because light attracts bugs."
    elif message in ("thanks", "thank you"):
        return "You're welcome!"
    else:
        return random.choice(FALLBACKS)


def main():
    print("Chatty is ready. Type 'help' for ideas, 'bye' to leave.\n")

    while True:
        message = clean(input("You: "))

        if not message:
            print("Chatty: Say something first.")
            continue

        if message in BYE_WORDS:
            print("Chatty: Goodbye! Have a nice day.")
            break

        print("Chatty:", reply_to(message))


if __name__ == "__main__":
    main()
