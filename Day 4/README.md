# 🛠️ Day 4 — Tool Calling, Pydantic Validation & Google Sheets Orders

**One Person Company · AI Agents Bootcamp 2026 · Aditya University (DoTT)**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Tools](https://img.shields.io/badge/LangChain-@tool%20Agent-1C3C3C?style=for-the-badge)
![Validation](https://img.shields.io/badge/Validation-Pydantic-E92063?style=for-the-badge)
![Storage](https://img.shields.io/badge/Storage-Google%20Sheets-34A853?style=for-the-badge&logo=googlesheets&logoColor=white)
![Status](https://img.shields.io/badge/Status-Completed-2EA44F?style=for-the-badge)

---

## 📌 TL;DR

Upgraded from a plain chatbot to an **action-taking AI Agent** using `create_agent`. Gave the model three Python tools (`get_price`, `is_open`, `log_order`), protected order data with a **Pydantic `Order` schema**, and logged confirmed orders directly to **Google Sheets** (`gspread`).

---

## 📂 Files in This Folder

| File | Purpose |
| :--- | :--- |
| [`agenticAI_Day4.ipynb`](./agenticAI_Day4.ipynb) | Day 4 Colab notebook with Google Sheets auth, Pydantic model, `@tool` functions, and `create_agent` |
| [`.env.example`](./.env.example) | Template for `GROQ_API_KEY` |
| [`README.md`](./README.md) | Detailed, simple-language notes for Day 4 |

---

## 📖 Detailed Concepts (In Simple Language)

### 1. Why Agents Need Tools (`@tool`)
An LLM by itself can only predict text—it cannot reliably multiply prices every time or write a row into a spreadsheet. With `@tool`, we give Python functions clear docstrings so the model knows **when** and **how** to call them:

| Tool | What It Does |
| :--- | :--- |
| `get_price(item, qty)` | Looks up `MENU` and returns exact rupee totals (never lets the LLM guess math) |
| `is_open(day)` | Checks `HOURS` for Monday–Saturday (`9 am to 8 pm`) and Sunday (`10 am to 6 pm`) |
| `log_order(name, item, qty, date, eggless)` | Validates the order and appends a row to Google Sheets |

### 2. Strict Data Checking with Pydantic (`Order`)
Before saving anything to Google Sheets, `log_order` validates inputs through `Order(BaseModel)`:
- `item` must be one of `Literal["plum cake", "chocolate cake", "cupcake"]`
- `qty` must be an integer `>= 1` (`ge=1`)
- `eggless` must be `True` or `False`

If anything is wrong, Pydantic raises a clean error message and asks the customer to fix it instead of saving junk data.

### 3. Watching the Agent Think (`m.pretty_print()`)
Printing `history` after a chat shows the exact loop:
1. **Human Message:** *"Are you open on Sunday? How much are 2 chocolate cakes?"*
2. **AI Tool Calls:** Calls `is_open("sunday")` and `get_price("chocolate cake", 2)`
3. **Tool Messages:** Returns `"Open 10 am to 6 pm on sunday."` and `"2 x chocolate cake = Rs 1300"`
4. **AI Final Reply:** Combines both tool answers into a friendly reply!
5. **Next Turn:** Ravi confirms → agent calls `log_order(...)` → row appears in Google Sheets.
