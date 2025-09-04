# External Integrations

## Overview
Sanjer integrates with Slack's Event API and LangGraph platform to enable seamless AI assistant interactions within Slack workspaces.

## Active Integrations - CURRENTLY WORKING

### Slack Platform Integration
**Purpose**: Receives real-time events from Slack workspaces and posts AI responses
**Authentication**: OAuth bot token and webhook signing secret verification
**Implementation**: slack-bolt AsyncApp with FastAPI adapter (`server.py:159-184`)

#### Slack Event API
- **Events Subscribed**: `message.channels`, `message.im`, `message.mpim`, `app_mention`, `assistant_thread_started`
- **Webhook URL**: `{DEPLOYMENT_URL}/events/slack`
- **Event Processing**: Async task queue with background worker
- **Status**: ✅ Working - Handles all configured event types

#### Slack Web API  
- **Scopes Required**: `app_mentions:read`, `channels:history`, `channels:read`, `chat:write`, `chat:write.public`, `im:history`, `im:write`, `users:read`
- **APIs Used**: `chat_postMessage`, `users_info`, `conversations_replies`, `auth_test`
- **Features**: Thread-aware messaging, user name resolution, conversation history
- **Status**: ✅ Working - Full bidirectional communication

### LangGraph Platform Integration
**Purpose**: Connects to deployed LangGraph AI assistants for processing user messages
**Authentication**: Platform URL and assistant ID configuration
**Implementation**: langgraph-sdk client with async run management (`server.py:18-109`)

#### LangGraph SDK Client
- **Connection**: Configurable platform URL (defaults to loopback for deployed instances)
- **Run Strategy**: `multitask_strategy="interrupt"` with `if_not_exists="create"`
- **Callback Webhook**: Dynamic webhook URLs for run completion notifications
- **Status**: ✅ Working - Async run creation and callback processing

#### Assistant Configuration
- **Assistant ID**: Configurable via `LANGGRAPH_ASSISTANT_ID` environment variable
- **Default Graph**: "chat" assistant using ReAct agent with memory tools
- **Configuration**: JSON configuration passed to runs via `CONFIG` environment variable
- **Status**: ✅ Working - Uses prebuilt ReAct agent with langmem memory tools

## Integration Data Flow

### Slack → LangGraph Flow
1. **Event Reception**: Slack POSTs events to `/events/slack` webhook endpoint
2. **Event Validation**: Slack signing secret verification and event type filtering
3. **Message Processing**: Extract message content, resolve user names, build thread context
4. **Queue Processing**: Background worker processes events asynchronously
5. **LangGraph Invocation**: SDK creates run with formatted message and metadata
6. **Callback Registration**: LangGraph platform configured to call back on completion

### LangGraph → Slack Flow  
1. **Completion Callback**: LangGraph platform POSTs to `/callbacks/{thread_id}`
2. **Response Extraction**: Extract latest message from LangGraph state values
3. **Content Formatting**: Convert markdown to Slack-compatible formatting
4. **Slack Delivery**: Post formatted response to original Slack thread
5. **Error Handling**: Log failures and maintain conversation continuity

## Configuration Requirements

### Slack App Configuration
```json
{
  "scopes": {
    "bot": [
      "app_mentions:read", "channels:history", "channels:read", 
      "chat:write", "chat:write.public", "im:history", 
      "im:write", "users:read"
    ]
  },
  "event_subscriptions": {
    "request_url": "{DEPLOYMENT_URL}/events/slack",
    "bot_events": [
      "app_mention", "message.channels", "message.im", 
      "message.mpim", "assistant_thread_started"
    ]
  }
}
```

### Environment Configuration
```bash
# Slack Integration
SLACK_BOT_TOKEN=xoxb-{workspace-specific-bot-token}
SLACK_SIGNING_SECRET={app-signing-secret}
SLACK_BOT_USER_ID={bot-user-id}  # Optional, auto-detected

# LangGraph Integration
LANGGRAPH_URL={platform-url}     # Optional, defaults to loopback
LANGGRAPH_ASSISTANT_ID=chat      # Assistant/graph identifier  
CONFIG={"key": "value"}          # Optional JSON configuration
DEPLOYMENT_URL={public-url}      # Required for webhook callbacks
```

## Integration Monitoring

### Slack Integration Health
- **Event Processing**: Monitor async task queue length and processing times
- **API Rate Limits**: Track Slack Web API call rates and response times
- **Webhook Verification**: Ensure consistent signing secret validation
- **User Resolution**: Monitor user name cache hit rates and API calls

### LangGraph Integration Health  
- **Run Creation**: Track successful run creation rates and failures
- **Callback Processing**: Monitor webhook callback response times
- **Assistant Performance**: Track run completion times and error rates
- **Configuration Validation**: Ensure proper assistant ID and config formatting

## Planned Integrations - NOT YET IMPLEMENTED

### Extended Slack Features
- **Interactive Components**: Buttons, modals, and shortcuts for enhanced UX
- **Slack App Home**: Configuration interface for workspace admins
- **Workflow Builder**: Integration with Slack's workflow automation
- **Slack Connect**: Cross-workspace assistant availability

### Additional LangGraph Features  
- **Multi-Assistant Routing**: Support for multiple assistant deployments
- **Custom Tool Integration**: Extended tool support beyond memory tools
- **Streaming Responses**: Real-time response streaming for long-form content
- **Run Monitoring**: Enhanced observability and performance metrics