# 🛑 Day 7 — VS Code Project, Agent Hand-Offs & Owner Approval

**One Person Company · AI Agents Bootcamp 2026 · Aditya University (DoTT)**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![LangGraph](https://img.shields.io/badge/LangGraph-interrupt()%20%2F%20resume-1C3C3C?style=for-the-badge)
![Validation](https://img.shields.io/badge/Validation-Pydantic-E92063?style=for-the-badge)
![Environment](https://img.shields.io/badge/Runs%20in-VS%20Code-007ACC?style=for-the-badge&logo=visualstudiocode&logoColor=white)
![Status](https://img.shields.io/badge/Status-Completed-2EA44F?style=for-the-badge)

---

## 📌 TL;DR (Quick Summary)

Week 2 moves out of Google Colab into a real **VS Code project**! Today we:
1. Organized our code into clean files (`tools.py`, `graph.py`, `app.py`), a private **`.venv`**, **`.env`**, and **`.gitignore`**.
2. Split our bakery workflow into **Sales & Support** (prepares the order) and **Operations** (saves the order).
3. Added **Owner Approval (Human-in-the-Loop)** using **`interrupt()`** and **`Command(resume=...)`** so **nothing is saved unless the owner types `yes`**.

---

## 📂 Files in This Folder

| File | What It Does |
| :--- | :--- |
| [`tools.py`](./tools.py) | Loads `GROQ_API_KEY` from `.env`, sets up `ChatGroq`, `MENU`, and `save_order()` writing to `data/orders.csv` |
| [`graph.py`](./graph.py) | Defines `Order` (Pydantic), `BakeryState`, and the 4-node approval graph with `InMemorySaver()` |
| [`app.py`](./app.py) | Terminal app that pauses on `__interrupt__`, asks the owner `yes / no`, and resumes the graph |
| [`requirements.txt`](./requirements.txt) | Lists all Python libraries needed for this project |
| [`.env.example`](./.env.example) | Safe example for your `.env` file (`GROQ_API_KEY`) |
| [`.gitignore`](./.gitignore) | Stops Git from uploading secrets (`.env`, `credentials.json`) and heavy folders (`.venv/`) |
| [`README.md`](./README.md) | These study notes |

---

## 🪜 Step-by-Step Beginner Guide

### Step 1: Why Move from Colab to VS Code?
- **Colab** is a *practice kitchen*: great for learning one cell at a time, but it shuts down when you close the tab and loses temporary files.
- **VS Code** is *your own shop*: your code lives in organized `.py` files, your saved orders stay on disk (`data/orders.csv`), and your program can stay running continuously.

| Colab Habit (Week 1) | VS Code Equivalent (Week 2) |
| :--- | :--- |
| `!pip install ...` | `requirements.txt` installed inside `.venv` |
| Colab Secrets (🔑) | `.env` file loaded by `load_dotenv()` |
| `Shift + Enter` on cells | `python app.py` in the terminal |
| One giant notebook | Separate clean files (`tools.py`, `graph.py`, `app.py`) |

### Step 2: Virtual Environment (`.venv`) & Secrets (`.gitignore`)
- **`.venv`** gives *only this project* its own copy of Python libraries (like each student having their own pencil box so nobody breaks your tools).
- **`.env`** holds your real `GROQ_API_KEY` (like your locker key).
- **`.gitignore`** MUST be created **before** your first `git commit`. It tells Git: *"Never upload `.env`, `.venv/`, `__pycache__/`, `data/chroma/`, or `credentials.json` to GitHub!"* (Bots scan public GitHub repos every minute for leaked keys.)

### Step 3: When Should You Split One Agent into Two?
Don't split agents just to look fancy—split only when you see these warning signs:
1. **Too many tools** (the AI starts picking the wrong tool).
2. **Clashing rules** (warm, chatty customer service vs. strict order-saving).
3. **Different permissions** (answering questions is harmless; saving orders changes records).
4. **A human must check in between** (the owner has to approve first).
5. **Hard to test** (fixing one thing breaks something unrelated).

### Step 4: Hand-Off Through `BakeryState` (The Relay Baton)
Agents never chat directly with each other. Instead, they pass a **relay baton** through `BakeryState`:
1. **`sales`** reads the messy customer text, checks it with Pydantic `Order`, calculates `total`, and puts the clean `order` dict into `state["order"]`.
2. **`owner_approval`** reads `state["order"]`, asks the owner, and sets `state["approved"] = True` or `False`.
3. **`operations`** reads that clean `state["order"]` and saves it to `data/orders.csv`.

### Step 5: Checkpoints + `interrupt()` + `Command(resume=...)`
Normally, if a program stops in the middle, all progress is lost. Compiling the graph with **`InMemorySaver()`** + a unique **`thread_id`** works like **saving a video game** after every step!

Here is what happens when a customer sends an order:
```text
START ──▶ sales ──▶ owner_approval (interrupt!) ──(yes)──▶ operations ──▶ END
                                                ──(no)───▶ decline    ──▶ END
```
1. `sales` creates the draft order and saves a checkpoint.
2. `owner_approval` calls `interrupt(...)` — the graph **freezes** and hands `"__interrupt__"` back to `app.py`.
3. `app.py` prints a short 1-line summary for the owner:  
   `OWNER, approve? Ravi · 2 x plum cake · 24 Dec · eggless=True · Rs 1000`
4. The owner types `yes` or `no`.
5. `app.py` calls `graph.invoke(Command(resume=answer), config)` with the **exact same `thread_id`**.
6. LangGraph loads the saved checkpoint, `interrupt()` returns the owner's answer, and the graph goes to either **`operations`** (saves CSV + confirms) or **`decline`** (polite refusal, nothing saved).

> **Why is this safer than a prompt rule?**  
> An AI might accidentally ignore *"Never save without asking"* in a prompt, **but it cannot skip an edge that doesn't exist!** The only path to `operations` goes through `owner_approval`.

---

## ⚠️ Common Mistake ("Break It on Purpose" Lesson)

**Never put `save_order()` before `interrupt()` inside `owner_approval`!**
- **Why?** When `Command(resume=...)` resumes a paused node, LangGraph **re-runs that node from its very first line**.
- If `save_order()` is above `interrupt()`, it will:
  1. Save the order **before** the owner even approves.
  2. Run a **second time** on resume, creating **2 duplicate rows** in `data/orders.csv`!
- **Golden Rule:** Keep everything before `interrupt()` safe to repeat, and put saving/sending in a separate node (`operations`) *after* approval.

---

## 📖 Key Terms to Remember

| Term | Simple Meaning |
| :--- | :--- |
| **`.venv`** | Private virtual environment holding libraries just for this project |
| **`.env` / `.gitignore`** | Keeps secret keys on your laptop and out of GitHub |
| **Hand-off** | Passing structured data (like `order`) from one node to the next via State |
| **Checkpointer** | Saves graph state after every node so a run can pause and resume |
| **Human-in-the-Loop (HITL)** | Pausing for a human `yes/no` before money, public posts, or irreversible saves |
| **`interrupt()` / `Command(resume=...)`** | Pauses a LangGraph node and continues it later with the human's answer |

---

## ▶️ How to Run in VS Code (For Quick Recheck)

```bash
cd "Day 7"
python -m venv .venv

# Windows:
.venv\Scripts\activate
# Mac / Linux:
# source .venv/bin/activate

pip install -r requirements.txt
```
Copy `.env.example` to `.env`, add your `GROQ_API_KEY`, then run:
```bash
python app.py
```

### 3 Quick Tests to Try
1. **Approve:** Type `I'm Ravi, 2 eggless plum cakes for 24 Dec` → answer `yes` → check `data/orders.csv` (1 row saved).
2. **Reject:** Send another order → answer `no` → `data/orders.csv` does **not** change.
3. **Invalid item:** Type `3 donuts for Friday` → Pydantic stops it in `sales` before bothering the owner!
