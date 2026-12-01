# 💬 Day 2 — Prompt Structure, Python Basics, Error Handling & Chat Loop

**One Person Company · AI Agents Bootcamp 2026 · Aditya University (DoTT)**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![SDK](https://img.shields.io/badge/SDK-OpenAI%20%E2%86%92%20Groq-412991?style=for-the-badge)
![Memory](https://img.shields.io/badge/Memory-Sliding%20Window-0E7C6B?style=for-the-badge)
![Environment](https://img.shields.io/badge/Runs%20on-Google%20Colab-F9AB00?style=for-the-badge&logo=googlecolab&logoColor=white)
![Status](https://img.shields.io/badge/Status-Completed-2EA44F?style=for-the-badge)

---

## 📌 TL;DR (Quick Summary)

Today we learned how chatbots actually keep a conversation going! We:
1. Used the standard **`OpenAI` Python library** to talk to Groq.
2. Organized our prompt neatly using **`ROLE / FACTS / RULES / FORMAT`** (with English + Telugu support).
3. Reviewed essential Python skills (**dictionaries**, **JSON**, and **decorators**).
4. Built an interactive **`while True` chat loop** with **sliding-window memory (`MAX_TURNS = 8`)** and **error handling**.

---

## 📂 Files in This Folder

| File | What It Does |
| :--- | :--- |
| [`agenticAI_Day2.ipynb`](./agenticAI_Day2.ipynb) | Day 2 Colab notebook (OpenAI client, Python/JSON basics, decorator, and interactive chatbot) |
| [`.env.example`](./.env.example) | Template for `GROQ_API_KEY` |
| [`README.md`](./README.md) | These study notes |

---

## 🪜 Step-by-Step Beginner Guide

### Step 1: Using the `OpenAI` Library with Groq
Most AI companies follow the same message format created by OpenAI. By changing just one setting—`base_url="https://api.groq.com/openai/v1"`—we can use the official `openai` library while Groq runs the model for free.

### Step 2: Better Prompts (`ROLE / FACTS / RULES / FORMAT`)
Instead of writing one messy paragraph of instructions, we split our `SYSTEM` prompt into 4 clear sections:
1. **`ROLE`**: Who the bot is (*friendly assistant for Sweet Crumbs Home Bakery*).
2. **`FACTS`**: Menu prices (`Plum cake Rs 500`, `Chocolate cake Rs 650`, `Cupcake Rs 80`), 24-hour notice, eggless options.
3. **`RULES`**: Never promise a delivery time; if not in `FACTS`, say *"I'll check with the owner."*
4. **`FORMAT`**: Under 50 words, friendly, reply in **English or Telugu** matching the customer.

We also printed `response.usage` to see **prompt tokens** (words sent in), **completion tokens** (words generated), and speed.

### Step 3: Python Essentials Every AI Builder Needs
Before building real agents, we practiced 3 everyday Python tools:

1. **Dictionaries (`dict`) & Safe `.get()`:**
   ```python
   MENU = {"plum cake": 500, "chocolate cake": 650, "cupcake": 80}
   MENU.get("donut", "donuts not available")
   ```
   - `MENU["donut"]` would **crash** your app with a `KeyError` because `"donut"` is not on the menu.
   - `MENU.get("donut", "donuts not available")` safely returns a polite message without crashing!

2. **JSON (`json.dumps` & `json.loads`):**
   - AI APIs send data across the internet as **JSON text**.
   - `json.dumps(order)` turns a Python `dict` → JSON string (to send or save).
   - `json.loads(text)` turns a JSON string → back into a Python `dict`.

3. **Functions & `@log_call` Decorator:**
   - A **decorator** (`@log_call`) wraps around a function like `get_price("cupcake", 6)` so every time it runs, it prints `[log] get_price('cupcake', 6) -> 480`.
   - This makes debugging much easier when an AI starts calling functions later.

### Step 4: Giving the Bot Short-Term Memory (`MAX_TURNS = 8`)
LLMs have **no built-in memory**—every time you call the API, it forgets everything unless you send the previous chat messages again!
- We store messages in a list called `history`.
- If a chat gets very long, sending 100+ old messages wastes money and slows down the AI.
- So we keep a **sliding window**:
  ```python
  recent = [history[0]] + history[1:][-MAX_TURNS:]
  ```
  This **always keeps `history[0]`** (the `SYSTEM` rules!) plus only the **last 8 messages**.

### Step 5: Graceful Error Handling
Internet connections drop and free APIs sometimes say "too many requests":
- `except RateLimitError:` → *"We're a little busy. Please try again in a minute."*
- `except APIConnectionError:` → *"I can't reach the server right now. Please try again shortly."*
Instead of crashing with ugly red Python errors, the customer sees a polite message.

---

## 📖 Key Terms to Remember

| Term | Simple Meaning |
| :--- | :--- |
| **`base_url`** | The web address where the `OpenAI` library sends requests (Groq's server here) |
| **Token** | A small chunk of a word (~¾ of an English word) that LLMs read and count |
| **`.get(key, default)`** | Safe dictionary lookup that never crashes if a key is missing |
| **JSON** | Standard text format (`{"key": "value"}`) used to share data between apps |
| **Decorator (`@log_call`)** | A wrapper that adds extra behavior (like logging) around a function |
| **Sliding Window** | Keeping only the latest `N` chat messages so memory doesn't grow forever |

---

## ▶️ How to Run (For Quick Recheck)

1. Open [`agenticAI_Day2.ipynb`](./agenticAI_Day2.ipynb) in Google Colab with `GROQ_API_KEY` saved in Secrets.
2. Run all cells.
3. In the final chat cell, type messages to test if it remembers your name, and type `bye` (or `exit` / `quit`) to stop the loop.
