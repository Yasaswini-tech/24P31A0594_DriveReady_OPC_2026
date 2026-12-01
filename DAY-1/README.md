 # Day 01 - LLM Fundamentals and First API Call

## Drive Ready - AI Agents | OPC Initiative 2026

![Python](https://img.shields.io/badge/Python-3776AB)
![Groq](https://img.shields.io/badge/Groq-F55036)
![LLM](https://img.shields.io/badge/LLM-GPT--OSS--20B-blue)
![Level](https://img.shields.io/badge/Level-1-green)

## Student Details

| Field | Details |
|-------|---------|
| Name | Janapa Yasaswini |
| Roll Number | 24P31A0594 |
| Institution | Aditya University |
| Program | Drive Ready OPC 2026 |
| Level | Level 1 - Fundamentals |
| Day | 01 |

## Objective

To understand Large Language Models and their
fundamental behaviour through practical API calls,
prompt engineering, temperature experimentation,
token analysis and business-oriented applications.

## Problem Statement

Small businesses spend considerable time answering
repeated customer questions about prices, products
and business policies.

An LLM-powered assistant can help answer these
questions using predefined business knowledge.

The assistant must avoid inventing information
or making unsupported promises.

## Concepts Covered

1. Artificial Intelligence and APIs
2. Large Language Models
3. Next-Token Prediction
4. Tokens
5. Temperature
6. Conversation Memory
7. Context Window
8. Hallucination
9. System and User Messages
10. AI Engineering Fundamentals
11. API Authentication
12. Business Prompt Engineering

## Technology Stack

| Technology | Purpose |
|------------|---------|
| Python | Application development |
| OpenAI SDK | API communication |
| Groq API | LLM inference |
| GPT-OSS-20B | Language model |
| VS Code | Development environment |
| GitHub | Version control |

## Case Study 1 - Sweet Crumbs Home Bakery

Sweet Crumbs is a home bakery that receives orders
and customer enquiries through chat.

The assistant helps answer repeated questions
about products, prices and ordering policies.

### Product Catalogue

| Product | Price |
|---------|-------|
| Vanilla Cake | Rs 500 |
| Chocolate Cake | Rs 650 |
| Cupcake | Rs 80 |

Vanilla Cake replaces Plum Cake in the original
workshop example.

### Business Facts

- Products are baked to order.
- Orders require 24 hours notice.
- Eggless versions are available.
- Product prices follow the given catalogue.

### Business Rules

- Never promise delivery times.
- Never invent unsupported information.
- Refer unknown information to the owner.
- Respond in English or Telugu.
- Keep responses under 50 words.

## Case Study 2 - Pixel Studio

Pixel Studio is a demonstration digital design
business offering creative design services.

### Service Catalogue

| Service | Price |
|---------|-------|
| Logo Design | Rs 500 |
| Poster Design | Rs 300 |
| Social Media Banner | Rs 400 |

### Five Business Facts

1. Pixel Studio provides digital design services.
2. Logo design costs Rs 500.
3. Poster design costs Rs 300.
4. Social media banner costs Rs 400.
5. Requests require 48 hours notice.

### Three Business Rules

1. Never invent business information.
2. Never promise delivery or confirm bookings.
3. Refer unknown information to the owner.

## System Architecture

```mermaid
flowchart TD
    A[Customer Input] --> B[Python Application]
    B --> C[System and User Messages]
    C --> D[Groq API]
    D --> E[GPT-OSS-20B]
    E --> F[Generated Response]
    E --> G[Token Usage]
    F --> H[Customer]
    G --> I[Experiment Analysis]
```

## Task 1 - First API Call

The OpenAI Python SDK connects to the Groq API
using an API key and a custom base URL.

The first request generates a simple joke.

This demonstrates successful communication
between a Python application and an LLM.

## Task 2 - Bakery Assistant

A system prompt containing the bakery's facts
and rules is passed to the language model.

The assistant responds to customer enquiries
about prices, products and ordering policies.

The assistant uses a temperature of 0.2.

## Task 3 - Temperature Experiment

The same tagline generation question is executed
three times at each temperature.

| Temperature | Attempts |
|-------------|----------|
| 0.2 | 3 |
| 1.2 | 3 |

The program displays all generated responses
and counts the number of unique responses.

Lower temperatures generally encourage
consistency, while higher temperatures may
increase variation.

Actual results depend on the model.

## Task 4 - Hallucination Experiment

The delivery question is tested using:

- A prompt containing business facts and rules.
- A prompt without business facts.

Both answers are compared to identify
unsupported business claims.

A hallucination may occur, but it is not
guaranteed in every experiment.

## Task 5 - Memory Experiment

Two independent API calls are executed.

First message:

My name is Ravi.

Second message:

What is my name?

The second request initially receives no
conversation history.

The experiment is repeated by passing the
earlier messages in the same conversation.

This demonstrates that conversation history
must be provided to the model.

## Task 6 - English and Telugu Token Comparison

The same question is sent in two languages.

English:

What is the price of a chocolate cake?

Telugu:

చాక్లెట్ కేక్ ధర ఎంత?

The program displays actual input, output
and total token counts.

The input token count includes both the
system prompt and the customer question.

The difference is calculated automatically.

## Task 7 - Own Business Assistant

The Pixel Studio assistant is implemented
using five business facts and three rules.

### Customer Questions

1. How much does a logo design cost?
2. Can I get two posters today?
3. Do you provide free revisions?

Additional customer questions can also be
entered interactively.

## Student Contribution - 10%

| Assigned Activity | Implementation |
|------------------|----------------|
| Temperature comparison | temperature_test() |
| Hallucination testing | hallucination_test() |
| Memory comparison | memory_test() |
| English vs Telugu tokens | token_test() |
| Custom business prompt | PIXEL |
| Three customer questions | pixel_studio() |
| Day 2 preparation | customer_faqs.txt |

All assigned practical exercises are included
in a single menu-driven application.

## Application Features

- Interactive command-line interface
- First API call demonstration
- Bakery customer assistant
- Custom business assistant
- English and Telugu support
- Token usage monitoring
- Temperature experimentation
- Hallucination analysis
- Conversation history demonstration
- Environment-based API authentication
- Basic error handling
- Combined experiment execution

## File Structure

```text
Day-1/
    task.py
    README.md
    requirements.txt
    customer_faqs.txt
    .gitignore
```

## Installation

```powershell
python -m pip install -r requirements.txt
```

## API Configuration

Create a Groq API key and configure it using
a PowerShell environment variable.

```powershell
$env:GROQ_API_KEY="YOUR_API_KEY"
```

Never expose the API key in source code
or GitHub repositories.

## Execution

```powershell
python task.py
```

## Application Menu

1. First API Call
2. Bakery Assistant
3. Temperature Experiment
4. Hallucination Experiment
5. Memory Experiment
6. English vs Telugu Tokens
7. Pixel Studio Assistant
8. Run All Experiments
9. Exit

## Test Cases

| Input | Expected Behaviour |
|-------|-------------------|
| Tell me a joke | Generate a joke |
| Price of vanilla cake | Rs 500 |
| Price of two cupcakes | Rs 160 |
| Do you make eggless cakes? | Eggless options available |
| Can I get a cake today evening? | Explain 24-hour notice |
| Do you deliver to Kakinada? | Check with the owner |
| What is my name without history? | Do not guess |
| What is my name with history? | Ravi |
| Price of logo design | Rs 500 |
| Can I get posters today? | Explain 48-hour notice |
| Are revisions free? | Check with the owner |

## Experiment Results

| Experiment | Result |
|------------|--------|
| First API Call | Pending execution |
| Bakery Assistant | Pending execution |
| Temperature 0.2 | Pending execution |
| Temperature 1.2 | Pending execution |
| Hallucination Comparison | Pending execution |
| Memory Comparison | Pending execution |
| English Token Count | Pending execution |
| Telugu Token Count | Pending execution |
| Pixel Studio Assistant | Pending execution |

Actual observations and token counts will
be recorded after running the application.

## Security Practices

- API keys are stored in environment variables.
- Sensitive files are excluded using .gitignore.
- Credentials are never committed to GitHub.
- API errors are handled without printing keys.

## Learning Outcomes

- Understand how LLM APIs work.
- Connect Python applications to Groq.
- Understand system and user messages.
- Observe temperature-based response variation.
- Identify potential hallucinations.
- Understand the role of conversation history.
- Compare token usage across languages.
- Create business-specific system prompts.
- Build reusable Python functions.

## Current Limitations

- No persistent conversation memory.
- No external tool calling.
- No database integration.
- No real order or booking confirmation.
- Prompt instructions cannot guarantee accuracy.

These capabilities will be explored in
upcoming workshop sessions.

## Preparation for Day 2

Ten frequently asked Pixel Studio customer
questions are included in customer_faqs.txt.

These questions will be used for prompt
engineering, chatbot development and testing.

## Conclusion

Day 1 establishes the foundation for developing
intelligent AI-powered business applications
using LLMs, API calls and business knowledge.

The practical experiments demonstrate how
language models respond to different prompts,
temperature settings and conversation histories.

---

Consistency | Practical Implementation |
Proper Documentation | Learning Progress
