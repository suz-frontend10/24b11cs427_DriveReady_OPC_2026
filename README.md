# 🤖 One Person Company — Autonomous AI Agents & Multi-Agent Workforce

### From LLM Fundamentals to an Autonomous, Supervised AI Workforce

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Agentic AI](https://img.shields.io/badge/Agentic%20AI-Multi--Agent-8A2BE2?style=for-the-badge)
![Orchestration](https://img.shields.io/badge/Orchestration-LangGraph-1C3C3C?style=for-the-badge)
![Validation](https://img.shields.io/badge/Validation-Pydantic-E92063?style=for-the-badge)
![Workshop](https://img.shields.io/badge/Workshop-2026-FF6F00?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Days%201--7%20Completed-2EA44F?style=for-the-badge)

**One Person Company · AI Agents Bootcamp 2026 · Aditya University (DoTT)**

---

## 📌 What This Repository Is About

This repository documents my daily hands-on progress through the **7-Day AI Agents Workshop**, where we build a real AI workforce step by step around a single case study: **Sweet Crumbs Home Bakery**.

Instead of keeping raw code without context, every day has its own folder (`Day 1` through `Day 7`) with:
- **Plain-language explanations** of *what* each concept is, *why* we need it, and *how* it works behind the scenes.
- **Ready-to-run notebooks (Days 1–6)** and a **full VS Code project (Day 7)**.
- **Safe secret templates (`.env.example`)** so API keys are never accidentally pushed to GitHub.

---

## 🗂️ Daily Progress (Day 1 to Day 7)

| Day | Title | Key Concepts Learned | Environment | Folder |
| :---: | :--- | :--- | :---: | :---: |
| **Day 1** | How LLMs Work & Your First API Call | Groq API (`ChatGroq`), `SYSTEM` prompt rules, `temperature=0`, Prompt Guard safety | Google Colab | [`Day 1`](./Day%201/README.md) |
| **Day 2** | Prompt Structure, Python Basics & Chat Loop | OpenAI SDK + Groq `base_url`, `ROLE/FACTS/RULES/FORMAT`, `dict`/JSON, `@log_call`, error handling, `MAX_TURNS` memory | Google Colab | [`Day 2`](./Day%202/README.md) |
| **Day 3** | LangChain LCEL Chains & Automated Testing | `ChatPromptTemplate`, `MessagesPlaceholder`, `prompt \| llm \| StrOutputParser()`, CSV test suite | Google Colab | [`Day 3`](./Day%203/README.md) |
| **Day 4** | Tool Calling, Pydantic & Order Logging | `@tool` (`get_price`, `is_open`, `log_order`), Pydantic `Order` validation, `create_agent`, Google Sheets | Google Colab | [`Day 4`](./Day%204/README.md) |
| **Day 5** | RAG with ChromaDB & Thread Memory | Vector database (`chromadb`), `search_faq` tool, `InMemorySaver` per-user `thread_id` memory | Google Colab | [`Day 5`](./Day%205/README.md) |
| **Day 6** | Multi-Agent Intent Routing with LangGraph | `StateGraph`, `BakeryState`, structured `Intent` classifier, specialist agents, conditional edges, streaming | Google Colab | [`Day 6`](./Day%206/README.md) |
| **Day 7** | VS Code, Agent Hand-Offs & Owner Approval | Moving to VS Code (`.venv`, `.env`, `.gitignore`), splitting agents, checkpoints, `interrupt()` & `Command(resume=...)` | VS Code | [`Day 7`](./Day%207/README.md) |

---

## 🛠️ Tech Stack

- **LLM Provider:** Groq (`openai/gpt-oss-120b`, `openai/gpt-oss-20b`, `meta-llama/llama-prompt-guard-2-22m`)
- **Frameworks:** LangChain, LangGraph, OpenAI Python SDK
- **Data Validation:** Pydantic (`BaseModel`, `Literal`, `Field`)
- **Vector Store (RAG):** ChromaDB (`sweet_crumbs_faq`)
- **Storage:** Google Sheets (`gspread`) & Local CSV (`data/orders.csv`)

---

## 🔐 Quick Setup (For Local / VS Code Use)

1. Clone this repository and open it in VS Code.
2. Create a virtual environment and install dependencies:
   ```bash
   python -m venv .venv
   # Windows:
   .venv\Scripts\activate
   # Mac/Linux:
   # source .venv/bin/activate

   pip install -r requirements.txt
   ```
3. Copy `.env.example` to `.env` and paste your Groq API key:
   ```env
   GROQ_API_KEY=gsk_your_real_key_here
   ```
4. Never upload `.env` or `credentials.json` to GitHub (`.gitignore` already blocks them).

---

## 🚀 How to Push Day-by-Day (`Day 1` → `Day 7` Order)

If you want your GitHub commit history organized cleanly day by day:

```bash
git init
git add README.md .gitignore .env.example requirements.txt
git commit -m "Initialize repository with main README and setup"

git add "Day 1" && git commit -m "Day 1: How LLMs work, first Groq API call, and Prompt Guard"
git add "Day 2" && git commit -m "Day 2: Structured prompts, Python/JSON helpers, error handling, and chat loop"
git add "Day 3" && git commit -m "Day 3: LangChain LCEL memory chain and CSV automated evaluation"
git add "Day 4" && git commit -m "Day 4: Tool calling, Pydantic Order validation, and order logging"
git add "Day 5" && git commit -m "Day 5: ChromaDB RAG FAQ search and InMemorySaver thread memory"
git add "Day 6" && git commit -m "Day 6: LangGraph StateGraph intent router with conditional edges"
git add "Day 7" && git commit -m "Day 7: VS Code project structure and human-in-the-loop owner approval"

git branch -M main
git remote add origin https://github.com/suz-frontend10/24b11cs427_DriveReady_OPC_2026.git
git push -u origin main
```
