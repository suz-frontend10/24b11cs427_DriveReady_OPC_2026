# Day 1 — How LLMs Work & Your First API Call

Built a basic assistant for **Sweet Crumbs Home Bakery** using the Groq API and Prompt Guard.

## What's Covered

- Connecting to Groq with `ChatGroq` (`temperature=0` for consistent replies)
- Controlling bot behavior using a `SYSTEM` prompt (Facts, Rules, Format)
- Detecting prompt injection attacks with `meta-llama/llama-prompt-guard-2-22m`

## Files

- [`agenticAI_Day1.ipynb`](./agenticAI_Day1.ipynb) — Google Colab notebook
- [`.env.example`](./.env.example) — Template for `GROQ_API_KEY`

## How to Run

1. Open [`agenticAI_Day1.ipynb`](./agenticAI_Day1.ipynb) in Google Colab.
2. Add `GROQ_API_KEY` in Colab **Secrets**.
3. Run all cells top to bottom.
