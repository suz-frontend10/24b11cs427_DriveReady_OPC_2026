"""
Day 7 — graph.py: Sales -> Owner Approval (interrupt) -> Operations / Decline graph.
"""

from typing import Literal
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import END, START, StateGraph
from langgraph.types import interrupt
from pydantic import BaseModel, Field
from typing_extensions import TypedDict

from tools import MENU, llm, save_order


class Order(BaseModel):
    """A cake order taken from a customer's message."""

    name: str = Field(description="Customer's first name")
    item: Literal["plum cake", "chocolate cake", "cupcake"] = Field(description="Menu item")
    qty: int = Field(description="How many", ge=1)
    date: str = Field(description="Pickup date as the customer said it")
    eggless: bool = Field(description="True if the customer asked for eggless")


class BakeryState(TypedDict, total=False):
    """Shared state passed from node to node (the hand-off baton)."""

    message: str
    order: dict
    approved: bool
    reply: str


extractor = llm.with_structured_output(Order)


def sales(state: BakeryState) -> dict:
    """Sales & Support: extract and validate the draft order and add total."""
    order = extractor.invoke(state["message"])
    return {
        "order": {
            **order.model_dump(),
            "total": MENU[order.item] * order.qty,
        }
    }


def owner_approval(state: BakeryState) -> dict:
    """Pause the graph with interrupt() and wait for the owner's yes/no answer."""
    decision = interrupt({
        "question": "Approve this order?",
        "order": state["order"],
    })
    return {"approved": str(decision).strip().lower() in ("yes", "y")}


def operations(state: BakeryState) -> dict:
    """Operations: save ONLY after approval and return confirmation."""
    o = state["order"]
    save_order(o)
    return {
        "reply": f"Confirmed, {o['name']}! {o['qty']} x {o['item']} for {o['date']}, Rs {o['total']}."
    }


def decline(state: BakeryState) -> dict:
    """Polite reply when the owner rejects the order (nothing is saved)."""
    return {
        "reply": "Sorry, we can't confirm this order right now. The owner will contact you shortly."
    }


def after_approval(state: BakeryState) -> str:
    """Route to operations if approved, otherwise to decline."""
    return "operations" if state["approved"] else "decline"


builder = StateGraph(BakeryState)
builder.add_node("sales", sales)
builder.add_node("owner_approval", owner_approval)
builder.add_node("operations", operations)
builder.add_node("decline", decline)

builder.add_edge(START, "sales")
builder.add_edge("sales", "owner_approval")
builder.add_conditional_edges(
    "owner_approval",
    after_approval,
    {"operations": "operations", "decline": "decline"},
)
builder.add_edge("operations", END)
builder.add_edge("decline", END)

# Checkpointer saves state at every step so interrupt()/Command(resume=...) can pause and resume
graph = builder.compile(checkpointer=InMemorySaver())
