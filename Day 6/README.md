# 🔀 Day 6 — Multi-Agent Intent Routing with LangGraph

**One Person Company · AI Agents Bootcamp 2026 · Aditya University (DoTT)**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![LangGraph](https://img.shields.io/badge/LangGraph-StateGraph-1C3C3C?style=for-the-badge)
![Routing](https://img.shields.io/badge/Pattern-Intent%20Router-8A2BE2?style=for-the-badge)
![Environment](https://img.shields.io/badge/Runs%20on-Google%20Colab-F9AB00?style=for-the-badge&logo=googlecolab&logoColor=white)
![Status](https://img.shields.io/badge/Status-Completed-2EA44F?style=for-the-badge)

---

## 📌 TL;DR (Quick Summary)

Today we stopped making one agent do everything and built our first **Multi-Agent System** using **LangGraph (`StateGraph`)**!
- First, a **Classifier** decides what the customer wants (`"order"`, `"faq"`, or `"other"`).
- Then, a **Router** sends the message to the right specialist (**`order_agent`**, **`faq_agent`**, or a quick **`other` greeting**).

---

## 📂 Files in This Folder

| File | What It Does |
| :--- | :--- |
| [`agenticAI_Day6.ipynb`](./agenticAI_Day6.ipynb) | Day 6 Colab notebook (standalone) with `BakeryState`, `Intent` router, specialist agents, graph diagram, and streaming test |
| [`.env.example`](./.env.example) | Template for `GROQ_API_KEY` |
| [`README.md`](./README.md) | These study notes |

---

## 🪜 Step-by-Step Beginner Guide

### Step 1: Think Like a Shop Receptionist (Intent Routing)
When someone walks into a store, a receptionist greets them and points them to the right counter:
- Asking about prices, timings, or policies? → **FAQ Counter** (`faq_agent`)
- Ready to buy or book a cake? → **Order Counter** (`order_agent`)
- Just saying *"Good morning!"*? → **Quick Greeting** (`other` — no LLM tools needed!)

### Step 2: Shared Clipboard (`BakeryState`)
In LangGraph, every step reads from and writes to one shared Python dictionary called **State**:
```python
class BakeryState(TypedDict):
    message: str  # What the customer wrote
    intent: str   # Filled in by the classify step
    reply: str    # Filled in by faq / order / other
```
Think of `BakeryState` as a **shared notepad** passed from one worker to the next.

### Step 3: Guaranteed Labels (`with_structured_output(Intent)`)
We use Pydantic so the classifier can **only** answer `"order"`, `"faq"`, or `"other"`:
```python
class Intent(BaseModel):
    intent: Literal["order", "faq", "other"]
```
That way, our routing code (`if intent == ...`) never breaks from unexpected text like *"I think this is an FAQ!"*.

### Step 4: Building the `StateGraph` (Nodes + Conditional Edges)
A graph has two building blocks:
- **Nodes** = Worker functions (`classify`, `faq`, `order`, `other`).
- **Edges** = Arrows showing which step runs next.

```text
START ──▶ classify ──("order")──▶ order (order_agent) ──▶ END
                   ──("faq")────▶ faq   (faq_agent)   ──▶ END
                   ──("other")──▶ other (greeting)    ──▶ END
```

Notice **`add_conditional_edges("classify", route, ...)`**: this is the fork in the road that picks only **one** branch based on `state["intent"]`.

### Step 5: Visualizing & Streaming (`draw_mermaid_png` & `stream`)
- `display(Image(graph.get_graph().draw_mermaid_png()))` draws the flowchart automatically inside Colab!
- `graph.stream({"message": msg}, stream_mode="updates")` prints each node's output live as it finishes, e.g.:
  1. `{'classify': {'intent': 'faq'}}`
  2. `{'faq': {'reply': 'We deliver within 5 km...'}}`

---

## 📖 Key Terms to Remember

| Term | Simple Meaning |
| :--- | :--- |
| **`StateGraph`** | A LangGraph workflow made of steps (nodes) and arrows (edges) |
| **State (`TypedDict`)** | The shared data dictionary passed between every node in the graph |
| **Node** | One step/function in the graph that reads state and returns updates |
| **Conditional Edge** | A smart branch that chooses the next node dynamically |
| **`with_structured_output`** | Forces the LLM to reply in an exact Pydantic format instead of free text |
| **`stream_mode="updates"`** | Shows live output from each node as soon as it finishes |

---

## ▶️ How to Run (For Quick Recheck)

1. Open [`agenticAI_Day6.ipynb`](./agenticAI_Day6.ipynb) in Google Colab with `GROQ_API_KEY` in Secrets.
2. Run all cells to view the Mermaid flowchart and see 4 test messages routed live through `classify` → `faq` / `order` / `other`.
