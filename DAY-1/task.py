 import os
from openai import OpenAI

MODEL = "openai/gpt-oss-20b"

BAKERY_FACTS = """
We bake to order.
Orders need 24 hours notice.
All cakes have eggless versions.
Vanilla cake costs Rs 500.
Chocolate cake costs Rs 650.
Cupcake costs Rs 80.
"""

BAKERY_RULES = """
Never promise a delivery time.
If information is unknown, say:
"I'll check with the owner."
Reply in friendly English or Telugu.
Keep the response under 50 words.
"""

BAKERY = f"""
ROLE:
You are the assistant for Sweet Crumbs Home Bakery.

FACTS:
{BAKERY_FACTS}

RULES:
{BAKERY_RULES}
"""

PIXEL = """
ROLE:
You are the assistant for Pixel Studio.

FACTS:
1. We provide digital design services.
2. Logo design costs Rs 500.
3. Poster design costs Rs 300.
4. Social media banner costs Rs 400.
5. Requests need 48 hours notice.

RULES:
1. Never invent business information.
2. Never promise delivery or confirm bookings.
3. For unknown information, check with the owner.

FORMAT:
Friendly English or Telugu, under 50 words.
"""


def message(role, content):
    return {
        "role": role,
        "content": content
    }


def ask(messages, temperature=0.2):
    response = client.chat.completions.create(
        model=MODEL,
        temperature=temperature,
        messages=messages
    )

    answer = response.choices[0].message.content

    print("Assistant:", answer)

    if response.usage:
        print("Input Tokens:",
              response.usage.prompt_tokens)

        print("Output Tokens:",
              response.usage.completion_tokens)

        print("Total Tokens:",
              response.usage.total_tokens)

    return response


def request(system, question, temperature=0.2):
    print("\nCustomer:", question)

    return ask([
        message("system", system),
        message("user", question)
    ], temperature)


# Task 1: First API Call

def first_api():
    print("\n===== FIRST API CALL =====")

    request(
        "You are a funny joker.",
        "Tell me a joke."
    )


# Task 2: Bakery Assistant

def bakery_assistant():
    print("\n===== BAKERY ASSISTANT =====")

    request(
        BAKERY,
        "Can I get an eggless cake today evening?"
    )

    while True:
        q = input("\nCustomer: ").strip()

        if q.lower() == "exit":
            break

        if q:
            request(BAKERY, q)


# Task 3: Temperature Experiment

def temperature_test():
    print("\n===== TEMPERATURE EXPERIMENT =====")

    question = "Write a tagline for Sweet Crumbs."

    results = {}

    for temp in [0.2, 1.2]:

        print(f"\nTemperature: {temp}")

        results[temp] = []

        for i in range(3):

            print(f"\nAttempt {i + 1}")

            response = request(
                BAKERY,
                question,
                temp
            )

            results[temp].append(
                response.choices[0].message.content
            )

    print("\n===== COMPARISON =====")

    for temp, answers in results.items():
        unique = len(set(answers))

        print(f"Temperature {temp}:")
        print("Unique responses:", unique)

    print("\nObserve differences in creativity")
    print("and consistency between responses.")


# Task 4: Hallucination Experiment

def hallucination_test():
    print("\n===== HALLUCINATION EXPERIMENT =====")

    question = "Do you deliver to Kakinada?"

    print("\nWITH BUSINESS FACTS")

    request(BAKERY, question)

    print("\nWITHOUT BUSINESS FACTS")

    weak_prompt = f"""
    You are the assistant for Sweet Crumbs.

    {BAKERY_RULES}
    """

    request(weak_prompt, question)

    print("\nObservation:")
    print("Check whether either answer invents")
    print("unsupported delivery information.")


# Task 5: Memory Experiment

