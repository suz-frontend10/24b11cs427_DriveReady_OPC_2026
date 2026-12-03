# Day 4 — Tool Calling, Pydantic Validation & Google Sheets

Turned the chatbot into an AI agent that can calculate prices, check hours, validate orders, and save them to Google Sheets.

## What's Covered

- Defining `@tool` functions: `get_price`, `is_open`, and `log_order`
- Validating order fields with a Pydantic `Order` model
- Saving confirmed orders to Google Sheets via `gspread`

## Files

- [`agenticAI_Day4.ipynb`](./agenticAI_Day4.ipynb) — Google Colab notebook
- [`.env.example`](./.env.example) — Template for `GROQ_API_KEY`

## How to Run

1. Open [`agenticAI_Day4.ipynb`](./agenticAI_Day4.ipynb) in Google Colab with `GROQ_API_KEY` in **Secrets**.
2. Run the cells and complete Google sign-in when prompted for Sheets access.
