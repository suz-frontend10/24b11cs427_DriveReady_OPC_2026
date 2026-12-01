# 🔀 Day 6 — Multi-Agent Intent Routing with LangGraph

**One Person Company · AI Agents Bootcamp 2026 · Aditya University (DoTT)**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![LangGraph](https://img.shields.io/badge/LangGraph-StateGraph-1C3C3C?style=for-the-badge)
![Routing](https://img.shields.io/badge/Pattern-Intent%20Router-8A2BE2?style=for-the-badge)
![Environment](https://img.shields.io/badge/Runs%20on-Google%20Colab-F9AB00?style=for-the-badge&logo=googlecolab&logoColor=white)
![Status](https://img.shields.io/badge/Status-Completed-2EA44F?style=for-the-badge)

---

## 📌 TL;DR

Built our first **LangGraph `StateGraph`** that classifies each customer message (`order`, `faq`, or `other`) using Pydantic structured output, then routes it via **conditional edges** to focused specialist agents (`faq_agent`, `order_agent`, or `other`) while streaming live step updates.

---

## 📂 Files in This Folder

| File | Purpose |
| :--- | :--- |
| [`agenticAI_Day6.ipynb`](./agenticAI_Day6.ipynb) | Day 6 Colab notebook (standalone) with `BakeryState`, `Intent` classifier, specialist agents, Mermaid graph display, and `graph.stream` |
| [`.env.example`](./.env.example) | Template for `GROQ_API_KEY` |
| [`README.md`](./README.md) | Detailed, simple-language notes for Day 6 |

---

## 📖 Detailed Concepts (In Simple Language)

### 1. Why Build a Graph Instead of One Giant Agent?
- When one agent holds all rules and all tools, prompts get messy.
- Instead, we split the job into **nodes** (steps) and **edges** (arrows) inside a `StateGraph`:

```text
START ──▶ classify ──("order")──▶ order (order_agent) ──▶ END
                   ──("faq")────▶ faq   (faq_agent)   ──▶ END
                   ──("other")──▶ other (greeting)    ──▶ END
```

### 2. Shared Memory (`BakeryState`)
Every node reads from and writes to the same `TypedDict`:
- `message`: What the customer typed
- `intent`: Filled in by `classify` (`"order"`, `"faq"`, or `"other"`)
- `reply`: Filled in by whichever branch handled the request

### 3. Guaranteed Classification (`with_structured_output(Intent)`)
Using Pydantic `Literal["order", "faq", "other"]`, the `classify` node **cannot** return random prose—it always returns one of the three exact route keys.

### 4. Watching Each Step Live (`stream_mode="updates"`)
Looping over `graph.stream({"message": msg}, stream_mode="updates")` prints each node's output as soon as it finishes:
- `{'classify': {'intent': 'faq'}}`
- `{'faq': {'reply': '...'}}`
And `graph.get_graph().draw_mermaid_png()` renders a visual flowchart right inside Colab!
