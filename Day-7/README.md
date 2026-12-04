
# 🌱 Day 7 – GreenLeaf Plant Nursery
## Building an AI Order Management System with Human Approval

---

## 👩‍🎓 Student Details

- **Student Name:** Yasaswini
- **Roll Number:** 24P31A0594
- **Project Name:** GreenLeaf Plant Nursery
- **Program:** DriveReady OPC 2026
- **Day:** 7

---

## 📌 Project Overview

Day 7 focuses on building an AI-powered order management system using **LangGraph, LangChain, and Groq LLM**.

The project is adapted for **GreenLeaf Plant Nursery**, where customers can enquire about plants and place orders through an AI-powered system.

The system uses different stages to process customer orders:

1. Collect customer order details.
2. Extract and validate order information.
3. Request owner approval.
4. Save approved orders.
5. Generate an order confirmation and invoice.

The main objective is to understand how AI agents can work together with human approval to perform real-world business tasks.

---

## 🎯 Objectives

- Understand agent workflows using LangGraph.
- Create structured outputs using Pydantic.
- Implement human-in-the-loop approval.
- Manage workflow states using LangGraph.
- Save approved customer orders into a CSV file.
- Generate automatic order invoices.
- Use Groq LLM for AI-powered responses.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| LangChain | Building AI agents |
| LangGraph | Managing workflow and agent execution |
| Groq | Large Language Model |
| Pydantic | Data validation and structured outputs |
| CSV | Storing customer orders |
| python-dotenv | Managing environment variables |

---

## 📂 Project Structure

```text
greenleaf-nursery/
│
├── app.py
├── graph.py
├── tools.py
├── requirements.txt
├── .env
├── .gitignore
│
├── data/
│   └── orders.csv
│
└── tests/
    └── test.csv
```

### File Description

- **app.py:** Main application that accepts customer input and handles owner approval.
- **graph.py:** Defines the LangGraph workflow and connects different nodes.
- **tools.py:** Contains the plant catalogue, LLM configuration, and order-saving functionality.
- **requirements.txt:** Contains the required Python packages.
- **.env:** Stores the Groq API key.
- **.gitignore:** Prevents sensitive and unnecessary files from being uploaded.
- **data/orders.csv:** Stores approved customer orders.
- **tests/test.csv:** Contains sample test data.

---

## 🌿 Plant Catalogue

The nursery provides the following plants:

| Plant Name | Price (₹) |
|---|---:|
| Snake Plant | 450 |
| Money Plant | 150 |
| Rose Plant | 250 |
| Tulsi Plant | 80 |
| Peace Lily | 350 |
| Areca Palm | 550 |
| Aloe Vera | 120 |
| Cactus | 100 |

---

## ⚙️ Workflow

The application follows a human-in-the-loop order processing workflow.

```text
Customer Input
      |
      v
Sales Agent
      |
      v
Extract Order Details
      |
      v
Validate Order
      |
      v
Owner Approval
      |
      +-------------------+
      |                   |
    Approved           Rejected
      |                   |
      v                   v
Operations Agent      Decline Order
      |
      v
Save Order to CSV
      |
      v
Generate Invoice
      |
      v
Order Confirmation
```

---

## 🤖 AI Agent Responsibilities

### 1. Sales Agent

- Interacts with customers.
- Answers questions about plants.
- Collects customer details.
- Checks plant prices.
- Extracts order information.

### 2. Owner Approval

- Reviews the extracted customer order.
- Requests approval from the owner.
- Allows the owner to approve or reject the order.

### 3. Operations Agent

- Processes approved orders.
- Saves order details into `data/orders.csv`.
- Generates an invoice.
- Sends order confirmation.

### 4. Decline Node

- Handles rejected orders.
- Provides a response explaining that the order could not be confirmed.

---

## 🧠 Key Concepts Learned

### 1. LangGraph

LangGraph is used to create workflows where multiple nodes perform different tasks.

### 2. Structured Output

Pydantic models are used to extract and validate customer order details.

### 3. Human-in-the-Loop

The `interrupt()` function pauses the workflow and waits for the owner's approval.

### 4. State Management

The workflow maintains information such as:

- Customer message
- Order details
- Approval status
- Invoice
- Final reply

### 5. Checkpointing

`InMemorySaver` is used to maintain workflow state while waiting for approval.

### 6. CSV Storage

Approved orders are stored in a CSV file for future reference.

---

## 📦 Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/Yasaswini-tech/24P31A0594_DriveReady_OPC_2026.git
```

### Step 2: Navigate to Day-7

```bash
cd 24P31A0594_DriveReady_OPC_2026/Day-7
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment:

**Windows:**

```bash
.venv\Scripts\activate
```

**Mac/Linux:**

```bash
source .venv/bin/activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Configure Environment Variables

Create a `.env` file and add your Groq API key:

```env
GROQ_API_KEY=your_actual_groq_api_key
```

Never upload your actual API key to GitHub.

### Step 6: Run the Application

```bash
python app.py
```

---

## 💬 Sample Interaction

**Customer:**

```text
Hello, I want to order 2 Snake Plants.
My name is Ravi and I need them on Saturday.
```

**AI System:**

```text
Order Details:
Customer Name: Ravi
Plant: Snake Plant
Quantity: 2
Pickup Date: Saturday
Total Price: ₹900
```

**Owner Approval:**

```text
OWNER, approve?
Ravi · 2 x snake plant · Saturday · Rs 900

yes / no:
```

**If Approved:**

```text
Confirmed, Ravi!

INVOICE · GreenLeaf Plant Nursery
Ravi · 2 x snake plant · pickup Saturday
Total: Rs 900
```

**If Rejected:**

```text
Sorry, we can't confirm this order right now.
The owner will contact you shortly.
```

---

## 📊 Expected Output

- AI-powered customer interaction.
- Automatic order detail extraction.
- Order validation.
- Owner approval before processing.
- Approved orders saved in CSV format.
- Automatic invoice generation.
- Final order confirmation.

---

## 🔐 Important Notes

- Keep your Groq API key private.
- Do not upload the `.env` file to GitHub.
- Only approved orders should be saved.
- The application uses `InMemorySaver`, so checkpoint data is not persistent after the application process ends.
- Use the same thread ID when resuming an interrupted workflow.

---

## 🎓 Learning Outcomes

After completing Day 7, I learned how to:

- Build AI-powered workflows using LangGraph.
- Connect multiple workflow nodes.
- Extract structured information using Pydantic.
- Implement human approval using interrupts.
- Manage state and checkpoints.
- Store customer orders using CSV files.
- Generate automated invoices.
- Build a practical AI-based business application.

---

## 🚀 Conclusion

Day 7 demonstrates how AI agents can automate business operations while keeping humans involved in important decisions.

The **GreenLeaf Plant Nursery AI Order Management System** combines customer interaction, structured order extraction, owner approval, order storage, and invoice generation into one workflow.

This project provides practical experience in building reliable AI-powered business applications using LangChain, LangGraph, and Groq.

---

**Project:** GreenLeaf Plant Nursery  
**Day:** 7  
**Program:** DriveReady OPC 2026
