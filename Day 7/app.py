"""
Day 7 — app.py: Run the Sweet Crumbs approval graph from the terminal.
"""

import uuid
from langgraph.types import Command
from graph import graph


def main() -> None:
    print("Sweet Crumbs Order System (type 'quit' to exit)")
    while True:
        msg = input("\nCustomer (or 'quit'): ").strip()
        if msg.lower() == "quit":
            break
        if not msg:
            continue

        config = {"configurable": {"thread_id": str(uuid.uuid4())}}  # One thread per order
        try:
            result = graph.invoke({"message": msg}, config)
            if "__interrupt__" in result:
                order = result["__interrupt__"][0].value["order"]
                print(
                    f"OWNER, approve? {order['name']} · {order['qty']} x {order['item']} · "
                    f"{order['date']} · eggless={order['eggless']} · Rs {order['total']}"
                )
                answer = input("yes / no: ")
                result = graph.invoke(Command(resume=answer), config)
            print("Bot:", result["reply"])
        except Exception as e:
            print("Bot: Sorry, I couldn't read that order. Please send name, item, quantity and date.")
            print("   (error:", e, ")")


if __name__ == "__main__":
    main()