def memory_test():
    print("\n===== MEMORY EXPERIMENT =====")

    system = """
    You are a helpful assistant.
    Never guess personal information.
    """

    print("\nWITHOUT MEMORY")

    first = request(
        system,
        "My name is Ravi."
    )

    request(
        system,
        "What is my name?"
    )

    print("\nWITH CONVERSATION HISTORY")

    messages = [
        message("system", system),
        message("user", "My name is Ravi."),
        message(
            "assistant",
            first.choices[0].message.content or ""
        ),
        message("user", "What is my name?")
    ]

    ask(messages)

    print("\nObservation:")
    print("The model needs previous messages")
    print("to remember earlier information.")


# Task 6: Token Comparison

def token_test():
    print("\n===== TOKEN COMPARISON =====")

    print("\nENGLISH QUESTION")

    eng = request(
        BAKERY,
        "What is the price of a chocolate cake?"
    )

    print("\nTELUGU QUESTION")

    tel = request(
        BAKERY,
        "చాక్లెట్ కేక్ ధర ఎంత?"
    )

    if eng.usage and tel.usage:

        print("\n===== TOKEN RESULTS =====")

        print("English Input Tokens:",
              eng.usage.prompt_tokens)

        print("Telugu Input Tokens:",
              tel.usage.prompt_tokens)

        diff = (
            tel.usage.prompt_tokens
            - eng.usage.prompt_tokens
        )

        print("Difference:", diff)

        if diff > 0:
            print("Telugu used more input tokens.")

        elif diff < 0:
            print("English used more input tokens.")

        else:
            print("Both used equal input tokens.")


# Task 7: Own Business

def pixel_studio():
    print("\n===== PIXEL STUDIO ASSISTANT =====")

    questions = [
        "How much does a logo design cost?",
        "Can I get two posters today?",
        "Do you provide free revisions?"
    ]

    for q in questions:
        request(PIXEL, q)

    while True:
        q = input("\nCustomer: ").strip()

        if q.lower() == "exit":
            break

        if q:
            request(PIXEL, q)


# Task 8: Run All Assigned Experiments

def run_all():
    first_api()

    print("\n===== BAKERY DEMO =====")

    request(
        BAKERY,
        "Can I get an eggless cake today evening?"
    )

    temperature_test()
    hallucination_test()
    memory_test()
    token_test()

    print("\n===== PIXEL STUDIO DEMO =====")

    for q in [
        "How much does a logo design cost?",
        "Can I get two posters today?",
        "Do you provide free revisions?"
    ]:
        request(PIXEL, q)

    print("\nAll Day-1 experiments completed.")


# Main Program

def main():
    global client

    key = os.getenv("GROQ_API_KEY", "").strip()

    if not key:
        print("Please configure GROQ_API_KEY.")
        return

    client = OpenAI(
        api_key=key,
        base_url="https://api.groq.com/openai/v1",
        timeout=30,
        max_retries=2
    )

    tasks = {
        "1": first_api,
        "2": bakery_assistant,
        "3": temperature_test,
        "4": hallucination_test,
        "5": memory_test,
        "6": token_test,
        "7": pixel_studio,
        "8": run_all
    }

    while True:

        print("\n======================================")
        print("       DRIVE READY | DAY 01")
        print("======================================")
        print("1. First API Call")
        print("2. Bakery Assistant")
        print("3. Temperature Experiment")
        print("4. Hallucination Experiment")
        print("5. Memory Experiment")
        print("6. English vs Telugu Tokens")
        print("7. Pixel Studio Assistant")
        print("8. Run All Experiments")
        print("9. Exit")
        print("======================================")

        choice = input("Choose: ").strip()

        if choice == "9":
            print("Thank you! Goodbye.")
            break

        if choice not in tasks:
            print("Invalid choice.")
            continue

        try:
            tasks[choice]()

        except Exception as e:
            print("Error:", type(e).__name__)
            print("Check API key, internet and rate limits.")


if __name__ == "__main__":
    try:
        main()

    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye!")
