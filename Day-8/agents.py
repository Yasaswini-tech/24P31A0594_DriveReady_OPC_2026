import logging
from typing import Literal, Optional

from pydantic import BaseModel, Field
from langchain.agents import create_agent
from langgraph.types import interrupt

from tools import (
    llm,
    MENU,
    get_price,
    is_open,
    search_faq,
    save_order
)

log = logging.getLogger("team")


class Order(BaseModel):
    name: str = Field(
        description="Customer name"
    )

    item: Literal[
        "snake plant",
        "money plant",
        "rose plant",
        "tulsi plant",
        "peace lily",
        "areca palm",
        "aloe vera",
        "cactus"
    ]

    qty: int = Field(ge=1)

    date: str = Field(
        description="Required pickup date"
    )


class OrderCheck(BaseModel):
    complete: bool
    order: Optional[Order] = None


SALES_PROMPT = """
You are the Sales and Support Agent for GreenLeaf Plant Nursery.

Answer customer questions using:
get_price, is_open and search_faq.

Never invent prices or plant-care information.

For orders collect:
1. Customer name
2. Plant name
3. Quantity
4. Pickup date

Ask for missing information.

Calculate the total using the plant price.
Tell the customer that owner approval is required.

Keep responses short and friendly.
"""


sales_agent = create_agent(
    model=llm,
    tools=[
        get_price,
        is_open,
        search_faq
    ],
    system_prompt=SALES_PROMPT
)

checker = llm.with_structured_output(OrderCheck)


def sales(state: dict) -> dict:

    result = sales_agent.invoke({
        "messages": [
            {
                "role": "user",
                "content": state["message"]
            }
        ]
    })

    update = {
        "reply": result["messages"][-1].content,
        "done": state.get("done", []) + ["sales"]
    }

    check = checker.invoke(state["message"])

    if check.complete and check.order:

        order = check.order.model_dump()

        order["total"] = (
            MENU[order["item"]] * order["qty"]
        )

        update["order"] = order

    log.info("sales: order collected")

    return update


def marketing(state: dict) -> dict:

    post = llm.invoke([
        (
            "system",
            "You are the Marketing Agent for GreenLeaf Plant Nursery. "
            "Write attractive, short Instagram posts about plants. "
            "Do not invent prices, discounts or offers. "
            "Only prepare drafts; never publish."
        ),
        ("human", state["message"])
    ]).content

    log.info("marketing: post drafted")

    return {
        "post": post,
        "reply": "Marketing draft:\n" + post,
        "done": state.get("done", []) + ["marketing"]
    }


def owner_approval(state: dict) -> dict:

    decision = interrupt({
        "question": "Approve this nursery order?",
        "order": state["order"]
    })

    approved = (
        str(decision).strip().lower()
        in ("yes", "y")
    )

    log.info(
        "owner_approval: approved=%s",
        approved
    )

    return {
        "approved": approved
    }


def operations(state: dict) -> dict:

    order = state["order"]

    save_order(order)

    invoice = (
        "GREENLEAF PLANT NURSERY\n"
        "ORDER INVOICE\n"
        f"Customer: {order['name']}\n"
        f"Plant: {order['item']}\n"
        f"Quantity: {order['qty']}\n"
        f"Pickup date: {order['date']}\n"
        f"Total: Rs {order['total']}"
    )

    log.info("operations: order saved and invoice generated")

    return {
        "invoice": invoice,
        "reply": invoice,
        "done": state.get("done", []) + ["operations"]
    }


def decline(state: dict) -> dict:

    log.info("decline: owner rejected order")

    return {
        "reply": (
            "Sorry, your order cannot be confirmed right now. "
            "The nursery owner will contact you."
        )
    }
