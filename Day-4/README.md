
# 🌱 Day 4 – GreenLeaf Plant Nursery AI Agent & Structured Order Extraction

## 👩‍🎓 Student Details

- **Name:** Janapa Yasaswini
- **Roll Number:** 24P31A0594
- **Department:** Computer Science and Engineering
- **University:** Aditya University
- **Program:** Drive Ready – AI Agents
- **Initiative:** One Person Company (OPC) 2026

---

## 📌 Project Overview

This project focuses on building AI-powered applications using LangChain and Groq LLM.

It consists of two implementations:

1. **GreenLeaf Plant Nursery AI Agent:** An interactive AI assistant that responds to customer queries about plant prices and catalogue availability using custom tools.
2. **Structured Order Extraction:** An LLM-based system that extracts customer order details from unstructured messages and converts them into structured JSON using Pydantic.

Both implementations use the `openai/gpt-oss-20b` model through Groq.

---

## 🎯 Objective

- Understand how to create AI agents using LangChain.
- Implement custom tools using the `@tool` decorator.
- Learn how agents interact with external Python functions.
- Understand system prompts and agent behaviour.
- Extract structured information from natural language.
- Implement structured output using Pydantic.
- Validate extracted information using Pydantic models.
- Understand practical applications of LLMs in business automation.

---

## 📝 Tasks Completed

### Task 1: GreenLeaf Plant Nursery AI Agent

- Created an AI-powered customer assistant.
- Configured the Groq LLM using ChatGroq.
- Created a plant catalogue with predefined prices.
- Implemented `get_price()` to calculate plant prices.
- Implemented `is_available()` to check catalogue listings.
- Integrated custom tools with a LangChain agent.
- Designed a system prompt to control the assistant's responses.
- Added English and Telugu language support.
- Implemented an interactive conversation loop.

### Task 2: Structured Order Extraction

- Created a Pydantic `Order` model.
- Defined customer order fields using `BaseModel` and `Field`.
- Used `Literal` to restrict plant names to catalogue options.
- Implemented quantity validation using `ge=1`.
- Used `with_structured_output()` to extract structured information.
- Processed five unstructured customer messages.
- Converted extracted information into JSON format.
- Calculated total plant prices based on extracted quantities.
- Displayed validation success or failure.

---

## 🛠️ Tools and Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| LangChain | AI agent development |
| LangChain Groq | Integration with Groq LLM |
| Groq API | Accessing the language model |
| GPT-OSS-20B | Language model |
| Pydantic | Data validation and structured output |
| `@tool` | Creating custom agent tools |
| `getpass` | Secure API key input |
| JSON | Structured order representation |

---

## 💻 Implementation Details

### 1. AI Agent with Custom Tools

**File:** `plant_nursery_agent.py`

Created an interactive AI agent for GreenLeaf Plant Nursery.

**Custom Tools:**

- `get_price(item, qty)` – Calculates the total price of plants.
- `is_available(item)` – Checks whether a plant is listed in the catalogue.

**Plant Catalogue:**

| Plant | Price |
|---|---:|
| Money Plant | Rs 150 |
| Aloe Vera | Rs 100 |
| Rose Plant | Rs 200 |
| Snake Plant | Rs 250 |

The agent uses `create_agent()` to connect the LLM with the custom tools.

It follows a system prompt that defines its role, rules, and response format.

### 2. Structured Order Extraction

**File:** `structured_order_extractor.py`

Developed a structured information extraction system using Groq LLM and Pydantic.

**Order Model Fields:**

- `name` – Customer name.
- `item` – Plant name.
- `qty` – Order quantity.
- `date` – Requested order date.
- `with_pot` – Whether pots are required.

Used:

`llm.with_structured_output(Order)`

This converts informal customer messages into structured Pydantic objects.

The extracted order is converted into JSON using:

`order.model_dump_json(indent=4)`

The program also calculates the total plant price using the catalogue.

---

## 📤 Output / Results

### Task 1: AI Agent

Example customer interaction:

```text
Welcome to GreenLeaf Plant Nursery AI Agent!

You: What is the price of 3 money plants?

Bot: 3 x money plant = Rs 450

You: Is aloe vera available?

Bot: Aloe vera is listed in our catalogue.
```

### Task 2: Structured Order Extraction

**Input:**

```text
hey ravi here need 3 money plants fr friday with pots pls
```

**Expected Structured Output:**

```json
{
    "name": "ravi",
    "item": "money plant",
    "qty": 3,
    "date": "friday",
    "with_pot": true
}
```

**Price Calculation:**

```text
Plant Total Price: Rs 450
Validation: SUCCESS
```

The structured extraction program successfully processes five predefined customer messages, subject to successful LLM extraction and validation.

---

## 📚 Key Learnings

- Learned how to build AI agents using LangChain.
- Understood how custom tools work with LLMs.
- Learned how to use `@tool` and `create_agent()`.
- Understood the importance of system prompts.
- Explored structured output generation using Groq.
- Learned how to define data models using Pydantic.
- Understood data validation using `Field` and `Literal`.
- Practiced converting unstructured text into structured JSON.
- Explored real-world applications of AI in customer support and business automation.

---

## 🚀 Conclusion

Through these two implementations, I gained practical experience in building AI agents and structured information extraction systems using LangChain, Groq, and Pydantic.

The project demonstrates how Large Language Models can be used to automate customer interactions, perform tool-based operations, and extract meaningful structured data from natural language.

---

## 👩‍💻 Submitted By

**Janapa Yasaswini**  
**Roll No:** 24P31A0594  
**Department:** Computer Science and Engineering  
**Aditya University**

**Program:** Drive Ready – AI Agents  
**Initiative:** One Person Company (OPC) 2026
