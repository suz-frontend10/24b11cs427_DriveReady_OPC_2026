# Day 6 — Multi-Agent Intent Routing with LangGraph

Built a LangGraph workflow that classifies customer messages and routes them to specialist agents.

## What's Covered

- Defining shared `BakeryState` (`TypedDict`) and structured `Intent` output (`order` / `faq` / `other`)
- Routing with `StateGraph` and conditional edges (`classify` → `order`, `faq`, or `other`)
- Visualizing the graph (`draw_mermaid_png`) and streaming node updates

## Files

- [`agenticAI_Day6.ipynb`](./agenticAI_Day6.ipynb) — Google Colab notebook
- [`.env.example`](./.env.example) — Template for `GROQ_API_KEY`

## How to Run

1. Open [`agenticAI_Day6.ipynb`](./agenticAI_Day6.ipynb) in Google Colab with `GROQ_API_KEY` in **Secrets**.
2. Run all cells to render the graph and stream sample queries.
