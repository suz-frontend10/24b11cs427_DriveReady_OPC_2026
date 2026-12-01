# 📚 Day 5 — RAG with ChromaDB & Per-Customer Thread Memory

**One Person Company · AI Agents Bootcamp 2026 · Aditya University (DoTT)**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![RAG](https://img.shields.io/badge/RAG-ChromaDB-FF6F00?style=for-the-badge)
![Memory](https://img.shields.io/badge/Memory-InMemorySaver-0E7C6B?style=for-the-badge)
![Environment](https://img.shields.io/badge/Runs%20on-Google%20Colab-F9AB00?style=for-the-badge&logo=googlecolab&logoColor=white)
![Status](https://img.shields.io/badge/Status-Completed-2EA44F?style=for-the-badge)

---

## 📌 TL;DR (Quick Summary)

Today we solved two real-world problems: **how to give an agent lots of business rules without bloating the prompt**, and **how to talk to multiple customers at the same time without mixing up their chats**. We:
1. Stored **12 Sweet Crumbs policies** inside **ChromaDB** (a searchable vector database).
2. Created a `search_faq` tool so the agent looks up policies only when needed (**RAG**).
3. Added **`InMemorySaver()`** + **`thread_id`** so Ravi's chat and Sravani's chat stay completely separate!

---

## 📂 Files in This Folder

| File | What It Does |
| :--- | :--- |
| [`agenticAI_Day5.ipynb`](./agenticAI_Day5.ipynb) | Day 5 Colab notebook (standalone) with ChromaDB FAQ search and multi-user thread memory |
| [`.env.example`](./.env.example) | Template for `GROQ_API_KEY` |
| [`README.md`](./README.md) | These study notes |

---

## 🪜 Step-by-Step Beginner Guide

### Step 1: What is RAG (Retrieval-Augmented Generation)?
Imagine a bakery has 50 rules: delivery charges, UPI rules, cancellations, allergies, fridge storage, free candles, cake messages, etc.
- If you paste all 50 rules into `SYSTEM`, the prompt gets huge, slow, and expensive—and the AI may miss details!
- **RAG** works like an **open-book exam**:
  1. Store all 12 facts in a **vector database** (`chromadb`, collection `"sweet_crumbs_faq"`).
  2. When a customer asks a question, search the database for the **3 closest matching facts**.
  3. Hand only those 3 facts to the AI so it answers accurately!

### Step 2: Semantic Search (Search by Meaning, Not Just Exact Words)
When we store `FAQS` in ChromaDB using `faq.upsert(...)`:
- Even if a customer asks *"Can you send the cake to my house?"* (without ever saying the word `"delivery"`), ChromaDB understands the **meaning** is similar to delivery/orders and fetches the relevant policies!
- Turning that search into `@tool def search_faq(question: str)` lets the agent search policies automatically whenever needed.

### Step 3: Separate Memory for Each Customer (`InMemorySaver` + `thread_id`)
On Day 4, everyone shared one `history` list—if Ravi and Sravani texted at the same time, the bot would confuse their names!

Now we pass a **checkpointer** when building the agent:
```python
agent = create_agent(
    model=llm,
    tools=[get_price, is_open, log_order, search_faq],
    system_prompt=SYSTEM,
    checkpointer=InMemorySaver(),
)
```
And whenever a customer messages, we pass their unique **`thread_id`**:
```python
config = {"configurable": {"thread_id": "ravi"}}
```
- **What happens in our demo:**
  1. `chat("ravi", ...)` → Ravi mentions his Rs 1,300 order.
  2. `chat("ravi", ...)` → Ravi asks if plum cake has nuts (`search_faq` finds *"Plum cake contains nuts..."*).
  3. `chat("sravani", ...)` → Sravani asks about cancellation (saved in `"sravani"`, completely separate from Ravi!).
  4. `chat("ravi", "What's my name, and will I pay for delivery?")` → Because of `thread_id="ravi"` + `search_faq`, the bot remembers his name is **Ravi** *and* tells him delivery is **free** because his order (Rs 1,300) is over Rs 1,000!

---

## 📖 Key Terms to Remember

| Term | Simple Meaning |
| :--- | :--- |
| **RAG** | Retrieval-Augmented Generation — looking up facts first, then answering |
| **Vector Database (`ChromaDB`)** | A database that finds text by *meaning* rather than exact keyword match |
| **`upsert`** | "Update or Insert" — adds new items or updates existing ones without duplicates |
| **Checkpointer (`InMemorySaver`)** | Saves conversation state automatically in memory |
| **`thread_id`** | A unique label (like `"ravi"` or `"sravani"`) keeping each user's chat separate |

---

## ▶️ How to Run (For Quick Recheck)

1. Open [`agenticAI_Day5.ipynb`](./agenticAI_Day5.ipynb) in Google Colab with `GROQ_API_KEY` in Secrets.
2. Run all cells.
3. Notice how the first ChromaDB run downloads a small local embedding model (`all-MiniLM-L6-v2`) automatically, then answers Ravi and Sravani separately.
