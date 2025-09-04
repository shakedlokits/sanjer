# Development Guide

## Coding Standards
- **Python Style**: Ruff linting and formatting with async/await patterns
- **Type Hints**: TypedDict for data structures, comprehensive type annotations
- **Error Handling**: Exception logging with structured error context
- **Async Patterns**: AsyncApp, async handlers, background worker queues

## Technology Stack
**Package Management**: uv for dependency resolution and virtual environment management
**Web Framework**: FastAPI with async request handling and lifecycle management  
**Slack Integration**: slack-bolt AsyncApp with FastAPI adapter integration
**AI Platform**: LangGraph SDK client with async run management
**Development Tools**: ruff for code quality, uvicorn for local development server

## Code Structure
```
/src/
├── langgraph_slack/          # Main application package
│   ├── server.py            # FastAPI app, Slack handlers, async workers
│   ├── config.py            # Environment configuration management
│   ├── __main__.py          # Application entry point
│   └── __init__.py          # Package initialization
└── graphs/                   # LangGraph agent definitions
    └── agent.py             # React agent with memory tools
```

## Testing
See [TESTING.md](TESTING.md) for testing guidelines and framework setup.

## Building

### Development Environment Setup
```bash
# Install uv package manager
curl -LsSf https://astral.sh/uv/install.sh | sh

# Install dependencies and create virtual environment
uv sync --dev

# Install development dependencies
uv add --dev ruff langgraph-api langgraph-cli
```

### Local Development Server
```bash
# Run with uv
uv run python -m langgraph_slack

# Direct uvicorn execution
uv run uvicorn langgraph_slack.server:APP --host 0.0.0.0 --port 8080

# Development mode with auto-reload
uv run uvicorn langgraph_slack.server:APP --reload
```

### LangGraph Platform Integration
```bash
# Local LangGraph development server
uv run langgraph dev

# Deploy to LangGraph platform with custom routes
uv run langgraph deploy

# Check deployment status
uv run langgraph status
```

### Code Quality
```bash
# Run linting
uv run ruff check

# Auto-fix linting issues  
uv run ruff check --fix

# Format code
uv run ruff format

# Type checking (if configured)
uv run mypy src/
```

## Development Workflow

### Local Development Setup
1. **Environment Configuration**: Copy `.env.example` to `.env` and configure Slack/LangGraph credentials
2. **Slack App Configuration**: Create Slack app with webhook URLs pointing to local development server
3. **Webhook Tunneling**: Use ngrok or similar for exposing local server to Slack webhooks
4. **LangGraph Connection**: Configure LangGraph platform URL and assistant ID

### Feature Development Process
1. **Code Changes**: Modify server.py for endpoint logic, config.py for new environment variables
2. **Local Testing**: Test Slack events with development webhook endpoints
3. **Integration Testing**: Verify LangGraph SDK integration and callback handling  
4. **Code Quality**: Run ruff linting and formatting before commits
5. **Deployment**: Deploy to LangGraph platform with custom routes enabled

### Debugging and Logging
- **Structured Logging**: Uses Python logging with contextual information (channel, thread, user)
- **Event Tracing**: Log entries for Slack event processing and LangGraph interactions
- **Error Handling**: Exception logging with full context for troubleshooting
- **Background Worker**: Separate logging context for async task queue processing

### Configuration Management
- **Environment Variables**: All external API credentials and URLs via environment
- **Default Values**: Sensible defaults for optional configuration parameters
- **Validation**: Configuration validation on application startup
- **Development Overrides**: Special handling for local development and testing