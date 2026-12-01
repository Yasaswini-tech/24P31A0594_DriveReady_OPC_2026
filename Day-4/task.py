import os
from typing import Literal
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_groq import ChatGroq
from langchain_core.messages import AIMessage, ToolMessage
from pydantic import BaseModel, Field, ValidationError
import gspread

MENU = {
    "vanilla cake": 500,
    "chocolate cake": 650,
    "cupcake": 80
}

SERVICES = {
    "logo design": 500,
    "poster design": 300,
    "social media banner": 400
}

HOURS = dict.fromkeys([
    "monday", "tuesday", "wednesday",
    "thursday", "friday", "saturday"
], "9 am to 8 pm")

HOURS["sunday"] = "10 am to 6 pm"


class Order(BaseModel):
    name: str = Field(min_length=1)
    item: Literal[
        "vanilla cake", "chocolate cake", "cupcake"
    ]
    qty: int = Field(ge=1, strict=True)
    date: str = Field(min_length=1)
    eggless: bool


class Booking(BaseModel):
    name: str = Field(min_length=1)
    item: Literal[
        "logo design", "poster design",
        "social media banner"
    ]
    qty: int = Field(ge=1, strict=True)
    date: str = Field(min_length=1)


def quote(menu, item, qty):
    item = item.lower().strip()

    if qty < 1:
        return "Quantity must be at least 1."

    if item not in menu:
        return f"Not on the menu: {item}. Available: {', '.join(menu)}."

    return f"{qty} x {item} = Rs {menu[item] * qty}"


@tool
def get_price(item: str, qty: int = 1) -> str:
    """Calculate bakery price, e.g. vanilla cake, qty 2."""
    return quote(MENU, item, qty)


@tool
def is_open(day: str) -> str:
    """Check bakery opening hours for a weekday."""
    return HOURS.get(
        day.lower().strip(),
        "Please give a valid weekday."
    )


@tool
def get_service_price(item: str, qty: int = 1) -> str:
    """Calculate design service price, e.g. poster design, qty 2."""
    return quote(SERVICES, item, qty)


@tool
def is_available(item: str) -> str:
    """Check whether a design service is listed in the catalogue."""
    if item.lower().strip() in SERVICES:
        return "Available in catalogue"

    return "Not in catalogue"


@tool
def tool1(item: str, qty: int = 1) -> str:
    """Does stuff."""
    return quote(SERVICES, item, qty)


def save_row(env, header, row):
    key = os.getenv(
        "GOOGLE_APPLICATION_CREDENTIALS", ""
    ).strip()

    sheet_id = os.getenv(env, "").strip()

    if not key or not sheet_id:
        return "Not saved: configure Google Sheets credentials."

    print("Review proposed row:", row)

    approval = input(
        "Save this record? (yes/no): "
    ).strip().lower()

    if approval != "yes":
        return "Not saved: approval declined."

    try:
        client = gspread.service_account(filename=key)

        ws = client.open_by_key(sheet_id).sheet1

        current = ws.row_values(1)

        if not current:
            ws.append_row(
                header,
                value_input_option="RAW"
            )

        elif current != header:
            return "Not saved: sheet header mismatch."

        ws.append_row(
            row,
            value_input_option="RAW"
        )

        return f"Saved successfully. Total Rs {row[-1]}."

    except Exception as e:
        return (
            f"Sheet write not confirmed: {type(e).__name__}. "
            "Check the sheet before retrying."
        )


@tool
def log_order(
    name: str,
    item: str,
    qty: int,
    date: str,
    eggless: bool
) -> str:
    """Save a bakery order after collecting all fields and customer agreement."""

    try:
        o = Order(
            name=name.strip(),
            item=item.lower().strip(),
            qty=qty,
            date=date.strip(),
            eggless=eggless
        )

    except ValidationError:
        return "Not saved: invalid order details."

    return save_row(
        "BAKERY_SHEET_ID",
        [
            "name", "item", "qty",
            "date", "eggless", "total"
        ],
        [
            o.name,
            o.item,
            o.qty,
            o.date,
            "yes" if o.eggless else "no",
            MENU[o.item] * o.qty
        ]
    )


@tool
def log_booking(
    name: str,
    item: str,
    qty: int,
    date: str
) -> str:
    """Save a Pixel Studio booking after collecting all fields and agreement."""

    try:
        b = Booking(
            name=name.strip(),
            item=item.lower().strip(),
            qty=qty,
            date=date.strip()
        )

    except ValidationError:
        return "Not saved: invalid booking details."

    return save_row(
        "PIXEL_SHEET_ID",
        ["name", "item", "qty", "date", "total"],
        [
            b.name,
            b.item,
            b.qty,
            b.date,
            SERVICES[b.item] * b.qty
        ]
    )


BAKERY = """
You are Sweet Crumbs Home Bakery assistant.

RULES:
Orders require 24 hours notice.
Eggless versions are available.

Use get_price for prices.
Use is_open for opening hours.
Never invent prices or delivery information.

Before saving, collect:
- Customer name
- Item
- Positive quantity
- Pickup date
- Eggless preference

Ask for explicit customer agreement.
Do not save incomplete or invalid orders.
Do not save orders violating the notice policy.
Only say saved when the tool confirms success.
A saved request is not guaranteed fulfillment.

For unknown information, check with the owner.
Reply in English or Telugu under 60 words.
"""


