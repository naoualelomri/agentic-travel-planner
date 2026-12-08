# 🌍 Agentic AI Travel Planner

An intelligent travel planning assistant built with **LangChain, Model Context Protocol (MCP), Ollama, and Streamlit**.

The application demonstrates how an autonomous AI agent can discover, select, and invoke external tools to generate personalized travel plans from natural language requests.

## Features

- Autonomous tool selection and execution
- Five independent MCP tool servers
- Travel budget estimation
- Destination and activity recommendations
- Weather-aware activity planning
- Currency conversion and arithmetic calculations
- Interactive Streamlit interface
- Tool call visualization with arguments and results
- Critic Agent for travel plan evaluation
- Local LLM inference using Ollama

## Architecture

```mermaid
flowchart TD
    U[User] --> UI[Streamlit GUI]
    UI --> A[LangChain Coordinator Agent]
    A <--> L[Ollama - Qwen 3.5]
    A <--> M[MultiServerMCPClient]
    M <--> B[Budget MCP Server]
    M <--> D[Destination MCP Server]
    M <--> W[Weather MCP Server]
    M <--> C[Currency MCP Server]
    M <--> K[Calculator MCP Server]
    A --> R[Travel Plan]
    R --> CR[Critic Agent]
    CR --> UI
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| LangChain | Agent orchestration |
| MCP | Standardized external tool integration |
| Ollama | Local LLM inference |
| Qwen 3.5:2B | Language model and tool selection |
| Streamlit | Interactive web interface |
| FastMCP | MCP server implementation |

## MCP Tools

| Tool | Port | Responsibility |
|---|---:|---|
| Budget Calculator | 3333 | Estimate travel costs |
| Destination Search | 3334 | Recommend tourist activities |
| Weather Tool | 3335 | Provide simulated weather conditions |
| Currency Converter | 3336 | Convert travel costs |
| Calculator | 3337 | Perform arithmetic operations |

## Getting Started

### Prerequisites

- Python 3.10+
- Ollama
- Git

### Installation

Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install the dependencies:

```bash
python -m pip install -r requirements.txt
```

Download the language model:

```bash
ollama pull qwen3.5:2b
```

### Start the MCP Servers

Run each command in a separate terminal:

```bash
python budget_mcp_server.py
python destination_mcp_server.py
python weather_mcp_server.py
python currency_mcp_server.py
python calculator_mcp_server.py
```

### Run the Application

```bash
python -m streamlit run app.py
```

Open http://localhost:8501 in your browser.

## Example Request

> Plan a 5-day trip to Paris with activities adapted to the weather. Convert the budget to MAD and divide it between 3 people using the calculator.

The coordinator agent selects the relevant tools, combines their outputs, and generates a travel plan. The Critic Agent evaluates the generated plan against the user requirements and tool results.

## Key Concepts

- Agentic AI
- Model Context Protocol
- Dynamic Tool Discovery
- Autonomous Tool Calling
- Sequential Tool Execution
- Multi-Agent Architecture
- Asynchronous Programming
- Separation of Concerns

## Current Limitations

- Travel information and exchange rates use simulated data.
- Weather information is not date-specific.
- The budget calculator uses a simplified fixed daily cost.
- Critic Agent evaluations are LLM-based and may contain errors.
- Automatic budget-constrained re-planning is not implemented.

## Future Improvements

- Real-time external API integration
- Automatic itinerary re-planning
- Conversation memory
- Docker-based deployment
- Planner–Executor–Critic architecture
## Application Screenshots

### User Interface
![Interface](screenshots/interface.png)

### Agent Tool Calls
![Tool Calls](screenshots/tool-calls.png)

### Generated Travel Plan
![Travel Plan](screenshots/travel-plan.png)


## Academic Context

This project was developed as part of an Agentic AI laboratory focused on building autonomous AI assistants using LangChain and external tools through MCP.