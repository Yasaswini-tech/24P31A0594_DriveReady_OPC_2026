# Day 1 – LLM Fundamentals & First API Call

## Drive Ready – AI Agents | OPC Initiative 2026

**Institution:** Aditya University  
**Program:** Department of Technical Training  
**Author:** Janapa Yasaswini

## Overview

The objective of Day 1 is to understand how Large Language
Models (LLMs) work and build an AI-powered customer support
assistant using Python and the Groq API.

## Concepts Covered

- Introduction to Artificial Intelligence
- Large Language Models (LLMs)
- Next-token prediction
- Tokenization and token usage
- Temperature and response generation
- Memory and conversation history
- Context window
- AI hallucinations
- Role of an AI Engineer
- Making the first API call

## Technologies Used

- Python
- Groq API
- OpenAI Python SDK
- GPT-OSS-20B
- Google Colab
- GitHub

## Case Study – Sweet Crumbs Home Bakery

An AI-powered bakery assistant designed to answer customer
queries based on predefined business information.

### Business Facts

- Orders require 24 hours' notice.
- Eggless versions are available for all cakes.
- Plum Cake: Rs. 500
- Chocolate Cake: Rs. 650
- Cupcake: Rs. 80

### Implementation

1. Initialize the API client.
2. Define the system prompt with business facts and rules.
3. Send the customer's question to the LLM.
4. Generate a response using temperature 0.2.
5. Display the response and token usage.

## Practical Tasks

- Make the first LLM API call.
- Compare responses at temperatures 0.2 and 1.2.
- Explore hallucinations by removing business facts.
- Understand memory using conversation history.
- Compare English and Telugu token usage.
- Customize the system prompt for a selected business.

## Installation

Install the required Python library:

```bash
pip install openai
```

Configure your Groq API key securely before running the program.

## Execution

```bash
python task.py
```

## Sample Input

Can I get an eggless cake today evening?

## Expected Output

Eggless cakes are available! However, we require at least
24 hours' notice for all orders.

## Learning Outcomes

- Understand the fundamentals of LLMs.
- Connect AI models using APIs.
- Design structured system prompts.
- Understand temperature and token usage.
- Reduce hallucinations using business-specific facts.
- Build a basic AI-powered business assistant.

## Security

API keys must not be hardcoded or uploaded to GitHub.

---

**Learn. Build. Implement. Grow.**
