# External API Documentation - Current Implementation

## Overview
Sanjer provides Slack webhook endpoints for receiving events and integrates with the LangGraph platform API for AI assistant communication.

## External APIs Provided - CURRENTLY AVAILABLE

### Slack Integration Endpoints
#### Slack Events Webhook
- **Method:** POST
- **Path:** `/events/slack`
- **Description:** Primary endpoint for receiving Slack events (messages, mentions, DMs)
- **Request:** Slack Event API payload with event data and verification headers
- **Response:** 200 OK acknowledgment for successful event processing
- **Authentication:** Slack signing secret verification via headers
- **Example:** Slack automatically POSTs to this endpoint when events occur
- **Status:** ✅ Working - Handles message events, app mentions, DMs
- **Implementation:** `server.py:182` - FastAPI endpoint with AsyncSlackRequestHandler

#### LangGraph Callback Webhook
- **Method:** POST
- **Path:** `/callbacks/{thread_id}`
- **Description:** Receives completion callbacks from LangGraph platform runs
- **Request:** JSON payload with thread results and metadata
- **Response:** `{"status": "success"}` confirmation
- **Authentication:** Internal LangGraph platform authentication
- **Example:** LangGraph platform calls this when assistant completes response
- **Status:** ✅ Working - Processes LangGraph responses and posts to Slack
- **Implementation:** `server.py:204` - Thread-specific callback handling

## External APIs Consumed - CURRENTLY INTEGRATED

### LangGraph Platform API
#### Create Run
- **Service:** LangGraph SDK Client
- **Purpose:** Creates new assistant runs with message input and webhook callbacks
- **Authentication:** LangGraph platform URL and assistant ID configuration
- **Data Format:** Messages array with user role and content
- **Example:** `LANGGRAPH_CLIENT.runs.create()` with thread_id and webhook
- **Status:** ✅ Working - Async run creation with metadata and configuration
- **Implementation:** `server.py:82` - Creates runs with Slack event context

### Slack Web API
#### Chat Post Message
- **Service:** Slack Bolt AsyncApp client
- **Purpose:** Sends LangGraph responses back to Slack channels and threads
- **Authentication:** SLACK_BOT_TOKEN for API calls
- **Data Format:** Channel ID, thread timestamp, formatted text content
- **Example:** `app.client.chat_postMessage()` with markdown-cleaned responses
- **Status:** ✅ Working - Thread-aware message posting with metadata
- **Implementation:** `server.py:124` - Posts formatted responses to conversations

#### User Info API
- **Service:** Slack Bolt AsyncApp client
- **Purpose:** Fetches user display names for contextual message formatting
- **Authentication:** SLACK_BOT_TOKEN with users:read scope
- **Data Format:** User ID to display name/real name mapping
- **Example:** `app.client.users_info(user=uid)` with caching
- **Status:** ✅ Working - Cached user name resolution for mentions
- **Implementation:** `server.py:277` - Async batch user info fetching

#### Conversation Replies API
- **Service:** Slack Bolt AsyncApp client  
- **Purpose:** Retrieves thread history for contextual conversations
- **Authentication:** SLACK_BOT_TOKEN with channels:history scope
- **Data Format:** Channel ID and thread timestamp to fetch message history
- **Example:** `app.client.conversations_replies()` with pagination
- **Status:** ✅ Working - Thread context building with cursor-based pagination
- **Implementation:** `server.py:248` - Thread history fetching with error handling

## Data Flow Patterns

### Slack to LangGraph Flow
1. Slack sends event to `/events/slack` webhook
2. Event queued in `TASK_QUEUE` for async processing
3. Background worker processes event and calls LangGraph SDK
4. LangGraph platform receives run with webhook callback URL

### LangGraph to Slack Flow
1. LangGraph platform completes assistant run
2. Platform POSTs results to `/callbacks/{thread_id}`
3. Server extracts message content and formats for Slack
4. Response sent to original Slack thread via Web API

## External Interfaces - NOT YET IMPLEMENTED
### Planned External Integrations
- Slack Interactive Components (buttons, modals, shortcuts)
- Slack App Home interface for configuration
- Multiple LangGraph deployment routing
- Slack Workflow Builder integration