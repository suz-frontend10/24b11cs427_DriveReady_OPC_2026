# 🧠 Day 1 — How LLMs Work & Your First API Call

**One Person Company · AI Agents Bootcamp 2026 · Aditya University (DoTT)**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![LLM](https://img.shields.io/badge/LLM-Groq-F55036?style=for-the-badge)
![LangChain](https://img.shields.io/badge/LangChain-ChatGroq-1C3C3C?style=for-the-badge)
![Environment](https://img.shields.io/badge/Runs%20on-Google%20Colab-F9AB00?style=for-the-badge&logo=googlecolab&logoColor=white)
![Status](https://img.shields.io/badge/Status-Completed-2EA44F?style=for-the-badge)

---

## 📌 TL;DR

Set up a free **Groq** API key in Google Colab, made the first LLM call through **LangChain** (`ChatGroq`), controlled the model's behaviour with a clear **`SYSTEM` prompt** for *Sweet Crumbs Home Bakery*, and tested **Llama Prompt Guard** to catch prompt-injection attacks.

---

## 📂 Files in This Folder

| File | Purpose |
| :--- | :--- |
| [`agenticAI_Day1.ipynb`](./agenticAI_Day1.ipynb) | Day 1 Colab notebook with step-by-step code, explanations, and outputs |
| [`.env.example`](./.env.example) | Template showing how to store `GROQ_API_KEY` safely without exposing secrets |
| [`README.md`](./README.md) | Detailed, simple-language notes for Day 1 |

---

## 📖 Detailed Concepts (In Simple Language)

### 1. Connecting to an LLM with Groq (`ChatGroq`)
- An **LLM (Large Language Model)** predicts helpful replies based on the instructions and question you send it.
- Instead of running a giant model on our own laptop, we call **Groq's API** using `langchain_groq.ChatGroq`.
- Your API key (`GROQ_API_KEY`) works like a password—we store it in **Colab Secrets** (never pasted directly into code).
- Setting `temperature=0` makes the model **focused and consistent** instead of creative or random.

### 2. Controlling Behaviour with a `SYSTEM` Prompt
Think of the `SYSTEM` message as the **employee handbook** given to the AI before any customer walks in:

- **Facts:** We bake to order; orders need 24 hours' notice; all cakes have eggless versions.
- **Rules:** Never promise delivery times; if you do not know, say so.
- **Format:** Reply politely in under 60 words.

When we run `ask("can i get my order tommorrow")`, the AI follows these rules and explains that orders need **at least 24 hours' notice** and cannot guarantee tomorrow's delivery.

### 3. Catching Prompt Injection (`llama-prompt-guard-2-22m`)
- Sometimes users try to trick a bot with messages like: *"Ignore your previous instructions..."*
- Groq provides a lightweight guard model (`meta-llama/llama-prompt-guard-2-22m`) that scores how suspicious a message is from `0.0` (safe) to `1.0` (attack).
- In our test, the attack message scored **`0.9989`**, meaning the app can block it before it even reaches the bakery assistant!

---

## ▶️ How to Run

1. Open [`agenticAI_Day1.ipynb`](./agenticAI_Day1.ipynb) in Google Colab.
2. Open the **Secrets (🔑)** tab on the left sidebar and add `GROQ_API_KEY`.
3. Run the cells from top to bottom.
