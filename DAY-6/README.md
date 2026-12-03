
# 🔄 DAY 6 – Workflows, Planning and LangGraph

## 👩‍🎓 Student Details

- **Name:** Janapa Yasaswini
- **Roll Number:** 24P31A0594
- **Department:** Computer Science and Engineering
- **University:** Aditya University
- **Program:** Drive Ready – AI Agents
- **Initiative:** One Person Company (OPC) 2026

---

## 📌 Project Overview

Day-6 focuses on understanding AI workflows, planning techniques, and building applications using LangGraph.

The main objective is to create structured AI workflows where different nodes perform specific tasks and conditional edges determine the execution path.

This work includes two practical implementations:

1. **LangGraph Chatbot with Tools:** Builds a chatbot that interacts with external tools such as Wikipedia and retrieves information using LangGraph.
2. **Workflow-Based Bakery Assistant:** Implements a customer-support workflow that classifies user intent and routes requests to different agents for order processing, FAQ handling, or general responses.

The project demonstrates how LangGraph can be used to build structured, modular, and tool-enabled AI applications.

---

## 🎯 Objectives

- Understand workflows and AI agents.
- Learn planning techniques for AI applications.
- Understand LangGraph architecture.
- Learn about StateGraph.
- Implement state management using TypedDict.
- Understand nodes and edges.
- Implement conditional routing.
- Integrate LLMs with external tools.
- Use ToolNode and tools_condition.
- Visualize workflow execution.
- Understand how multiple agents can work within a single workflow.

---

## 📝 Tasks Completed

### Task 1: Working with External Tools

- Installed LangChain and LangGraph libraries.
- Integrated Wikipedia and Arxiv utilities.
- Created Wikipedia search tools.
- Explored tool-based information retrieval.
- Tested the Wikipedia tool with example queries.

### Task 2: LangGraph Application

- Created a State class using TypedDict.
- Used `Annotated` and `add_messages` to manage conversation messages.
- Initialized a StateGraph.
- Integrated ChatGroq as the language model.
- Connected the LLM with external tools using `bind_tools()`.

### Task 3: Tool Execution

- Created a ToolNode.
- Integrated `tools_condition` for conditional execution.
- Connected the chatbot node with the tools node.
- Implemented a loop between the chatbot and tools.
- Compiled the graph for execution.

### Task 4: Workflow-Based Routing

- Created a BakeryState using TypedDict.
- Implemented an Intent classification model using Pydantic.
- Defined three possible intents:
  - order
  - faq
  - other
- Created separate agents for FAQ handling and order processing.
- Implemented workflow nodes.
- Added conditional edges to route customer messages.
- Compiled the workflow using LangGraph.

### Task 5: Workflow Visualization and Testing

- Visualized the graph using Mermaid.
- Used graph streaming to observe execution.
- Tested different customer queries.
- Verified the routing of customer messages to the appropriate workflow branches.

---

## 🛠️ Tools and Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| LangChain | LLM and tool integration |
| LangGraph | Workflow orchestration |
| LangChain Groq | Groq LLM integration |
| Groq API | Language model access |
| GPT-OSS-120B | Language model |
| Pydantic | Structured intent classification |
| TypedDict | Workflow state definition |
| Wikipedia API | External information retrieval |
| Arxiv | Research paper search integration |
| ToolNode | Tool execution in LangGraph |
| tools_condition | Conditional tool routing |
| StateGraph | Workflow construction |
| Mermaid | Workflow visualization |

---

## 💻 Implementation Details

### 1. Working with External Tools

Integrated Wikipedia and Arxiv utilities using LangChain Community.

Created tools using:

```python
from langchain_community.tools import (
    ArxivQueryRun,
    WikipediaQueryRun
)
```

The notebook initializes both tools, while the chatbot workflow uses the Wikipedia tool.

### 2. State Management

Created a state structure using TypedDict.

```python
from typing import Annotated
from typing_extensions import TypedDict
from langgraph.graph.message import add_messages

class State(TypedDict):
    messages: Annotated[list, add_messages]
```

