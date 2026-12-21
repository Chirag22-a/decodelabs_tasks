# LogicBot · Rule-Based Chatbot

**[Open LogicBot live ↗](https://project-1-rule-based-chatbot.vercel.app/)** · [All four projects](../README.md)

LogicBot runs in the browser or the terminal. It matches each message to a preset reply using Python rules and a dictionary.

## Requirements

- Python 3.10 or newer
- The terminal chatbot uses only the standard library. The web app uses Flask.

## Run it

Open a terminal in this folder and run:

```powershell
py chatbot.py
```

If the `py` command is unavailable, use:

```powershell
python chatbot.py
```

## Features

- A continuous `while` loop for conversation
- Case, surrounding whitespace, punctuation, and repeated-space normalization
- Eight response intents: greetings, identity, capabilities, wellbeing, AI,
  machine learning, project information, gratitude, plus a joke response
- A fallback for messages the bot does not recognize
- Clean exit with `bye`, `goodbye`, `exit`, or `quit`
- An explicit `if`/`else` response path and dictionary `.get()` lookup

## Example

```text
LogicBot: Hello! I'm LogicBot. Type 'help' to see what I can answer.
LogicBot: Type 'bye', 'goodbye', 'exit', or 'quit' to end the chat.
You:   HELLO!!
LogicBot: Hi there! How can I help you today?
You: What is AI?
LogicBot: AI is the field of building computer systems that perform tasks associated with human intelligence.
You: exit
LogicBot: Goodbye! It was nice chatting with you.
```

Try an unrecognized question too; the bot will show its fallback response and
continue listening.

## Project checklist

- [x] Continuous input loop and clean exit
- [x] Input normalization and more than five response intents
- [x] Dictionary lookup and fallback response
- [x] Published the [project source](https://github.com/Chirag22-a/decodelabs_tasks/tree/main/project-1-rule-based-chatbot) and the live chatbot.
