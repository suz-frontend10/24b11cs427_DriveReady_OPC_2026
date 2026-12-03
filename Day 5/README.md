# Day 5 — RAG with ChromaDB & Thread Memory

Added semantic FAQ search with ChromaDB and separate conversation memory per customer.

## What's Covered

- Storing 12 bakery FAQs in ChromaDB and querying them via a `search_faq` tool (RAG)
- Isolating customer conversations with `InMemorySaver()` and unique `thread_id` values

## Files

- [`agenticAI_Day5.ipynb`](./agenticAI_Day5.ipynb) — Google Colab notebook
- [`.env.example`](./.env.example) — Template for `GROQ_API_KEY`

## How to Run

1. Open [`agenticAI_Day5.ipynb`](./agenticAI_Day5.ipynb) in Google Colab with `GROQ_API_KEY` in **Secrets**.
2. Run all cells to test FAQ retrieval and separate customer threads.
