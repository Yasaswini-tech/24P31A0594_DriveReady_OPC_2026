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
    if type(qty) is not int or qty <= 0:
        raise ValueError("Invalid quantity")

    return SERVICES[item.lower().strip()] * qty


def is_available(item: str) -> bool:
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
        question = input("Customer: ").strip()

        if question.lower() == "exit":
            return

        if question == "/reset":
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
            print("Answer:", answer)
            print("Result:", status)

        except Exception as e:
            errors += 1
            outcomes.append("ERROR")
            print("ERROR:", type(e).__name__)

    total = len(rows)

    print("\n========== TEST RESULTS ==========")
    print("Passed:", passed)
    print("Total:", total)
    print("Errors:", errors)

    if total:
        print(f"Accuracy: {passed / total:.0%}")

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

        print(f"{label}: {passed}/{total}")
        print("API Errors:", errors)

    if not any(r[2] for r in results.values()):
        improvement = (
            results["Improved"][0]
            - results["Baseline"][0]
        )

        print("Improvement:", improvement)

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

    print(result["messages"][-1].content)


def main():
    key = os.getenv("GROQ_API_KEY", "").strip()

    if not key:
        print("Please configure your GROQ_API_KEY.")
        return

    os.environ["GROQ_API_KEY"] = key

    while True:
        print("\n========== DRIVE READY | DAY 3 ==========")
        print("1. Bakery Chatbot")
        print("2. Bakery Tests")
        print("3. Pixel Studio Chatbot")
        print("4. Prompt and Temperature Experiments")
        print("5. LangChain Agent Preview")
        print("6. Day-4 Function Demo")
        print("7. Exit")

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
                print("Two posters: Rs",
                      get_price("poster design", 2))

                print("Logo design listed:",
                      is_available("logo design"))

                print("Video editing listed:",
                      is_available("video editing"))

            elif choice == "7":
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
