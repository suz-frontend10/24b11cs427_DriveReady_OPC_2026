"""
Day 7 — tools.py: Model configuration, bakery menu, and CSV order storage.
"""

import csv
import os
from pathlib import Path
from dotenv import load_dotenv
from langchain_groq import ChatGroq

# Reads GROQ_API_KEY from .env
load_dotenv()

if not os.getenv("GROQ_API_KEY"):
    raise RuntimeError("GROQ_API_KEY not found. Copy .env.example to .env and add your key.")

llm = ChatGroq(model="openai/gpt-oss-20b", temperature=0.2, max_retries=3)

MENU = {"plum cake": 500, "chocolate cake": 650, "cupcake": 80}
DEFAULT_ORDERS_PATH = str(Path(__file__).resolve().parent / "data" / "orders.csv")


def save_order(order: dict, path: str = DEFAULT_ORDERS_PATH) -> None:
    """Append one owner-approved order to data/orders.csv."""
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    is_new = not target.exists()

    with open(target, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["name", "item", "qty", "date", "eggless", "total"],
        )
        if is_new:
            writer.writeheader()
        writer.writerow(order)
