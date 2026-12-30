# Rule Based Chatbot

A small console chatbot that answers from a fixed set of rules. It runs on
plain Python with no API, no internet connection and no extra packages.

Type something, get a reply. If it does not recognise the message, it picks
one of a few polite fallback lines.

## Features

- Greets you back on hello, hi, hey, namaste
- Answers a handful of common questions: name, who made you, help, time, date
- Tells a joke
- Says thanks back
- Random fallback replies when it does not understand the message
- Ignores punctuation and capital letters, so "Hello!" and "hello" both work
- Tells you to say something if you press Enter on an empty line
- Stops on bye, goodbye, exit, quit or stop

## Requirements

Python 3.6 or newer. Uses only the standard library.

## Usage

```
python chatbot.py
```

Then just type. A sample conversation:

```
Chatty is ready. Type 'help' for ideas, 'bye' to leave.

You: hello
Chatty: Hi! How can I help you?

You: how are you
Chatty: I'm fine, thanks! How about you?

You: what is your name
Chatty: I am Chatty, a rule based chatbot.

You: help
Chatty: You can try: hello, how are you, what is your name, who made you, time, date, joke, bye

You: time
Chatty: The time right now is 07:46 AM.

You: joke
Chatty: Why do programmers prefer dark mode? Because light attracts bugs.

You: bye
Chatty: Goodbye! Have a nice day.
```

## How it works

| Function | Purpose |
| --- | --- |
| `clean()` | Lowercases the message and strips punctuation |
| `reply_to()` | Picks a reply using an `if` / `elif` chain |
| `main()` | Reads input in a loop until the user says bye |

The messages it understands live in two tuples, `GREETINGS` and `BYE_WORDS`,
so adding a new greeting means editing one line.

Anything the `if` / `elif` chain does not match falls through to the `else`
branch, which picks a random line from `FALLBACKS`.

## Concepts used

`if` / `elif` / `else`, functions, `while` loop, `input()` and `print()`,
tuples, `random.choice`, string methods (`lower`, `strip`), and `datetime`
for the time and date replies.

## Possible extensions

- Remember the last few messages and refer back to them
- Add a small quiz mode with a score
- Save the conversation to a text file
- Load the replies from a JSON file instead of hardcoding them