PIXEL = """
You are Pixel Studio assistant.

RULES:
Design requests require 48 hours notice.

Use pricing tools to calculate costs.
Use is_available to check catalogue membership.
Never invent services or promise completion.

Collect customer name, service, quantity
and deadline before saving a booking.

Ask for explicit customer agreement.
Do not save invalid or incomplete bookings.
Do not save bookings violating the notice policy.
Only confirm saving after tool success.

For unknown information, check with the owner.
Reply in English or Telugu under 60 words.
"""


def invoke(agent, messages, trace=False):
    result = agent.invoke(
        {"messages": messages},
        config={"recursion_limit": 12}
    )["messages"]

    fresh = result[len(messages):]

    if trace:
        for m in result[len(messages) - 1:]:
            m.pretty_print()

        tool_calls = sum(
            len(m.tool_calls)
            for m in fresh
            if isinstance(m, AIMessage)
        )

        model_calls = sum(
            isinstance(m, AIMessage)
            for m in fresh
        )

        tool_results = sum(
            isinstance(m, ToolMessage)
            for m in fresh
        )

        print("Tool calls:", tool_calls)
        print("Model calls:", model_calls)
        print("Tool results:", tool_results)

    return result


def chat(agent):
    history = []

    print("Type exit to return.")
    print("Type /reset to clear memory.")

    while True:
        q = input("\nCustomer: ").strip()

        if q.lower() == "exit":
            return

        if q == "/reset":
            history = []
            print("Memory cleared.")
            continue

        if not q:
            continue

        try:
            history = invoke(
                agent,
                history + [
                    {"role": "user", "content": q}
                ],
                True
            )

            print("Assistant:", history[-1].content)

        except Exception as e:
            print("Request failed:", type(e).__name__)
            print("Check the sheet before retrying a save.")


def extraction(llm):
    samples = [
        "Hi Ravi here, need 2 logos for 24 Dec",
        "I am Anu, 3 posters by Friday",
        "Kiran needs one social media banner next Monday",
        "Meera wants 2 poster designs for 18 Dec",
        "Arjun here, one logo design by 30 Dec"
    ]

    extractor = llm.with_structured_output(Booking)

    for text in samples:
        try:
            record = extractor.invoke(
                "Extract only the stated booking fields. "
                + text
            )

            print("\nInput:", text)
            print("Output:", record.model_dump())

        except Exception as e:
            print("Extraction failed:", type(e).__name__)


def local_tests():
    assert "1000" in get_price.invoke({
        "item": "vanilla cake", "qty": 2
    })

    assert "Not on" in get_price.invoke({
        "item": "donut"
    })

    assert "at least 1" in get_price.invoke({
        "item": "cupcake", "qty": 0
    })

    assert is_open.invoke({
        "day": "sunday"
    }) == "10 am to 6 pm"

    assert "600" in get_service_price.invoke({
        "item": "poster design", "qty": 2
    })

    for update in [
        {"qty": 0},
        {"item": "donut"},
        {"date": ""}
    ]:
        data = dict(
            name="Ravi",
            item="vanilla cake",
            qty=2,
            date="24 Dec",
            eggless=True
        )

        data.update(update)

        try:
            Order(**data)

        except ValidationError:
            continue

        raise AssertionError("Invalid order accepted")

    print("8 local checks passed.")
    print("No API calls or sheet writes used.")


def main():
    local_tests()

    key = os.getenv("GROQ_API_KEY", "").strip()

    if not key:
        print("Configure GROQ_API_KEY first.")
        return

    os.environ["GROQ_API_KEY"] = key

    llm = ChatGroq(
        model="openai/gpt-oss-20b",
        temperature=0.2,
        max_retries=3,
        timeout=30
    )

    bakery = create_agent(
        model=llm,
        tools=[
            get_price,
            is_open,
            log_order
        ],
        system_prompt=BAKERY
    )

    pixel = create_agent(
        model=llm,
        tools=[
            get_service_price,
            is_available,
            log_booking
        ],
        system_prompt=PIXEL
    )

    while True:
        print("\n========== DRIVE READY | DAY 4 ==========")
        print("1. Bakery Agent")
        print("2. Pixel Studio Agent")
        print("3. Five Structured Extraction Tests")
        print("4. Tool Description Experiment")
        print("5. Local Validation Tests")
        print("6. Exit")

        choice = input("Choose: ").strip()

        try:
            if choice == "1":
                chat(bakery)

            elif choice == "2":
                chat(pixel)

            elif choice == "3":
                extraction(llm)

            elif choice == "4":
                for tools in [
                    [tool1, is_available],
                    [get_service_price, is_available]
                ]:
                    a = create_agent(
                        model=llm,
                        tools=tools,
                        system_prompt=PIXEL
                    )

                    print("Tools:", [t.name for t in tools])

                    invoke(
                        a,
                        [{
                            "role": "user",
                            "content": "How much for 2 posters?"
                        }],
                        True
                    )

            elif choice == "5":
                local_tests()

            elif choice == "6":
                print("Goodbye!")
                break

            else:
                print("Invalid choice.")

        except Exception as e:
            print("Operation failed:", type(e).__name__)


if __name__ == "__main__":
    try:
        main()

    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye!")