The state maintains the messages exchanged between the user and the chatbot.

### 3. LLM Integration

Integrated Groq LLM using ChatGroq.

```python
llm = ChatGroq(
    groq_api_key=groq_api_key,
    model_name="openai/gpt-oss-120b"
)
```

Connected the LLM with external tools using:

```python
llm_with_tools = llm.bind_tools(tools=tools)
```

### 4. Tool Execution

Implemented the chatbot node:

```python
def chatbot(state: State):
    return {
        "messages": [
            llm_with_tools.invoke(state["messages"])
        ]
    }
```

Used ToolNode and tools_condition to determine when a tool needs to be executed.

### 5. LangGraph Workflow Construction

Created a StateGraph and added chatbot and tools nodes.

Connected them using conditional edges.

```python
graph_builder.add_conditional_edges(
    "chatbot",
    tools_condition
)

graph_builder.add_edge("tools", "chatbot")
graph_builder.add_edge(START, "chatbot")
```

Compiled the graph using:

```python
graph = graph_builder.compile()
```

### 6. Workflow-Based Intent Routing

In the additional bakery workflow implementation, Pydantic is used to classify customer messages into three categories.

| Intent | Description |
|---|---|
| order | Customer wants to place an order |
| faq | Customer asks about prices, timings, or policies |
| other | Greetings or unrelated messages |

Separate agents are created for FAQ and order handling.

The workflow uses:

- `classify` – Identifies the customer's intent.
- `answer_faq` – Handles FAQ-related queries.
- `take_order` – Processes order-related queries.
- `other` – Handles greetings and unrelated queries.

Conditional edges route each message to the appropriate node.

---

## 📤 Output / Results

### Task 1: Wikipedia Tool Integration

**Input:**

```text
who is virat kohli
```

**Expected Result:**

The Wikipedia tool retrieves relevant information about Virat Kohli.

### Task 2: LangGraph Chatbot

**Input:**

```text
Hi there! My name is Rajesh
```

The chatbot processes the message through the LangGraph workflow.

Another test query:

```text
What is RLHF?
```

The chatbot uses the connected language model and available tool integration to respond.

### Task 3: Workflow-Based Routing

**Test Case 1: FAQ**

```text
Customer: Do you deliver to my area?
```

Expected route:

```text
START → classify → faq → END
```

**Test Case 2: Order**

```text
Customer: I'm Ravi, book 2 eggless plum cakes for 24 Dec.
```

Expected route:

```text
START → classify → order → END
```

**Test Case 3: General Query**

```text
Customer: Good morning!
```

Expected route:

```text
START → classify → other → END
```

The workflow streams execution updates so that individual node outputs can be observed.

---

## 📚 Key Learnings

- Understood the difference between workflows and autonomous agents.
- Learned how to construct LangGraph applications.
- Practiced state management using TypedDict.
- Understood StateGraph architecture.
- Learned how nodes and edges connect workflow steps.
- Implemented conditional routing.
- Integrated Groq LLM with LangGraph.
- Connected external tools with an LLM.
- Understood ToolNode and tools_condition.
- Explored Wikipedia and Arxiv integrations.
- Learned how to classify user intent using structured output.
- Practiced creating separate agents for different tasks.
- Learned workflow visualization and execution streaming.

---

## 🚀 Conclusion

Through Day-6, I gained practical experience in building structured AI workflows using LangGraph.

I learned how to manage workflow state, create nodes and edges, implement conditional routing, and integrate external tools with Large Language Models.

The implementations demonstrate how LangGraph can organize complex AI applications into smaller, manageable steps and route user requests to appropriate processing components.

---

## 👩‍💻 Submitted By

**Janapa Yasaswini**

**Roll Number:** 24P31A0594

**Department:** Computer Science and Engineering

**University:** Aditya University

**Program:** Drive Ready – AI Agents

**Initiative:** One Person Company (OPC) 2026

---

## 📄 License

This project is intended for educational and learning purposes.
