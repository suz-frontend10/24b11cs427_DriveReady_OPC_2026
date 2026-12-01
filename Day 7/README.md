# 🛑 Day 7 — VS Code Project, Agent Hand-Offs & Owner Approval

**One Person Company · AI Agents Bootcamp 2026 · Aditya University (DoTT)**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![LangGraph](https://img.shields.io/badge/LangGraph-interrupt()%20%2F%20resume-1C3C3C?style=for-the-badge)
![Validation](https://img.shields.io/badge/Validation-Pydantic-E92063?style=for-the-badge)
![Environment](https://img.shields.io/badge/Runs%20in-VS%20Code-007ACC?style=for-the-badge&logo=visualstudiocode&logoColor=white)
![Status](https://img.shields.io/badge/Status-Completed-2EA44F?style=for-the-badge)

---

## 📌 TL;DR

Moved the bakery project out of Google Colab into a real **VS Code project** (`.venv`, `.env`, `.gitignore`, `requirements.txt`), split the workflow into **Sales & Support** and **Operations**, passed a validated Pydantic `Order` through `BakeryState`, and added a **Human-in-the-Loop** checkpoint using LangGraph's `interrupt()` and `Command(resume=...)` so **no order is ever saved until the owner approves**.

---

## 📂 Files in This Folder

| File | Purpose |
| :--- | :--- |
| [`tools.py`](./tools.py) | Loads `GROQ_API_KEY` from `.env`, configures `ChatGroq`, defines `MENU`, and writes approved orders to `data/orders.csv` |
| [`graph.py`](./graph.py) | Defines `Order` (Pydantic), `BakeryState`, and the 4-node approval graph (`sales` → `owner_approval` → `operations` / `decline`) compiled with `InMemorySaver()` |
| [`app.py`](./app.py) | Terminal runner that handles `__interrupt__`, asks the owner `yes / no`, and resumes with `Command(resume=answer)` |
| [`requirements.txt`](./requirements.txt) | Python packages needed for Day 7 |
| [`.env.example`](./.env.example) | Safe template for `GROQ_API_KEY` |
| [`.gitignore`](./.gitignore) | Blocks `.env`, `.venv/`, `__pycache__/`, `data/chroma/`, and `credentials.json` from GitHub |
| [`README.md`](./README.md) | Detailed, simple-language notes and self-check answers for Day 7 |

---

## 📖 Detailed Concepts (In Simple Language)

### 1. From Colab to VS Code
- **Colab** is great for testing one cell at a time, but sessions stop when idle and data resets.
- **VS Code** gives us permanent `.py` files, a terminal (`python app.py`), saved files on disk (`data/orders.csv`), and a `.venv` so this project's libraries never clash with other projects.

### 2. Keeping Secrets Safe (`.env` + `.gitignore`)
- `.env` replaces Colab Secrets (`GROQ_API_KEY=...`).
- **Always write `.gitignore` before your first `git commit`** so bots scanning GitHub never find your API key.

### 3. Five Warning Signs to Split One Agent into Two
Split an agent when you see:
1. **Too many tools** (it starts picking the wrong tool).
2. **Clashing rules** (warm customer chat vs strict database records).
3. **Different permissions** (answering FAQs is safe; writing orders changes records).
4. **A human check in between** (the owner must approve before saving).
5. **Hard to test** (fixing one feature accidentally breaks another).

### 4. Hand-Off Through `BakeryState` (The Relay Baton)
Agents never talk directly—one node writes a key to `BakeryState`, and the next node reads it:
- **`sales`** extracts & validates the customer's message using Pydantic (`Order`) and writes `state["order"]`.
- **`owner_approval`** reads `state["order"]`, pauses, and writes `state["approved"]`.
- **`operations`** reads `state["order"]` and saves it to `data/orders.csv` (only if `approved == True`).

### 5. Checkpoints, `interrupt()`, and `Command(resume=...)`
- Compiling with `checkpointer=InMemorySaver()` and passing a `thread_id` saves the graph's state after every step.
- When `owner_approval` calls `interrupt(...)`, the graph **pauses** and returns `"__interrupt__"` to `app.py`.
- After the owner types `yes` or `no`, calling `graph.invoke(Command(resume=answer), config)` with the **same `thread_id`** resumes at `owner_approval` without re-running `sales`!

### 6. The 4-Node Approval Graph

```text
START ──▶ sales ──▶ owner_approval ──(yes)──▶ operations ──▶ END
                                   ──(no)───▶ decline    ──▶ END
```

Because there is **no direct edge** from `sales` to `operations`, the safety rule (*"nothing is saved without owner approval"*) is enforced by the graph structure itself—not just a prompt instruction.

---

## ▶️ How to Run in VS Code

```bash
cd "Day 7"
python -m venv .venv

# Windows:
.venv\Scripts\activate
# Mac / Linux:
# source .venv/bin/activate

pip install -r requirements.txt
# Copy .env.example to .env and add your GROQ_API_KEY
python app.py
```

---

## 🧪 Practice Tests & "Break It on Purpose" Lab

| Test Input | Owner Answer | What Happens |
| :--- | :---: | :--- |
| `"I'm Ravi, 2 eggless plum cakes for 24 Dec"` | `yes` | Confirmed and 1 row added to `data/orders.csv` |
| `"I'm Ravi, 2 eggless plum cakes for 24 Dec"` | `no` | Polite decline returned; `data/orders.csv` is unchanged |
| `"3 donuts for Friday"` | *(not asked)* | Caught by Pydantic (`ValidationError`) in `sales` before bothering the owner |

**Why must `save_order()` NEVER go above `interrupt()` inside `owner_approval`?**  
When `Command(resume=...)` runs, LangGraph **re-executes the paused node from its first line**. If `save_order()` is above `interrupt()`, it saves the order **before** the owner approves—and then runs **a second time** after approval, creating **2 duplicate rows**! Keep everything before `interrupt()` side-effect free, and save only inside `operations`.
