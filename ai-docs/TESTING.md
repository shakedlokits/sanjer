# Testing

## Test Strategy
Currently no automated test suite is implemented. Testing is primarily done through integration testing with live Slack workspaces and LangGraph platform deployments.

## Running Tests
```bash
# No automated tests currently implemented
# Future test commands would be:
# uv run pytest                    # Run all tests
# uv run pytest tests/unit/        # Run unit tests  
# uv run pytest tests/integration/ # Run integration tests
```

## Test Coverage
No test coverage currently implemented. Recommended coverage areas:
- Slack event processing logic
- LangGraph SDK integration
- Message formatting and thread context
- Async task queue processing
- Webhook callback handling

## Writing Tests
Guidelines for future test implementation:

### Unit Testing Recommendations
- **Slack Event Processing**: Mock Slack events and test message parsing logic
- **Message Formatting**: Test markdown cleaning and contextual message building
- **Configuration**: Test environment variable validation and defaults
- **Thread Management**: Test thread ID generation and context building

### Integration Testing Recommendations  
- **Slack Integration**: Test webhook endpoints with actual Slack event payloads
- **LangGraph Platform**: Test SDK integration with mock or test deployments
- **End-to-End**: Test complete message flow from Slack to LangGraph and back
- **Error Scenarios**: Test error handling for API failures and malformed data

### Testing Framework Setup
When implementing tests, recommended setup:
```bash
# Add testing dependencies
uv add --dev pytest pytest-asyncio httpx

# Test directory structure
tests/
├── unit/
│   ├── test_server.py          # Server logic tests
│   ├── test_config.py          # Configuration tests
│   └── test_message_processing.py  # Message handling tests
├── integration/
│   ├── test_slack_integration.py   # Slack API tests
│   └── test_langgraph_integration.py  # LangGraph SDK tests
└── fixtures/
    ├── slack_events.json       # Sample Slack event payloads
    └── langgraph_responses.json # Sample LangGraph responses
```

## Test Data
For future testing implementation:

### Slack Event Fixtures
- Sample message events (channel, DM, thread replies)
- App mention events with various mention patterns
- Bot message events for filtering logic
- Error scenarios (malformed events, missing fields)

### LangGraph Response Fixtures
- Successful run completion responses
- Error responses and timeout scenarios  
- Various message content formats (text, structured)
- Metadata preservation across callbacks

### Mock Configuration
- Test environment variables for different deployment scenarios
- Mock LangGraph platform URLs and assistant IDs
- Test Slack workspace and channel configurations

## Current Testing Approach
Manual testing workflow:
1. **Local Development**: Test with ngrok webhook forwarding to local server
2. **Slack Events**: Trigger various event types (mentions, DMs, threads) manually
3. **LangGraph Integration**: Verify assistant responses and callback processing
4. **Error Scenarios**: Test with invalid tokens, network failures, malformed data
5. **Performance**: Monitor async queue processing and response times