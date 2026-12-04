
# Day 9 - Capstone: Your Nursery Team Meets the Real World

An AI-powered multi-agent nursery assistant integrated with Telegram, Google Sheets and Gmail.

## Overview

Day 9 extends the AI workforce developed in Day 8 by connecting the nursery management system to real-world applications.

Customers can interact with an AI nursery assistant through Telegram to ask about plants, prices, availability, care instructions, and place orders.

The nursery owner can receive order requests and approve or decline them directly from Telegram. Approved orders are stored in Google Sheets, and order invoices or confirmation emails are sent through Gmail.

## Features

- Telegram bot for customer interaction
- Multi-agent AI workforce using LangGraph
- Asynchronous request handling using async and await
- Plant information, pricing, and care assistance
- Plant order collection through Telegram
- Owner approval through Telegram inline buttons
- Google Sheets integration for order storage
- Gmail integration for order confirmation and invoice notifications
- CSV fallback when Google Sheets is unavailable
- Logging and error handling

## Architecture

```text
Customer / Nursery Owner
          |
          v
       Telegram
          |
          v
        bot.py
          |
          v
     Day 8 AI Team
          |
          v
       Operations
        /      \
       v        v
  Google      Gmail
  Sheets     Invoice
       |
       v
   CSV Backup
```

## Technologies Used

- Python
- LangGraph
- LangChain
- Groq LLM
- Telegram Bot API
- Google Sheets API
- Gmail SMTP
- gspread
- python-telegram-bot
- python-dotenv
- ChromaDB

## Project Structure

```text
Day-9-Capstone-Nursery/
│
├── README.md
├── requirements.txt
├── .gitignore
├── .env.example
│
├── bot.py
├── tools.py
├── agents.py
├── team.py
│
├── data/
│   ├── orders.csv
│   └── .gitkeep
│
└── logs/
    └── .gitkeep
```

## How It Works

1. A customer sends a message to the nursery Telegram bot.
2. The AI assistant understands the customer's request.
3. The multi-agent team handles plant enquiries, care questions, and order details.
4. The sales agent collects the customer's name, selected plant, quantity, and preferred date.
5. The owner receives an order approval request through Telegram.
6. The owner approves or declines the order using inline buttons.
7. Approved orders are stored in Google Sheets.
8. Gmail sends the order confirmation or invoice notification.
9. If Google Sheets is unavailable, the system stores the order in a local CSV file.

## Environment Variables

Create a `.env` file using `.env.example` as a template.

```env
GROQ_API_KEY=your_groq_api_key
TELEGRAM_BOT_TOKEN=your_telegram_bot_token
OWNER_TELEGRAM_ID=your_telegram_user_id

GOOGLE_SHEET_ID=your_google_sheet_id
GOOGLE_SERVICE_ACCOUNT_FILE=credentials.json

GMAIL_ADDRESS=your_gmail_address
GMAIL_APP_PASSWORD=your_gmail_app_password
```

Never upload your `.env` file or Google service account credentials to GitHub.

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Day-9-Capstone-Nursery
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure your `.env` file and required Telegram, Google Sheets, and Gmail credentials.

Run the Telegram bot:

```bash
python bot.py
```

## Expected Outcome

The completed project provides a real-world AI-powered nursery assistant that can:

- Answer customer questions about plants.
- Provide plant prices and care information.
- Collect nursery orders through Telegram.
- Request owner approval before processing orders.
- Store approved orders in Google Sheets.
- Send order notifications through Gmail.
- Maintain a CSV backup for order records.

## Future Improvements

- Live plant stock tracking
- Online payment integration
- Plant image recognition
- Delivery tracking
- Customer order history
- Automated plant care reminders

## Author

Developed as part of the AI Agents learning journey - Day 9 Capstone.
