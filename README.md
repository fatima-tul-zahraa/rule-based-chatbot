# Project 1: Rule-Based AI Chatbot

DecodeLabs Industrial Training Kit | AI Internship | Batch 2026

## Overview

A simple rule-based chatbot built in pure Python (no external AI libraries).
It demonstrates **control flow and decision-making logic** — the foundation
every AI system is built on before introducing machine learning.

This is **Project 1** of a 3-project internship series:
- **Project 1 (this repo):** Rule-Based AI Chatbot — exact-match logic
- **Project 2:** Data Classification using KNN (Iris dataset)
- **Project 3:** AI Recommendation Logic using TF-IDF & Cosine Similarity

## How It Works

The bot follows the **Input → Process → Output (IPO)** model:

1. **Input & Sanitization** — user text is lowercased and stripped of
   whitespace, so `"Hello"`, `"hello "`, and `"HELLO"` are all treated
   the same.
2. **Process (Logic Skeleton)** — the cleaned input is looked up in a
   Python dictionary (`responses`). Using `.get()` instead of a long
   `if-elif` chain means lookup is **O(1)** instead of **O(n)**.
3. **Output** — a matching reply is returned, or a fallback message if
   no rule matches.
4. **Loop** — the whole process runs inside a `while True` loop until the
   user types an exit command (`exit`, `quit`, `bye`, `stop`).

## Features

- ✅ Continuous input loop
- ✅ Case-insensitive, whitespace-tolerant input handling
- ✅ Dictionary-based knowledge base with 10+ intents
- ✅ Randomized replies (so the bot doesn't sound robotic)
- ✅ One dynamic intent (`time`) showing real-time data
- ✅ Default fallback response for unrecognized input
- ✅ Clean exit strategy

## Requirements

- Python 3.7+
- No external libraries needed (uses only `random` and `datetime` from
  the standard library)

## How to Run

```bash
python chatbot.py
```

Then just type naturally:

```
You: hello
Bot: Hi there! How can I help you today?

You: joke
Bot: Why do programmers prefer dark mode? Because light attracts bugs!

You: exit
Bot: Goodbye! Thanks for chatting.
```

## Supported Intents

| You can say... | Bot responds with... |
|---|---|
| `hello` / `hi` | A greeting |
| `how are you` | A status reply |
| `what is your name` | Bot's identity |
| `who made you` | Origin story |
| `what can you do` | Capabilities |
| `joke` | A programming joke |
| `time` | The current system time |
| `thank you` / `thanks` | Acknowledgement |
| `bye` / `exit` / `quit` / `stop` | Ends the chat |
| *(anything else)* | Fallback message |

## Project Structure

```
project1-chatbot/
├── chatbot.py      # Main chatbot logic
└── README.md       # This file
```

## Key Concepts Demonstrated

- **Control flow** — loops, conditionals
- **Dictionaries / Hash Maps** — O(1) lookup vs O(n) if-elif chains
- **Input sanitization** — normalizing user data
- **Fallback design** — graceful handling of unknown input
- **Why this matters:** Rule-based logic like this is the same
  "white box" guardrail layer (deterministic, traceable, zero
  hallucination risk) used in production AI systems, e.g. frameworks
  like NVIDIA NeMo Guardrails, sitting on top of probabilistic LLMs.

---
*Built as part of the DecodeLabs AI Engineering Internship.*
