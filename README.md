# SQL Conversation Agent

A Python-based AI agent that converts natural language queries into SQL and executes them against a SQLite database using OpenAI's GPT-4o-mini model.

## Features

- **Natural Language to SQL**: Translates English questions into valid SQL queries.
- **Database Interaction**: Executes queries safely against a local SQLite database.
- **Conversational Interface**: Simple command-line interface for interaction.
- **Validation**: Automatically validates and corrects SQL syntax errors.

## Prerequisites

- Python 3.8+
- OpenAI API Key

## Installation

1.  **Clone the repository:**

    ```bash
    git clone <repository_url>
    cd SQLConversationSDK
    ```

2.  **Create a virtual environment (optional but recommended):**

    ```bash
    python -m venv .venv
    source .venv/bin/activate  # On Windows: .venv\Scripts\activate
    ```

3.  **Install dependencies:**

    ```bash
    pip install -r requirements.txt
    ```

4.  **Configure environment variables:**

    Create a `.env` file in the root directory and add your OpenAI API key:

    ```env
    OPENAI_API_KEY=your_api_key_here
    ```

## Usage

1.  **Initialize the database:**
    
    Populate the `sales.db` with sample data (if not already present):

    ```bash
    python app/database/setup_db.py
    ```

2.  **Run the agent:**

    Start the interactive CLI:

    ```bash
    python app/main.py
    ```

3.  **Example Interaction:**

    ```text
    📊 SQL Agent Ready (type exit)

    Ask: Show me total sales by region
    AI: The total sales by region are: North: $4500, South: $3200, East: $2100.
    ```

## Project Structure

```
SQLConversationSDK/
├── app/
│   ├── agents/         # AI Agent logic
│   ├── database/       # Database setup and SQLite file
│   ├── prompts/        # System prompts for the LLM
│   ├── tools/          # SQL execution tools
│   ├── config.py       # Configuration settings
│   └── main.py         # Application entry point
├── tests/              # Test suite
├── .env                # Environment variables (not committed)
├── requirements.txt    # Python dependencies
└── README.md           # Project documentation
```

## Testing

Run the test suite using `pytest`:

```bash
pytest tests/
```
