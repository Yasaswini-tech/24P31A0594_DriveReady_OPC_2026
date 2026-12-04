from typing import Literal
from typing_extensions import TypedDict
from pydantic import BaseModel, Field

from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt

from tools import llm, MENU, save_order


class Order(BaseModel):
    """A plant order collected from the customer."""

    name: str = Field(
        description="Customer's first name"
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

    qty: int = Field(
        description="Number of plants",
        ge=1
