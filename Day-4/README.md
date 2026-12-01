# Day 04 - Tools, Structured Output and Google Sheets

## Drive Ready - AI Agents | OPC Initiative 2026

![Python](https://img.shields.io/badge/Python-3776AB)
![LangChain](https://img.shields.io/badge/LangChain-1C3C3C)
![Pydantic](https://img.shields.io/badge/Pydantic-E92063)
![Google Sheets](https://img.shields.io/badge/Google_Sheets-34A853)

## Student Details

| Field | Details |
|-------|---------|
| Name | Janapa Yasaswini |
| Roll Number | 24P31A0594 |
| Institution | Aditya University |
| Program | Drive Ready OPC 2026 |

## Objective

To transform a conversational AI assistant into
a tool-enabled agent that performs calculations,
validates structured records and stores customer
requests in Google Sheets.

## Concepts Covered

- AI Agent Tools
- Function Calling
- LangChain @tool Decorator
- Agent Execution
- Agent Trace
- Rate Limits and Error Handling
- Pydantic Validation
- Structured Output
- Google Sheets Integration
- Conversation Memory

## Technology Stack

- Python
- LangChain
- Groq API
- GPT-OSS-20B
- Pydantic
- Gspread
- Google Sheets API
- VS Code

## Case Study 1 - Sweet Crumbs Home Bakery

| Product | Price |
|---------|-------|
| Vanilla Cake | Rs 500 |
| Chocolate Cake | Rs 650 |
| Cupcake | Rs 80 |

### Business Rules

- Orders require 24 hours notice.
- Eggless options are available.
- Monday to Saturday: 9 AM to 8 PM.
- Sunday: 10 AM to 6 PM.
- Unknown information is referred to the owner.
- No false delivery promises.
- Orders require validation and approval.

Vanilla cake replaces plum cake for consistency
with previous workshop implementations.

## Case Study 2 - Pixel Studio

Pixel Studio is a demonstration digital design
business offering affordable creative services.

| Service | Price |
|---------|-------|
| Logo Design | Rs 500 |
| Poster Design | Rs 300 |
| Social Media Banner | Rs 400 |

### Business Rules

- Requests require 48 hours notice.
- Quantity must be a positive integer.
- Customer details are required.
- Catalogue membership does not guarantee capacity.
- Bookings require validation and approval.
- Unknown policies are referred to the owner.

## Architecture

```mermaid
flowchart TD
    A[Customer Request] --> B[LangChain Agent]
    B --> C{Tool Required?}
    C -->|Yes| D[Execute Python Tool]
    C -->|No| E[Final Response]
    D --> F[Tool Result]
    F --> B
    D --> G[Order or Booking Validation]
    G --> H{Human Approval}
    H -->|Yes| I[Google Sheets]
    H -->|No| J[Request Not Saved]
    I --> F
    J --> F
```

## Implemented Tools

| Tool | Function |
|------|----------|
| get_price | Calculate bakery prices |
| is_open | Check bakery timings |
| log_order | Validate and save orders |
| get_service_price | Calculate design prices |
| is_available | Check catalogue membership |
| log_booking | Validate and save bookings |
| tool1 | Tool description experiment |

## Pydantic Structured Output

Two structured models are implemented:

### Order

- Customer Name
- Item
- Quantity
- Pickup Date
- Eggless Preference

### Booking

- Customer Name
- Service
- Quantity
- Deadline

Pydantic validates permitted items, positive
quantities and non-empty required fields.

Notice-period checks are instructed through
the system prompt. Independent date parsing
and deadline validation are future improvements.

## Features

- Real AI tool calling
- Automatic price calculation
- Business opening hours lookup
- Conversation memory
- Memory reset
- Structured booking extraction
- Google Sheets integration
- Human approval before saving
- Agent execution traces
- Tool and model call counting
- Error handling
- Local validation tests

## Student Contribution - 30%

| Task | Implementation |
|------|----------------|
| Create two business tools | Pricing and availability |
| Define structured records | Booking Pydantic model |
| Extract five messy messages | Structured extraction |
| Save bookings to spreadsheet | log_booking |
| Break a tool description | tool1 experiment |
| Analyze agent trace | Model and tool call counts |
| Prepare for Day 5 | 18 business facts |

## File Structure

```text
Day-4/
    task.py
    README.md
    tests.csv
    business_facts.txt
    .gitignore
```

## Installation

```powershell
python -m pip install -U langchain langchain-groq pydantic gspread google-auth
```

## API Configuration

```powershell
$env:GROQ_API_KEY="YOUR_API_KEY"
```

Never expose API keys in a public repository.

## Google Sheets Configuration

1. Open Google Cloud Console.
2. Create or select a project.
3. Enable Google Sheets API.
4. Create a service account.
5. Download its JSON credentials if permitted.
6. Store credentials outside the repository.
7. Create Sweet Crumbs Orders spreadsheet.
8. Create Pixel Studio Bookings spreadsheet.
9. Share both spreadsheets with the service
   account email as Editor.
10. Copy the spreadsheet IDs.

Configure the following environment variables:

```powershell
$env:GOOGLE_APPLICATION_CREDENTIALS="C:\secure\service-account.json"
$env:BAKERY_SHEET_ID="YOUR_BAKERY_SHEET_ID"
$env:PIXEL_SHEET_ID="YOUR_PIXEL_SHEET_ID"
```

### Bakery Sheet Columns

name, item, qty, date, eggless, total

### Pixel Studio Sheet Columns

name, item, qty, date, total

The program creates headers on empty sheets.
Human approval is required before saving.

Without Google Sheets credentials, non-write
features still work, but saving is disabled.

## Execution

```powershell
python task.py
```

## Application Menu

1. Bakery Agent
2. Pixel Studio Agent
3. Five Structured Extraction Tests
4. Tool Description Experiment
5. Local Validation Tests
6. Exit

## Test Cases

| Input | Expected Result |
|-------|-----------------|
| Price of 2 vanilla cakes | Rs 1000 |
| Price of 2 chocolate cakes | Rs 1300 |
| Open on Sunday? | 10 AM to 6 PM |
| Do you sell donuts? | Not on menu |
| Order 0 cupcakes | Invalid quantity |
| Price of 2 posters | Rs 600 |
| Book without customer name | Request missing details |

The tests.csv file contains additional manual
regression questions.

## Tool Description Experiment

Two tools are compared:

### Poor Tool Description

tool1: Does stuff.

### Improved Tool Description

get_service_price: Calculates the total price
of a design service.

The experiment observes whether clear names
and descriptions improve tool selection.

## Test Results

| Test | Status |
|------|--------|
| Local Validation - 8 Checks | Pending execution |
| Structured Extraction - 5 Messages | Pending |
| Tool Selection Experiment | Pending |
| Live Agent Testing | Pending |
| Google Sheets Integration | Pending |

Actual results will be recorded after execution.

## Learning Outcomes

- Understood how AI agents select tools.
- Implemented real Python function calling.
- Learned Pydantic data validation.
- Implemented structured information extraction.
- Explored spreadsheet-based persistent storage.
- Understood the importance of human approval.
- Analyzed agent execution traces.
- Prepared business documents for RAG.

## Day 5 Preparation

The business_facts.txt file contains 18 facts
about Pixel Studio.

These facts will be used for embeddings,
vector databases and Retrieval-Augmented
Generation in Day 5.

## Learning Progression

Day 1: LLM and API Calls

Day 2: Prompts and Conversation Memory

Day 3: LangChain and Automated Testing

Day 4: Tools and Business Automation

Day 5: Memory and RAG

## Future Improvements

- Persistent conversation memory
- Semantic knowledge retrieval
- Independent deadline validation
- Duplicate order prevention
- Multi-agent workflows

## Conclusion

Day 4 transforms a basic conversational
assistant into an action-oriented AI agent
using tools, structured data validation
and Google Sheets integration.

---

Consistency | Practical Implementation |
Documentation | Learning Progress
