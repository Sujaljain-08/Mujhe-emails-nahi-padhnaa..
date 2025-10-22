# Email Classification Agent

An intelligent email classification and response system built with LangGraph. This agent automatically classifies incoming emails, determines urgency levels, and routes them to appropriate handlers for automated response generation.

## Features

- **Automatic Email Classification**: Classifies emails into categories (bug reports, payment issues, feature requests, general inquiries, etc.)
- **Urgency Detection**: Determines email urgency (low, medium, high)
- **Smart Routing**: Routes emails to specialized handlers based on classification
- **Automated Response Generation**: Drafts appropriate email responses
- **Bug Tracking Integration**: Creates bug tickets for technical issues
- **Payment Issue Handling**: Prioritizes and handles payment-related concerns

## Project Structure

```
email_classification/
├── agent/
│   ├── __init__.py
│   ├── graph.py          # LangGraph workflow definition
│   ├── model.py          # LLM model configuration
│   ├── nodes.py          # Node implementations
│   └── state.py          # State definition
├── .env                  # Environment variables (API keys)
├── langgraph.json        # LangGraph configuration
├── requirements.txt      # Python dependencies
└── README.md
```

## Prerequisites

- Python 3.10 or higher
- OpenAI API key (or compatible LLM provider)
- LangGraph CLI

## Installation

1. **Clone or download the project**

2. **Create a virtual environment**:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

3. **Install dependencies**:
   ```powershell
   pip install -r requirements.txt
   ```

4. **Set up environment variables**:
   Create a `.env` file in the project root with your API keys:
   ```env
   OPENAI_API_KEY=your_openai_api_key_here
   ```

5. **Install LangGraph CLI** (if not already installed):
   ```powershell
   pip install langgraph-cli
   ```

## Usage

### Running the Development Server

Start the LangGraph development server:

```powershell
langgraph dev
```

The server will start at `http://localhost:8123` (or the port specified in your configuration).

### API Endpoints

Once the server is running, you can interact with the agent via the LangGraph Studio UI or API:

- **LangGraph Studio**: Open your browser to the URL shown in the terminal
- **API**: Send POST requests to `/runs/stream` or `/runs/wait`

### Example Input

```json
{
  "email_content": "I found a bug in the login system. Users can't reset their passwords.",
  "sender_email": "user@example.com",
  "email_id": "email_123"
}
```

## Workflow

1. **Search Documentation**: Retrieves user information and context
2. **Classify Intent**: Analyzes email content to determine classification and urgency
3. **Route to Handler**:
   - **Bug Node**: Creates bug tickets for technical issues
   - **Payment Issue Node**: Handles billing and payment concerns
   - **Draft Email Node**: Generates appropriate responses
4. **End Node**: Finalizes the process and outputs the result

## Node Descriptions

- **`get_user_info`**: Searches documentation and retrieves user context
- **`classification_node`**: Classifies email intent and urgency using LLM
- **`bug`**: Creates bug tracking entries for technical issues
- **`payment_issue_node`**: Handles payment-related concerns
- **`draft_email_node`**: Generates email responses based on classification
- **`end_node`**: Finalizes the workflow

## Configuration

### LangGraph Configuration (`langgraph.json`)

```json
{
  "dependencies": ["requirements.txt"],
  "graphs": {
    "email_agent": "./agent/graph.py:app"
  }
}
```

### Model Configuration

The agent uses OpenAI's GPT models by default. You can modify the model in `agent/model.py`.

## Development

### Adding New Classifications

1. Update the classification logic in `agent/nodes.py` (`classification_node`)
2. Add new node handlers if needed
3. Update the routing logic in `classification_node`
4. Add edges in `agent/graph.py` if necessary

### Modifying the Workflow

Edit `agent/graph.py` to:
- Add new nodes with `workflow.add_node()`
- Connect nodes with `workflow.add_edge()`
- Update conditional routing in node implementations using `Command(goto=...)`

## Troubleshooting

### Common Issues

1. **Import Errors**: Ensure virtual environment is activated and dependencies are installed
2. **API Key Errors**: Check that `.env` file exists and contains valid API keys
3. **Graph Load Errors**: Verify that `langgraph.json` points to the correct graph export (`app`)
4. **Checkpointer Errors**: Don't use custom checkpointers - LangGraph API handles persistence automatically

### Logs

Check the terminal output when running `langgraph dev` for detailed error messages and execution logs.

## Dependencies

Key dependencies include:
- `langgraph` - Workflow orchestration
- `langchain` - LLM integration
- `langchain-openai` - OpenAI integration
- `python-dotenv` - Environment variable management

See `requirements.txt` for the complete list.

