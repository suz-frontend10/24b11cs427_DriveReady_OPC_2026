# One Person Company — AI Agents Bootcamp 2026

7-Day hands-on AI Agents workshop built around the **Sweet Crumbs Home Bakery** case study (**Aditya University · DoTT**).

## Daily Progress

| Day | Topic | Folder |
| :---: | :--- | :---: |
| **Day 1** | How LLMs Work & First Groq API Call | [`Day 1`](./Day%201/README.md) |
| **Day 2** | Structured Prompts, Python Basics & Chat Loop | [`Day 2`](./Day%202/README.md) |
| **Day 3** | LangChain LCEL Chains & CSV Testing | [`Day 3`](./Day%203/README.md) |
| **Day 4** | Tool Calling, Pydantic & Google Sheets | [`Day 4`](./Day%204/README.md) |
| **Day 5** | RAG with ChromaDB & Thread Memory | [`Day 5`](./Day%205/README.md) |
| **Day 6** | Multi-Agent Intent Routing (LangGraph) | [`Day 6`](./Day%206/README.md) |
| **Day 7** | VS Code Setup, Hand-Offs & Owner Approval | [`Day 7`](./Day%207/README.md) |

## Tech Stack

- **LLM:** Groq (`ChatGroq`, OpenAI-compatible SDK, Llama Prompt Guard)
- **Frameworks:** LangChain, LangGraph
- **Validation & RAG:** Pydantic, ChromaDB
- **Storage:** Google Sheets (`gspread`) & local CSV (`data/orders.csv`)

## Local Setup

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows (Mac/Linux: source .venv/bin/activate)
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and add your key:

```env
GROQ_API_KEY=gsk_your_real_key_here
```

> Never commit `.env` or `credentials.json` (`.gitignore` already excludes them).
