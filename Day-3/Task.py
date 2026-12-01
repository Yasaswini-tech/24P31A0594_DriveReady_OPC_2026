import os
import csv
from pathlib import Path
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser
from langchain.agents import create_agent

MODEL = "openai/gpt-oss-20b"
BASE = Path(__file__).resolve().parent

BAKERY = """
ROLE: Friendly assistant for Sweet Crumbs Home Bakery.

FACTS:
Vanilla cake: Rs 500
Chocolate cake: Rs 650
Cupcake: Rs 80
Orders need 24 hours notice.
All cakes have eggless versions.

RULES:
Never promise delivery time or place.
Never confirm orders.
Never invent business information.
For unknown information say:
"I'll check with the owner."
Calculate totals carefully.

FORMAT:
Friendly English or Telugu, under 50 words.
"""

PIXEL = """
ROLE: Friendly assistant for Pixel Studio.

FACTS:
Logo design: Rs 500
Poster design: Rs 300
Social media banner: Rs 400
Design requests need 48 hours notice.

RULES:
Never promise delivery or confirm bookings.
Never invent business information.
For unknown information say:
"I'll check with the owner."

FORMAT:
Friendly English or Telugu, under 50 words.
"""

IMPROVED = PIXEL + """
For quantity questions, multiply unit price
by quantity and state the total in digits.
"""

SERVICES = {
    "logo design": 500,
    "poster design": 300,
    "social media banner": 400
}


def get_price(item: str, qty: int = 1) -> int:
    """Calculate the total price of a design service."""

    if type(qty) is not int or qty <= 0:
        raise ValueError("Invalid quantity")

    item = item.lower().strip()

    if item not in SERVICES:
        raise ValueError("Service not available")

    return SERVICES[item] * qty


def is_available(item: str) -> bool:
    """Check whether a service exists in the catalogue."""

    return item.lower().strip() in SERVICES


def make_chain(system, temperature=0.3):
    llm = ChatGroq(
        model=MODEL,
        temperature=temperature,
        timeout=30,
        max_retries=1
    )

    prompt = ChatPromptTemplate.from_messages([
        ("system", system),
        MessagesPlaceholder("history"),
        ("human", "{question}")
    ])

    return prompt | llm | StrOutputParser()


def chat(system):
    chain = make_chain(system)
    history = []

    print("Type /reset to clear memory.")
    print("Type exit to return.")

    while True:
        question = input("\nCustomer: ").strip()

        if question.lower() == "exit":
            return

        if question.lower() == "/reset":
            history.clear()
            print("Memory cleared.")
            continue

        if not question:
            continue

        try:
            answer = chain.invoke({
                "history": history,
                "question": question
            })

            history.extend([
                ("human", question),
                ("ai", answer)
            ])

            history = history[-8:]

            print("Assistant:", answer)

        except Exception as e:
            print("Request failed:", type(e).__name__)


def run_tests(system, filename, temperature=0.3):
    chain = make_chain(system, temperature)

    with (BASE / filename).open(
        encoding="utf-8", newline=""
    ) as file:
        rows = list(csv.DictReader(file))

    passed = 0
    errors = 0
    outcomes = []

    for row in rows:
        try:
            answer = chain.invoke({
                "history": [],
                "question": row["question"]
            })

            expected = row["must_include"]

            ok = expected.casefold() in answer.casefold()

            passed += int(ok)
            status = "PASS" if ok else "FAIL"
            outcomes.append(status)

            print("\nQuestion:", row["question"])
            print("Expected:", expected)
            print("Answer:", answer)
            print("Result:", status)

        except Exception as e:
            errors += 1
            outcomes.append("ERROR")
            print("ERROR:", type(e).__name__)

    total = len(rows)

    print("\n========== TEST RESULTS ==========")
    print("Passed:", passed)
    print("Failed:", total - passed - errors)
    print("Total:", total)
    print("Errors:", errors)

    if total:
        accuracy = passed / total

        print(f"Accuracy: {accuracy:.0%}")

        if errors:
            print("Resolve API errors before evaluation.")

        elif accuracy >= 0.8:
            print("Target achieved!")

        else:
            print("Prompt improvement required.")

    return passed, total, errors, outcomes


def experiments():
    results = {}

    cases = [
        ("Baseline", PIXEL, 0.3),
        ("Improved", IMPROVED, 0.3),
        ("High Temperature 1", IMPROVED, 1.0),
        ("High Temperature 2", IMPROVED, 1.0)
    ]

    for label, system, temp in cases:
        print("\n---", label, "---")

        results[label] = run_tests(
            system, "tests.csv", temp
        )

    print("\n========== COMPARISON ==========")

    for label, result in results.items():
        passed, total, errors, outcomes = result

        print(f"\n{label}: {passed}/{total}")
        print("API Errors:", errors)

        if total:
            print(f"Accuracy: {passed / total:.0%}")

    if not any(r[2] for r in results.values()):
        improvement = (
            results["Improved"][0]
            - results["Baseline"][0]
        )

        print("\nImprovement in passed tests:", improvement)

        changed = (
            results["High Temperature 1"][3]
            != results["High Temperature 2"][3]
        )

        print("Test outcomes changed:", changed)

    else:
        print("Resolve API errors before comparison.")


def agent_demo():
    llm = ChatGroq(
        model=MODEL,
        temperature=0.3,
        timeout=30
    )

    agent = create_agent(
        model=llm,
        tools=[],
        system_prompt=BAKERY
    )

    result = agent.invoke({
        "messages": [
            {
                "role": "user",
                "content": "Do you make eggless cakes?"
            }
        ]
    })

    print("\n========== AGENT PREVIEW ==========")
    print(result["messages"][-1].content)
    print("Actual tool calling will be added on Day-4.")


def function_demo():
    print("\n========== DAY-4 FUNCTION DEMO ==========")

    print("Two posters: Rs",
          get_price("poster design", 2))

    print("Two logos: Rs",
          get_price("logo design", 2))

    print("Logo design listed:",
          is_available("logo design"))

    print("Video editing listed:",
          is_available("video editing"))


def business_classification():
    print("\n========== AGENT OR NOT? ==========")

    print("\n1. Calculate design prices")
    print("Technology: Plain Python")
    print("Reason: Fixed calculation")

    print("\n2. Generate promotional content")
    print("Technology: One LLM Call")
    print("Reason: Text generation")

    print("\n3. Manage customer bookings")
    print("Technology: AI Agent")
    print("Reason: Multiple tools and decisions")


def main():
    key = os.getenv("GROQ_API_KEY", "").strip()

    if not key:
        print("Please configure your GROQ_API_KEY.")
        return

    os.environ["GROQ_API_KEY"] = key

    while True:
        print("\n======================================")
        print("       DRIVE READY | DAY 03")
        print("======================================")
        print("1. Bakery Chatbot")
        print("2. Bakery Tests")
        print("3. Pixel Studio Chatbot")
        print("4. Prompt and Temperature Experiments")
        print("5. LangChain Agent Preview")
        print("6. Day-4 Function Demo")
        print("7. Business Task Classification")
        print("8. Exit")
        print("======================================")

        choice = input("Choose: ").strip()

        try:
            if choice == "1":
                chat(BAKERY)

            elif choice == "2":
                run_tests(BAKERY, "bakery_tests.csv")

            elif choice == "3":
                chat(IMPROVED)

            elif choice == "4":
                experiments()

            elif choice == "5":
                agent_demo()

            elif choice == "6":
                function_demo()

            elif choice == "7":
                business_classification()

            elif choice == "8":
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
