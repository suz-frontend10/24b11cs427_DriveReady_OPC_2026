# 💬 Day 2 — Prompt Structure, Python Basics, Error Handling & Chat Loop

**One Person Company · AI Agents Bootcamp 2026 · Aditya University (DoTT)**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![SDK](https://img.shields.io/badge/SDK-OpenAI%20%E2%86%92%20Groq-412991?style=for-the-badge)
![Memory](https://img.shields.io/badge/Memory-Sliding%20Window-0E7C6B?style=for-the-badge)
![Environment](https://img.shields.io/badge/Runs%20on-Google%20Colab-F9AB00?style=for-the-badge&logo=googlecolab&logoColor=white)
![Status](https://img.shields.io/badge/Status-Completed-2EA44F?style=for-the-badge)

---

## 📌 TL;DR

Used the standard **OpenAI Python client** pointed at Groq's URL, wrote a structured `ROLE / FACTS / RULES / FORMAT` prompt (supporting English & Telugu), practiced **Python dictionaries & JSON**, built a `@log_call` decorator, added API error handling, and created a multi-turn **chatbot loop** with an 8-message sliding memory window.

---

## 📂 Files in This Folder

| File | Purpose |
| :--- | :--- |
| [`agenticAI_Day2.ipynb`](./agenticAI_Day2.ipynb) | Day 2 Colab notebook with OpenAI client, JSON/dict warm-up, decorator, and chat loop |
| [`.env.example`](./.env.example) | Template for `GROQ_API_KEY` |
| [`README.md`](./README.md) | Detailed, simple-language notes for Day 2 |

---

## 📖 Detailed Concepts (In Simple Language)

### 1. Using the `OpenAI` Client with Groq
Many AI providers share the same API format as OpenAI. By passing `base_url="https://api.groq.com/openai/v1"`, we can use the official `openai` library while Groq runs the model (`openai/gpt-oss-120b`).

### 2. Structured System Prompts (`ROLE / FACTS / RULES / FORMAT`)
Splitting instructions into four labeled blocks makes the AI much easier to control:
- **ROLE:** Friendly assistant for Sweet Crumbs Home Bakery.
- **FACTS:** Menu prices (`Plum cake Rs 500`, `Chocolate cake Rs 650`, `Cupcake Rs 80`), 24 hours' notice, eggless options.
- **RULES:** Never promise delivery times; if not in FACTS, say *"I'll check with the owner."*
- **FORMAT:** Under 50 words, friendly, English or Telugu matching the customer.

We also printed `response.usage` to see how many prompt tokens, completion tokens, and milliseconds each call took.

### 3. Python Dictionaries, Safe `.get()`, and JSON
- **`MENU.get("donut", "donuts not available")`**: Safely checks if an item exists without crashing the program with a `KeyError`.
- **`json.dumps()` & `json.loads()`**: Converts a Python `dict` into a text string (for APIs or saving) and converts it back into a `dict`.
- **`@log_call` Decorator**: Wraps `get_price(item, qty)` so every call automatically prints its inputs and return value—very handy for debugging agents!

### 4. Multi-Turn Chat Loop with `MAX_TURNS = 8` & Error Handling
- A list called `history` stores every `user` and `assistant` message.
- Sending `[history[0]] + history[1:][-MAX_TURNS:]` always keeps the `system` rules at the top plus the **latest 8 messages** so conversations don't overflow the model's context window.
- `try / except` catches `RateLimitError` and `APIConnectionError` so the bot replies politely instead of crashing.
