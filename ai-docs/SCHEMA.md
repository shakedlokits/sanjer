# External Data Schema - Current Implementation

## Overview
Sanjer interfaces with Slack Event API data structures and LangGraph platform message schemas. No persistent database storage is used - all data flows through external API integrations.

## Slack Event Data Models - IMPLEMENTED INTERFACES

### SlackMessageData TypedDict
Core message event structure received from Slack Events API:

```python
class SlackMessageData(TypedDict):
    user: str                    # Slack user ID who sent message
    type: str                    # Event type (always "message")
    subtype: str | None         # Message subtype (bot_message, etc.)
    ts: str                     # Message timestamp (unique identifier)
    thread_ts: str | None       # Parent message timestamp if in thread
    client_msg_id: str          # Client-generated message ID
    text: str                   # Message text content
    team: str                   # Slack workspace ID
    parent_user_id: str         # Original thread starter user ID
    blocks: list[dict]          # Rich formatting blocks
    channel: str                # Channel/conversation ID
    event_ts: str              # Event timestamp
    channel_type: str          # Channel type (im, channel, etc.)
```
**Location**: `server.py:27-41`
**Usage**: Type validation for incoming Slack message events

## LangGraph Message Schema - INTEGRATED FORMAT

### Input Message Format
Messages sent to LangGraph platform via SDK:

```python
{
    "messages": [
        {
            "role": "user",              # Message sender role
            "content": str               # Processed message content with context
        }
    ]
}
```
**Location**: `server.py:85-92`
**Usage**: LangGraph run creation input with contextual thread history

### Output Message Format
Response messages received from LangGraph callbacks:

```python
{
    "messages": [
        {
            "role": "assistant",         # AI assistant role
            "content": str | list[dict]  # Response content (text or structured)
        }
    ]
}
```
**Location**: `server.py:114` - Extracts `messages[-1]` for latest response
**Usage**: LangGraph callback processing and Slack response formatting

## Task Queue Data Structures - CURRENT IMPLEMENTATION

### Slack Message Task
Internal task structure for async message processing:

```python
{
    "type": "slack_message",
    "event": SlackMessageData        # Complete Slack event payload
}
```

### Callback Task  
Internal task structure for LangGraph callback processing:

```python
{
    "type": "callback", 
    "event": {
        "thread_id": str,            # LangGraph thread identifier
        "values": dict,              # State values containing messages
        "metadata": dict             # Slack context (channel, thread_ts, etc.)
    }
}
```
**Location**: `server.py:60-138` - Task processing logic
**Usage**: Background worker queue for async event handling

## External API Integration Models

### LangGraph Run Metadata
Metadata passed to LangGraph platform runs:

```python
{
    "event": "slack",
    "slack_event_type": "message", 
    "bot_user_id": str,            # Slack bot user identifier
    "slack_user_id": str,          # Message sender user ID
    "channel_id": str,             # Slack channel identifier
    "channel": str,                # Duplicate channel identifier
    "thread_ts": str | None,       # Thread parent timestamp
    "event_ts": str,              # Event timestamp
    "channel_type": str           # Channel type classification
}
```
**Location**: `server.py:94-104`
**Usage**: Context preservation between Slack and LangGraph platforms

## User Context Management - IMPLEMENTED CACHING

### User Name Cache
In-memory cache for Slack user display name resolution:

```python
USER_NAME_CACHE: dict[str, str] = {}  # user_id -> display_name mapping
```
**Location**: `server.py:23`
**Usage**: Performance optimization for frequent user name lookups

### Thread Context Processing
Dynamic thread history structure for contextual conversations:

```python
# Contextual message format sent to LangGraph
contextual_message = """
Preceding context:
<slackMessage user="DisplayName">Previous message content</slackMessage>

New message:  
<slackMessage user="DisplayName">Current message content</slackMessage>
"""
```
**Location**: `server.py:292-338` - Context building with user name resolution
**Usage**: Maintains conversation continuity across Slack threads

## External Configuration Schema

### Environment Variables Schema
Required external configuration for API integrations:

```bash
# Slack API Configuration
SLACK_BOT_TOKEN=xoxb-*          # Slack Bot User OAuth Token
SLACK_SIGNING_SECRET=*          # Slack Request Verification Secret
SLACK_BOT_USER_ID=*            # Slack Bot User ID (optional, auto-detected)
SLACK_CHANNEL_ID=*             # Default channel for responses (optional)

# LangGraph Platform Configuration  
LANGGRAPH_URL=*                # LangGraph platform base URL (optional)
LANGGRAPH_ASSISTANT_ID=*       # Assistant/graph identifier
DEPLOYMENT_URL=*               # Public webhook base URL for callbacks
CONFIG=*                       # JSON configuration for LangGraph runs
```
**Location**: `config.py:6-24`
**Usage**: External API authentication and service endpoint configuration