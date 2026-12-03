# Day 7 — VS Code Project, Hand-Offs & Owner Approval

Moved the bakery workflow from Colab into a modular VS Code project with human-in-the-loop order approval.

## What's Covered

- Organizing code into `tools.py`, `graph.py`, and `app.py` with `.venv`, `.env`, and `.gitignore`
- Handing off validated orders from Sales to Operations via `BakeryState`
- Pausing for owner approval (`yes` / `no`) using `InMemorySaver()`, `interrupt()`, and `Command(resume=...)` before saving to `data/orders.csv`

## Files

- [`tools.py`](./tools.py) — Loads `.env`, configures `ChatGroq`, `MENU`, and `save_order()`
- [`graph.py`](./graph.py) — Pydantic `Order`, `BakeryState`, and approval `StateGraph`
- [`app.py`](./app.py) — Terminal runner handling `__interrupt__` and `Command(resume=...)`
- [`requirements.txt`](./requirements.txt) — Python dependencies
- [`.env.example`](./.env.example) — Template for `GROQ_API_KEY`
- [`.gitignore`](./.gitignore) — Excludes `.env`, `.venv/`, and local data/secrets

## How to Run

```bash
cd "Day 7"
python -m venv .venv
.venv\Scripts\activate        # Windows (Mac/Linux: source .venv/bin/activate)
pip install -r requirements.txt
```

Copy `.env.example` to `.env`, add your `GROQ_API_KEY`, and run:

```bash
python app.py
```
