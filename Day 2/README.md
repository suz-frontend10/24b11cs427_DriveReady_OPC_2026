# Day 2 — Prompt Structure, Python Basics & Chat Loop

Built an interactive chatbot loop with structured prompts, short-term memory, and error handling.

## What's Covered

- Using the `OpenAI` Python SDK with Groq's `base_url`
- Structuring prompts with `ROLE / FACTS / RULES / FORMAT` (English & Telugu)
- Python basics for agents: safe `dict.get()`, JSON (`dumps`/`loads`), and `@log_call` decorator
- `while True` chat loop with sliding-window memory (`MAX_TURNS = 8`) and API error handling

## Files

- [`agenticAI_Day2.ipynb`](./agenticAI_Day2.ipynb) — Google Colab notebook
- [`.env.example`](./.env.example) — Template for `GROQ_API_KEY`

## How to Run

1. Open [`agenticAI_Day2.ipynb`](./agenticAI_Day2.ipynb) in Google Colab with `GROQ_API_KEY` in **Secrets**.
2. Run all cells and test the chat loop (type `bye`, `exit`, or `quit` to stop).
