# Sanjer - LangGraph Slack Integration

## Overview
A production-ready platform that connects any LangGraph-powered AI application to Slack, enabling teams to interact with their AI assistants directly in their everyday communication channels using FastAPI and async processing.

## Key Features - IMPLEMENTED
- **Slack Event Processing**: Handles app mentions, direct messages, and channel messages via webhook
- **LangGraph SDK Integration**: Connects to LangGraph platform deployments with configurable assistants
- **Async Message Queue**: Background worker processes Slack events and LangGraph callbacks
- **Thread Context Management**: Maintains conversation context with thread history and user name resolution
- **Webhook Callbacks**: LangGraph platform integration with custom route callbacks
- **Markdown Conversion**: Formats LangGraph responses for optimal Slack display

## Key Features - CURRENT IMPLEMENTATION STATUS
- ✅ FastAPI server with Slack Bolt integration
- ✅ LangGraph SDK client with async runs
- ✅ Background task queue for event processing  
- ✅ Thread-based conversation management
- ✅ User mention and DM handling
- ✅ Custom route integration with LangGraph platform

## Quick Start
```bash
# Install dependencies
uv sync --dev

# Configure environment variables (.env file)
SLACK_BOT_TOKEN=xoxb-your-token
SLACK_SIGNING_SECRET=your-signing-secret
LANGGRAPH_ASSISTANT_ID=chat
DEPLOYMENT_URL=https://your-langgraph-url

# Run the application
uv run python -m langgraph_slack
```

## Technology Stack - CURRENT
**Core Framework**: Python 3.11+, FastAPI 0.115.6+, uvicorn 0.34.0+
**AI Integration**: LangGraph SDK 0.1.48+, langchain 0.3.20+, langchain-openai 0.3.7+
**Slack Integration**: slack-bolt 1.22.0+ with AsyncApp and AsyncSlackRequestHandler
**Memory Management**: langmem 0.0.15+ with memory tools
**Agent Framework**: langgraph-prebuilt 0.1.2+ with create_react_agent
**Development Tools**: uv package manager, ruff 0.8.4+ for linting

## Architecture
See [ARCHITECTURE.md](ARCHITECTURE.md) for detailed system design showing FastAPI server, async worker queues, Slack integration, and LangGraph platform connectivity.

## API
See [API.md](API.md) for Slack webhook endpoints and LangGraph platform integration patterns.

## Development
See [DEVELOPMENT.md](DEVELOPMENT.md) for Python development practices, uv workflow, and Slack app configuration.