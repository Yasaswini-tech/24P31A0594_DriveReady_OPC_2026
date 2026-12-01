 # Day 03 - Your First AI Agent with LangChain

## Drive Ready - AI Agents | OPC Initiative 2026

Student: Janapa Yasaswini
Roll Number: 24P31A0594

## Objective

To understand AI agent foundations, implement
LangChain-based assistants and evaluate their
performance using automated regression testing.

## Concepts Covered

- Chatbot vs AI Agent
- Traditional AI, Generative AI and Agentic AI
- Four components of an AI Agent
- ReAct architecture
- LangChain
- Prompt Templates
- Conversation Memory
- Output Parsers
- Automated Testing
- Temperature Experimentation

## Technology Stack

- Python
- LangChain
- Groq API
- GPT-OSS-20B
- CSV
- VS Code

## Case Study 1 - Sweet Crumbs Home Bakery

| Product | Price |
|---------|-------|
| Vanilla Cake | Rs 500 |
| Chocolate Cake | Rs 650 |
| Cupcake | Rs 80 |

Business Rules:

- Orders require 24 hours notice.
- Eggless options are available.
- Unknown information is referred to the owner.
- No false delivery promises.
- Responses remain short and friendly.

## Case Study 2 - Pixel Studio

Pixel Studio is a demonstration digital design
business that provides affordable design services.

| Service | Price |
|---------|-------|
| Logo Design | Rs 500 |
| Poster Design | Rs 300 |
| Social Media Banner | Rs 400 |

Design requests require 48 hours notice.

## Architecture

```mermaid
flowchart TD
    A[Customer Input] --> B[Prompt Template]
    B --> C[Conversation Memory]
    C --> D[Groq LLM]
    D --> E[Output Parser]
    E --> F[Final Response]
```

## Agent Components

| Component | Purpose |
|-----------|---------|
| Brain | LLM for processing requests |
| Instructions | System prompt and business rules |
| Memory | Recent conversation history |
| Tools | External functions and actions |

Day 3 introduces the agent architecture.
Actual tool registration is planned for Day 4.

## Features

- Bakery chatbot
- Pixel Studio chatbot
- Conversation memory
- Memory reset functionality
- Automated CSV-based testing
- Prompt improvement comparison
- Temperature experimentation
- LangChain agent demonstration
- Python functions for Day 4
- Error handling

## Student Contribution - 30%

The student implementation includes:

1. Creating a custom business assistant.
2. Preparing ten business test cases.
3. Comparing baseline and improved prompts.
4. Comparing different temperature settings.
5. Preparing business functions for Day 4.
6. Calculating automated test accuracy.

## File Structure

```text
Day-3/
    task.py
    README.md
    tests.csv
    bakery_tests.csv
```

## Installation

```bash
python -m pip install -U langchain langchain-groq
```

## API Configuration

Configure the Groq API key using PowerShell.

```powershell
$env:GROQ_API_KEY="YOUR_API_KEY"
```

Never upload API keys to GitHub.

## Execution

```bash
python task.py
```

## Application Menu

1. Bakery Chatbot
2. Bakery Tests
3. Pixel Studio Chatbot
4. Prompt and Temperature Experiments
5. LangChain Agent Preview
6. Day-4 Function Demo
7. Exit

## Testing Strategy

Each test contains a customer question and an
expected keyword or value.

The program compares the generated response
with the expected result.

Accuracy = Passed Tests / Total Tests * 100

Keyword matching is a basic evaluation method
and does not guarantee complete answer correctness.

## Experiment Results

| Experiment | Total Tests | Passed |
|------------|-------------|--------|
| Bakery Assistant | 5 | Pending |
| Baseline Prompt | 10 | Pending |
| Improved Prompt | 10 | Pending |
| Temperature 1.0 - Run 1 | 10 | Pending |
| Temperature 1.0 - Run 2 | 10 | Pending |

Actual results will be recorded after execution.

## Learning Outcomes

- Understood the foundations of AI agents.
- Learned to build LangChain applications.
- Implemented short-term conversation memory.
- Created automated regression tests.
- Understood the effect of prompt engineering.
- Explored temperature-based response variation.
- Prepared reusable functions for tool calling.

## Day 4 Preparation

The following Python functions are prepared:

- get_price(item, qty)
- is_available(item)

These functions can be converted into agent tools
using the LangChain @tool decorator.

## Conclusion

Day 3 establishes the foundation for building
intelligent business assistants using LangChain,
structured prompts, memory and automated testing.

The next stage introduces real tool execution
and business automation.

## Agent or Not? - Business Task Classification

| Business Task | Technology | Reason |
|---------------|------------|--------|
| Calculate design prices | Plain Python | Fixed calculation |
| Generate promotional content | One LLM Call | Text generation |
| Manage customer bookings | AI Agent | Requires multiple tools and decisions |
