import csv
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.2,
    max_retries=3
)

MENU = {
    "snake plant": 450,
    "money plant": 150,
    "rose plant": 250,
    "tulsi plant": 80,
    "peace lily": 350,
    "areca palm": 550,
    "aloe vera": 120,
    "cactus": 100
}


def save_order(
    order: dict,
    path: str = "data/orders.csv"
) -> None:
    """Save an owner-approved nursery order."""

    os.makedirs("data", exist_ok=True)

    is_new = not os.path.exists(path)

    with open(path, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=[
                "name",
                "item",
                "qty",
                "date",
                "total"
            ]
        )

        if is_new:
            writer.writeheader()

        writer.writerow({
            "name": order["name"],
            "item": order["item"],
            "qty": order["qty"],
            "date": order["date"],
            "total": order["total"]
        })
