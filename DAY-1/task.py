import os
from openai import OpenAI

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

SYSTEM = """
ROLE:
You are an assistant for Sweet Crumbs Home Bakery.

FACTS:
- Orders require 24 hours' notice.
- All cakes have eggless versions.
- Plum cake costs Rs. 500.
- Chocolate cake costs Rs. 650.
- Cupcake costs Rs. 80.

RULES:
- Never promise a delivery time.
- Never invent business information.
- If unsure, say "I'll check with the owner."

FORMAT:
Respond politely in English or Telugu.
Keep the response under 50 words.
"""

question = input("Customer: ")

response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    temperature=0.2,
    messages=[
        {"role": "system", "content": SYSTEM},
        {"role": "user", "content": question}
    ]
)

print("\nAI Assistant:", response.choices[0].message.content)

print("\nToken Usage:")
print("Input Tokens:", response.usage.prompt_tokens)
print("Output Tokens:", response.usage.completion_tokens)
print("Total Tokens:", response.usage.total_tokens)
