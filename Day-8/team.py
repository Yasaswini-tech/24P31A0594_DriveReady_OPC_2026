import json
import logging

from typing import Literal
from typing_extensions import TypedDict
from pydantic import BaseModel, Field

from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver

from tools import llm

from agents import (
    sales,
    marketing,
    owner_approval,
    operations,
    decline
)

log = logging.getLogger("team")


class TeamState(TypedDict, total=False):
    message: str
    reply: str
    order: dict
    approved: bool
    invoice: str
    post: str
    done: list
    next: str


class Decision(BaseModel):
    next: Literal[
        "marketing",
        "sales",
        "operations",
        "FINISH"
    ]

    reason: str = Field(
        description="Reason for choosing the next agent"
    )


SUPERVISOR_PROMPT = """
You are the Supervisor Agent for GreenLeaf Plant Nursery.

Choose the next agent:

marketing:
When the owner requests an advertisement,
Instagram post or promotional draft.

sales:
When a customer asks a question or wants
to purchase a plant.

operations:
When Sales has collected a complete order.

FINISH:
When the request has already been handled.

Never skip owner approval for orders.
"""


decider = llm.with_structured_output(Decision)


def supervisor(state: TeamState) -> dict:

    done = state.get("done", [])

    if "approved" in state:
        nxt = "FINISH"
        reason = "Owner decision completed"

    elif "marketing" in done:
        nxt = "FINISH"
        reason = "Marketing draft completed"

    elif "operations" in done:
        nxt = "FINISH"
        reason = "Order processed"

    elif "sales" in done and not state.get("order"):
        nxt = "FINISH"
        reason = "Customer query answered"

    elif state.get("order") and "sales" in done:
        nxt = "operations"
        reason = "Complete order ready for approval"

    else:

        summary = {
            "message": state["message"],
            "done": done,
            "has_order": bool(state.get("order"))
        }

        decision = decider.invoke([
            ("system", SUPERVISOR_PROMPT),
            ("human", json.dumps(summary))
        ])

        nxt = decision.next
        reason = decision.reason

    log.info(
        "supervisor -> %s (%s)",
        nxt,
        reason
    )

    return {"next": nxt}


def route(state: TeamState) -> str:
    return state["next"]


def after_approval(state: TeamState) -> str:

    if state.get("approved"):
        return "operations"

    return "decline"


builder = StateGraph(TeamState)


builder.add_node("supervisor", supervisor)
builder.add_node("sales", sales)
builder.add_node("marketing", marketing)
builder.add_node("owner_approval", owner_approval)
builder.add_node("operations", operations)
builder.add_node("decline", decline)


builder.add_edge(START, "supervisor")


builder.add_conditional_edges(
    "supervisor",
    route,
    {
        "sales": "sales",
        "marketing": "marketing",
        "operations": "owner_approval",
        "FINISH": END
    }
)


builder.add_conditional_edges(
    "owner_approval",
    after_approval,
    {
        "operations": "operations",
        "decline": "decline"
    }
)


for worker in [
    "sales",
    "marketing",
    "operations",
    "decline"
]:
    builder.add_edge(worker, "supervisor")


graph = builder.compile(
    checkpointer=InMemorySaver()
)
