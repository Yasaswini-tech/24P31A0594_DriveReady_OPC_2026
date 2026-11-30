"""Day 2: prompts, memory and Python fundamentals for AI agents."""
import os
import json
from functools import wraps
from openai import OpenAI, APIError, RateLimitError, AuthenticationError, APIConnectionError

MODEL = "openai/gpt-oss-20b"
MENU = {"vanilla cake": 500, "chocolate cake": 650, "cupcake": 80}
MAX_TURNS = 8  # number of recent messages, not pairs
RULES = ('Never promise a delivery time. If information is missing, say "I\'ll check with the owner." '
         'Remember the customer name and order when available. Never claim an order is confirmed.')


def make_prompt(business: str, menu: dict, facts: str, rules: str = RULES) -> str:
    """Build a Role-Facts-Rules-Format system prompt."""
    return (f"ROLE: Friendly assistant for {business}.\n"
            f"FACTS: Prices in rupees: {json.dumps(menu)}. {facts}\n"
            f"RULES: {rules}\n"
            "FORMAT: Under 50 words; match the customer's English or Telugu.")


FACTS = "Orders need 24 hours' notice. All cakes have eggless versions."
SYSTEM = make_prompt("Sweet Crumbs Home Bakery", MENU, FACTS)


def log_call(func):
    """Log a function's name and result while preserving its metadata."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        print(f"[log] {func.__name__} -> {result!r}")
        return result
    return wrapper


@log_call
def get_price(item: str, qty: int = 1, menu: dict = None) -> int:
    """Calculate the total price for a valid item and positive quantity."""
    catalogue = MENU if menu is None else menu
    if type(qty) is not int or qty <= 0:
        raise ValueError("Quantity must be a positive integer.")
    item = item.lower().strip()
    if item not in catalogue:
        raise ValueError("Item is not in the catalogue.")
    return catalogue[item] * qty


def message(role: str, content: str) -> dict:
    return {"role": role, "content": content}


def ask(client, messages: list, temperature: float = 0.3) -> str:
    """Send messages to Groq and return the model's text."""
    response = client.chat.completions.create(
        model=MODEL, messages=messages, temperature=temperature
    )
    reply = response.choices[0].message.content
    if not reply or not reply.strip():
        raise ValueError("The model returned no text.")
    return reply.strip()


class Chatbot:
    def __init__(self, client, system: str = SYSTEM, max_turns: int = MAX_TURNS):
        self.client = client
        self.system = system
        self.max_turns = max_turns
        self.history = []

    def chat(self, text: str) -> str:
        """Keep recent successful exchanges and always retain the system prompt."""
        # Keep complete user/assistant pairs, leaving room for the new question.
        pairs = max(0, (self.max_turns - 1) // 2)
        recent = self.history[-2 * pairs:] if pairs else []
        pending = recent + [message("user", text)]
        reply = ask(self.client, [message("system", self.system)] + pending)
        self.history = (pending + [message("assistant", reply)])[-self.max_turns:]
        return reply


def classify(client, text: str) -> str:
    """Classify a message using three few-shot examples."""
    messages = [message("system", "Label the message with exactly one word: order, question or complaint.")]
    for sample, label in [("Need 2 vanilla cakes for Friday", "order"),
                          ("Do you have eggless?", "question"),
                          ("The cake was dry yesterday", "complaint")]:
        messages += [message("user", sample), message("assistant", label)]
    label = ask(client, messages + [message("user", text)], 0.2).lower().strip()
    return label if label in {"order", "question", "complaint"} else "invalid label"


def extract_order(client, text: str) -> dict:
    """Extract and validate order JSON; missing details remain null."""
    prompt = ('Extract order details. Return ONLY a JSON object with keys name, item, qty, date, eggless. '
              'Use strings for name, item and date, a positive integer for qty, and boolean for eggless. '
              'Use null for missing information. Never invent details.')

    reply = ask(client, [
        message("system", prompt),
        message("user", text)
    ])

    order = json.loads(reply)

    if not isinstance(order, dict):
        raise ValueError("Invalid order format.")

    return order


def run_chatbot(client, system=SYSTEM):
    bot = Chatbot(client, system)

    print("\nAI Chatbot Started!")
    print("Type /reset to clear memory.")
    print("Type exit to return to the menu.")

    while True:
        text = input("\nCustomer: ").strip()

        if text.lower() == "exit":
            break

        if text == "/reset":
            bot.history.clear()
            print("Conversation memory cleared.")
            continue

        if not text:
            continue

        try:
            print("Assistant:", bot.chat(text))
        except (APIError, ValueError) as e:
            print("Error:", e)


def experiments(client):
    print("\n--- Few-Shot Classification ---")

    samples = [
        "I need two vanilla cakes",
        "Do you have eggless cakes?",
        "The cake was damaged",
        "What is the price of cupcakes?",
        "I want a chocolate cake tomorrow"
    ]

    for text in samples:
        print(text, "->", classify(client, text))

    print("\n--- JSON Order Extraction ---")

    order = extract_order(
        client,
        "I am Ravi. I need 2 eggless vanilla cakes tomorrow."
    )

    print(json.dumps(order, indent=4))

    print("\n--- Price Calculation ---")
    print("Total Price: Rs.", get_price("vanilla cake", 2))

    print("\n--- Memory Experiment ---")

    bot = Chatbot(client, max_turns=2)

    for text in [
        "My name is Ravi",
        "What is my name?",
        "What is the price of vanilla cake?",
        "What is my name?"
    ]:
        print("Customer:", text)
        print("Assistant:", bot.chat(text))


def main():
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        print("Please configure your GROQ_API_KEY.")
        return

    client = OpenAI(
        api_key=api_key,
        base_url="https://api.groq.com/openai/v1"
    )

    while True:
        print("\n" + "=" * 40)
        print("       DRIVE READY | DAY 2")
        print("=" * 40)
        print("1. Bakery Chatbot")
        print("2. Practical Experiments")
        print("3. Own Business - Pixel Studio")
        print("4. Exit")

        choice = input("Choose: ").strip()

        try:
            if choice == "1":
                run_chatbot(client)

            elif choice == "2":
                experiments(client)

            elif choice == "3":
                menu = {
                    "logo design": 500,
                    "poster design": 300,
                    "social media banner": 400
                }

                system = make_prompt(
                    "Pixel Studio",
                    menu,
                    "Design requests need 48 hours' notice."
                )

                run_chatbot(client, system)

            elif choice == "4":
                print("Thank you!")
                break

            else:
                print("Invalid choice.")

        except AuthenticationError:
            print("Invalid API key.")

        except RateLimitError:
            print("Rate limit reached. Try again later.")

        except APIConnectionError:
            print("Check your internet connection.")

        except (APIError, ValueError) as e:
            print("Error:", e)


if __name__ == "__main__":
    main()
