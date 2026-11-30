<div align="center">

# 🚀 Day 02 | Prompts, Memory & Python for AI Agents

### Drive Ready – AI Agents | OPC Initiative 2026

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Groq](https://img.shields.io/badge/Groq-API-F55036?style=for-the-badge)
![LLM](https://img.shields.io/badge/LLM-GPT--OSS--20B-725AC1?style=for-the-badge)
![JSON](https://img.shields.io/badge/JSON-Structured_Data-000000?style=for-the-badge)

**Learn • Build • Implement • Grow**

</div>

---

## 👩‍💻 Student Details

| Details     | Information                      |
| ----------- | -------------------------------- |
| Name        | Janapa Yasaswini                 |
| Roll Number | 24P31A0594                       |
| Institution | Aditya University                |
| Department  | Computer Science and Engineering |
| Program     | Drive Ready – AI Agents          |
| Initiative  | One Person Company (OPC) 2026    |

---

## 📌 Overview

Day 2 focuses on prompt engineering, conversation memory,
structured JSON responses and essential Python concepts
required for developing intelligent AI agents.

This task extends the Day-1 bakery assistant into a
multi-turn AI chatbot capable of remembering recent
customer conversations, extracting order details and
handling common API errors.

## 🎯 Objectives

- Understand system, user and assistant message roles.
- Design structured system prompts.
- Implement few-shot prompting.
- Extract structured information using JSON.
- Maintain conversation history.
- Implement functions, dictionaries and decorators.
- Handle API errors using exception handling.
- Apply AI concepts to real-world business scenarios.

---

## 🧠 Concepts Covered

| Concept            | Implementation                             |
| ------------------ | ------------------------------------------ |
| Message Roles      | System, User and Assistant                 |
| System Prompt      | Role, Facts, Rules and Format              |
| Few-Shot Prompting | Classification using examples              |
| JSON               | Structured order extraction and validation |
| Memory             | Conversation history and trimming          |
| Dictionaries       | Bakery menu management                     |
| Functions          | Reusable business logic                    |
| Type Hints         | Improved code readability                  |
| Decorators         | Function execution logging                 |
| Exception Handling | Graceful API error handling                |

---

## 🛠️ Technology Stack

- Python
- Groq API
- GPT-OSS-20B
- OpenAI Python SDK
- JSON
- Visual Studio Code
- Git and GitHub

---

## 🍰 Case Study – Sweet Crumbs Home Bakery

An intelligent customer support chatbot designed to answer
customer queries, remember recent conversations and extract
structured order information.

### Bakery Menu

| Product        | Price |
| -------------- | ----: |
| Vanilla Cake   |  ₹500 |
| Chocolate Cake |  ₹650 |
| Cupcake        |   ₹80 |

### Business Rules

- Orders require at least 24 hours' notice.
- Eggless versions are available for all cakes.
- Never promise a delivery time.
- Never generate incorrect business information.
- Refer unknown customer queries to the owner.
- Respond politely in English or Telugu.

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[Customer Input] --> B[System Prompt]
    B --> C[Conversation History]
    C --> D[Groq API]
    D --> E[GPT-OSS-20B]
    E --> F{Response Received?}
    F -->|Yes| G[Display AI Response]
    F -->|No| H[Handle Error]
    G --> I[Update Conversation Memory]
    I --> A
    H --> A
```

---

## ✨ Key Features

### 1. Intelligent Conversation Memory

Maintains recent customer messages and assistant responses,
allowing the chatbot to understand follow-up questions.

### 2. Structured Prompt Engineering

Uses four essential components:

- Role
- Facts
- Rules
- Format

### 3. Few-Shot Classification

Uses example messages to classify customer requests into:

- Order
- Question
- Complaint

### 4. Structured JSON Extraction

Converts natural language customer orders into structured
data that can be processed by Python.

Example:

```json
{
  "name": "Ravi",
  "item": "chocolate cake",
  "qty": 2,
  "date": "tomorrow",
  "eggless": true
}
```

### 5. Error Handling

Handles common API authentication errors, connection
errors, rate limits and invalid JSON responses.

### 6. Conversation Reset

Allows users to clear conversation history and start
a new conversation.

---

## 🧪 Practical Experiments

| Experiment             | Purpose                                        |
| ---------------------- | ---------------------------------------------- |
| Prompt Comparison      | Understand the importance of business rules    |
| Few-Shot Prompting     | Improve classification consistency             |
| JSON Extraction        | Convert customer messages into structured data |
| Memory Trimming        | Manage conversation history                    |
| Business Customization | Apply AI to an independent business            |

---

## 📊 Test Cases

| Test Case | Customer Input                | Expected Result              |
| --------- | ----------------------------- | ---------------------------- |
| TC-01     | Price of vanilla cake?        | ₹500                         |
| TC-02     | Price of two chocolate cakes? | ₹1300                        |
| TC-03     | Are eggless cakes available?  | Yes                          |
| TC-04     | Can I get a cake in one hour? | Requires 24 hours' notice    |
| TC-05     | My name is Ravi               | Retain name in recent memory |
| TC-06     | What is my name?              | Ravi, if retained in memory  |
| TC-07     | Do you deliver to Kakinada?   | Refer to owner               |
| TC-08     | I need two eggless cakes      | Extract order details        |
| TC-09     | /reset                        | Clear conversation history   |

---

## 💼 Own Business Implementation – Pixel Studio

Pixel Studio is an illustrative digital design business
that demonstrates how the same AI chatbot architecture
can be adapted to another One Person Company.

### Services

| Service             | Price |
| ------------------- | ----: |
| Logo Design         |  ₹500 |
| Poster Design       |  ₹300 |
| Social Media Banner |  ₹400 |

### Frequently Asked Questions

1. What services do you offer?
2. How much does a logo cost?
3. What is the price of a poster?
4. How much does a social media banner cost?
5. What is the price of two posters?
6. How early should I request a design?
7. Are revisions included?
8. Can I get a design today?
9. Do you offer refunds?
10. Can you deliver editable source files?

---

## ⚙️ Installation and Execution

### Step 1: Install the required library

```bash
pip install openai
```

### Step 2: Configure the API key

```powershell
$env:GROQ_API_KEY="YOUR_API_KEY"
```

### Step 3: Run the application

```bash
python task.py
```

### Application Menu

```text
DRIVE READY | DAY 2

1. Bakery Chatbot
2. Assigned Experiments
3. Own Business - Pixel Studio
4. Exit
```

---

## 📂 Folder Structure

```text
Day-2/
├── task.py
└── README.md
```

| File      | Description                                     |
| --------- | ----------------------------------------------- |
| task.py   | Python implementation and practical experiments |
| README.md | Project documentation                           |

---

## 🔐 Security and Responsible AI

- API keys are stored using environment variables.
- Credentials are never hardcoded in source files.
- JSON responses are validated before processing.
- Unknown business information is referred to the owner.
- Customer information must be handled responsibly.

---

## 📈 Day 1 vs Day 2

| Feature                 | Day 1 | Day 2    |
| ----------------------- | ----- | -------- |
| API Integration         | ✅    | ✅       |
| System Prompt           | ✅    | ✅       |
| Multi-turn Conversation | ❌    | ✅       |
| Conversation Memory     | ❌    | ✅       |
| Few-Shot Prompting      | ❌    | ✅       |
| JSON Extraction         | ❌    | ✅       |
| Decorators              | ❌    | ✅       |
| Error Handling          | Basic | Improved |
| Business Customization  | Basic | Extended |

---

## 📝 Results and Observations

The test cases above describe expected behaviour.
Actual results can be recorded after executing the
chatbot and its practical experiments.

Conversation memory is session-based and limited to
recent messages. Prompt engineering improves response
reliability but does not completely eliminate hallucinations.

---

## 🎓 Learning Outcomes

- Building context-aware AI chatbots.
- Designing effective system prompts.
- Managing conversation history.
- Working with structured JSON responses.
- Writing reusable Python functions.
- Handling common API failures.
- Applying AI to practical business automation.

---

## 🚀 Future Scope

- Autonomous AI agents
- Tool calling
- Persistent conversation memory
- Database integration
- Multi-agent collaboration
- Automated business workflows

---

<div align="center">

### From Simple API Calls to Intelligent AI Systems

**Day 02 | Drive Ready – AI Agents | OPC 2026**

**Consistency × Creativity × Implementation**

🌱 Learn. Build. Implement. Grow.

</div>
