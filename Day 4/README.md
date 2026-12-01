# 🛠️ Day 4 — Tool Calling, Pydantic Validation & Google Sheets Orders

**One Person Company · AI Agents Bootcamp 2026 · Aditya University (DoTT)**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Tools](https://img.shields.io/badge/LangChain-@tool%20Agent-1C3C3C?style=for-the-badge)
![Validation](https://img.shields.io/badge/Validation-Pydantic-E92063?style=for-the-badge)
![Storage](https://img.shields.io/badge/Storage-Google%20Sheets-34A853?style=for-the-badge&logo=googlesheets&logoColor=white)
![Status](https://img.shields.io/badge/Status-Completed-2EA44F?style=for-the-badge)

---

## 📌 TL;DR (Quick Summary)

Today our chatbot became a real **AI Agent**—meaning it doesn't just talk, it **uses Python tools to take actions**! We:
1. Built 3 `@tool` functions (`get_price`, `is_open`, `log_order`).
2. Used **Pydantic (`Order`)** to double-check order details before saving.
3. Connected the agent to **Google Sheets** (`gspread`) so confirmed cake orders are saved automatically.

---

## 📂 Files in This Folder

| File | What It Does |
| :--- | :--- |
| [`agenticAI_Day4.ipynb`](./agenticAI_Day4.ipynb) | Day 4 Colab notebook with Google Sheets setup, Pydantic `Order`, `@tool` functions, and `create_agent` |
| [`.env.example`](./.env.example) | Template for `GROQ_API_KEY` |
| [`README.md`](./README.md) | These study notes |

---

## 🪜 Step-by-Step Beginner Guide

### Step 1: Chatbot vs. AI Agent (Why Tools Matter)
- A **Chatbot** only guesses text. If a customer asks *"How much are 17 cupcakes?"* or *"Save my order"*, a plain chatbot might miscalculate math and cannot write to a spreadsheet.
- An **AI Agent** is an LLM given **Python functions (`@tool`)** it can choose to call whenever needed!

We gave our bakery agent 3 tools:

| Tool | What It Does | Why It's Better Than Prompt Text |
| :--- | :--- | :--- |
| **`get_price(item, qty)`** | Multiplies exact `MENU` price × `qty` | Math is 100% exact every time |
| **`is_open(day)`** | Checks `HOURS` for Monday–Sunday | Never guesses wrong timings |
| **`log_order(name, item, qty, date, eggless)`** | Checks data and appends a row to Google Sheets | Actually records real orders! |

> **Important Tip:** Notice every `@tool` has a clear docstring (`"""..."""`). That docstring isn't just for humans—**the AI reads the docstring** to understand *when* to use that tool!

### Step 2: Checking Data Before Saving (`Pydantic`)
What if a customer tries to order `"donuts"` (not on the menu) or `-2` cakes?  
We create a **Pydantic model** (`Order`) that acts like a **strict form checker**:

```python
class Order(BaseModel):
    name: str = Field(description="Customer's first name")
    item: Literal["plum cake", "chocolate cake", "cupcake"]
    qty: int = Field(description="How many", ge=1)  # ge=1 means at least 1!
    date: str
    eggless: bool
```
If any field is invalid, `Order(...)` rejects it safely and tells the agent to ask the customer to fix it—nothing broken ever reaches Google Sheets.

### Step 3: Saving to Google Sheets (`gspread`)
In Colab, `auth.authenticate_user()` logs into your Google account and creates a spreadsheet named **`Sweet Crumbs Orders`** with columns:  
`name | item | qty | date | eggless | total`

*(Tip: Run `gc.create(...)` once; next time switch to `gc.open("Sweet Crumbs Orders")` so you don't create duplicate sheets!)*

### Step 4: Watching the Agent Work (`pretty_print()`)
When we ask: *"Are you open on Sunday? How much are 2 chocolate cakes?"*, `m.pretty_print()` reveals the hidden steps behind the scenes:
1. **AI** decides to call `is_open(day="sunday")` → gets `"Open 10 am to 6 pm on sunday."`
2. **AI** decides to call `get_price(item="chocolate cake", qty=2)` → gets `"2 x chocolate cake = Rs 1300"`
3. **AI** reads both tool answers and replies clearly to the customer!
4. Next turn, Ravi confirms his order → **AI** calls `log_order(...)` → a new row appears in Google Sheets!

---

## 📖 Key Terms to Remember

| Term | Simple Meaning |
| :--- | :--- |
| **AI Agent** | An LLM that can decide which tools to run, inspect results, and take actions |
| **`@tool`** | A decorator that turns a normal Python function into a tool an agent can call |
| **Pydantic (`BaseModel`)** | A Python library that validates data types and rules (like `qty >= 1`) |
| **`Literal[...]`** | Restricts a field to only an exact list of allowed choices |
| **`gspread`** | Python library used to read and write rows in Google Sheets |

---

## ▶️ How to Run (For Quick Recheck)

1. Open [`agenticAI_Day4.ipynb`](./agenticAI_Day4.ipynb) in Google Colab with `GROQ_API_KEY` in Secrets.
2. Run the setup cell and allow Google authentication when prompted.
3. Run the agent cells and click the printed Google Sheet URL to verify Ravi's order row!
