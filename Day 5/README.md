# 📚 Day 5 — RAG with ChromaDB & Per-Customer Thread Memory

**One Person Company · AI Agents Bootcamp 2026 · Aditya University (DoTT)**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![RAG](https://img.shields.io/badge/RAG-ChromaDB-FF6F00?style=for-the-badge)
![Memory](https://img.shields.io/badge/Memory-InMemorySaver-0E7C6B?style=for-the-badge)
![Environment](https://img.shields.io/badge/Runs%20on-Google%20Colab-F9AB00?style=for-the-badge&logo=googlecolab&logoColor=white)
![Status](https://img.shields.io/badge/Status-Completed-2EA44F?style=for-the-badge)

---

## 📌 TL;DR

Stored **12 bakery policy FAQs** inside a **ChromaDB vector database** (`sweet_crumbs_faq`), turned policy lookup into a `@tool` called `search_faq`, and added **`InMemorySaver()`** so each customer (`thread_id="ravi"` vs `thread_id="sravani"`) keeps their own private conversation memory.

---

## 📂 Files in This Folder

| File | Purpose |
| :--- | :--- |
| [`agenticAI_Day5.ipynb`](./agenticAI_Day5.ipynb) | Day 5 Colab notebook (standalone) with ChromaDB RAG + `InMemorySaver` thread memory |
| [`.env.example`](./.env.example) | Template for `GROQ_API_KEY` |
| [`README.md`](./README.md) | Detailed, simple-language notes for Day 5 |

---

## 📖 Detailed Concepts (In Simple Language)

### 1. Why RAG Beats Cramming Everything Into the Prompt
- If a business has 12, 50, or 500 rules (delivery zones, UPI advance, cancellation, allergens, photo cakes, candles, storage...), putting them all into `SYSTEM` makes the prompt huge, slow, and expensive.
- **RAG (Retrieval-Augmented Generation)** stores all 12 FAQs in **ChromaDB**.
- When a customer asks *"Does the plum cake have nuts?"*, `search_faq` searches by **meaning** (not just exact words) and pulls back only the top 3 matching facts.

### 2. Separate Conversations with `thread_id` (`InMemorySaver`)
- On Day 4, one global `history` list mixed every customer into one chat.
- By compiling `create_agent(..., checkpointer=InMemorySaver())` and passing:
  ```python
  config = {"configurable": {"thread_id": "ravi"}}
  ```
  LangGraph automatically saves and loads each customer's chat separately:
  - Ravi asks about delivery for his Rs 1,300 order and nut allergies.
  - Sravani asks about cancellation timing in her own `"sravani"` thread.
  - Ravi comes back and asks *"What's my name, and will I pay for delivery?"* — the agent remembers both his name (**Ravi**) and his **Rs 1,300 order** (free delivery!).
