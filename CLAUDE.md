# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Architecture Overview

This is a **LangGraph Slack Integration** platform that connects any LangGraph-powered AI application to Slack, allowing teams to interact with their AI assistants directly in their everyday communication channels.

### Technology Stack
- **Python (3.11+)**: Core platform with FastAPI web server
- **LangGraph SDK**: Client library for connecting to LangGraph platform deployments
- **Slack Bolt**: Framework for building Slack apps with event handling
- **FastAPI**: Async web framework for webhook endpoints and custom routes

### Core Components
- **Slack Integration**: Event handling, message routing, bot responses
- **LangGraph Client**: SDK integration for AI assistant communication
- **Webhook Server**: FastAPI endpoints for Slack events and LangGraph callbacks

## Build & Test Commands

### Python Environment (Primary)
```bash
uv sync --dev              # Install dependencies (preferred)
uv run python -m langgraph_slack  # Run the application
uv run ruff check          # Lint code
uv run ruff format         # Format code
```

### Alternative with pip
```bash
pip install -e .           # Install in development mode
python -m langgraph_slack  # Run the application
```

### LangGraph CLI
```bash
langgraph dev              # Run in development mode
langgraph deploy           # Deploy to LangGraph platform
```

## Development Patterns

### Project Structure
- `/src/langgraph_slack/` - Main application code
  - `server.py` - FastAPI server with Slack endpoints
  - `config.py` - Environment configuration
  - `__main__.py` - Application entry point
- `/src/graphs/` - LangGraph agent definitions
  - `agent.py` - Sample agent implementation

### Configuration
- **Environment Variables**: Slack credentials and LangGraph platform settings
- **Slack App Manifest**: OAuth scopes, event subscriptions, bot permissions
- **LangGraph Integration**: Assistant ID, deployment URL, webhook configuration

### Message Flow
1. Slack sends events to `/events/slack` webhook
2. Server processes Slack events and extracts messages
3. Messages sent to LangGraph deployment via SDK
4. LangGraph responses routed back to Slack channels

## Infrastructure & Deployment

### LangGraph Platform Integration
- **Custom Routes**: Slack endpoints added to LangGraph platform deployment
- **SDK Client**: Connects to platform via langgraph_sdk
- **Webhook Callbacks**: LangGraph platform calls back on completion

### Slack App Configuration
- **Bot Scopes**: Message reading/writing, channel access, mentions
- **Event Subscriptions**: Channel messages, DMs, app mentions, assistant threads
- **Authentication**: Bot token and signing secret for security

### Local Development
- Use `.env` file for credentials and configuration
- ngrok or similar for local webhook testing
- LangGraph platform URL for SDK connections

## Key Configuration Files

### Environment Configuration
- `.env` - Slack credentials, LangGraph platform settings
- `.env.example` - Template for required environment variables

### Package Management
- `pyproject.toml` - Python dependencies and build configuration
- `uv.lock` - Dependency lock file for reproducible builds

### LangGraph Configuration
- `langgraph.json` - LangGraph platform deployment configuration

## Development Workflow

1. **Setup**: Configure Slack app and LangGraph platform deployment
2. **Local Development**: Use uv for dependency management and testing
3. **Integration Testing**: Test Slack events with webhook endpoints
4. **Deployment**: Deploy to LangGraph platform with custom routes
5. **Monitoring**: Check Slack app logs and LangGraph platform metrics

## Working with Integrations

### Slack Event Handling
- Events processed in `server.py:handle_slack_events`
- Message parsing and mention handling
- Thread management for conversations

### LangGraph Communication
- SDK client configuration in `config.py`
- Message format conversion between Slack and LangGraph
- Async handling of LangGraph responses

### Customization Points
- Input/output message formatting
- Event filtering and routing
- Custom LangGraph assistant configurations
- Slack response formatting and threading