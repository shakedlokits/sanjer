# System Architecture

## Overview
Sanjer implements an event-driven architecture that bridges Slack workspaces with LangGraph AI platform deployments. The system uses FastAPI with async processing, background task queues, and webhook-based callbacks to enable real-time AI assistant interactions within Slack.

## System Architecture Diagram

```mermaid
graph TB
    subgraph "External Services"
        SlackAPI[Slack API]
        SlackWorkspace[Slack Workspace]
        LangGraphPlatform[LangGraph Platform]
    end
    
    subgraph "Sanjer Application"
        subgraph "FastAPI Server"
            SlackEndpoint["/events/slack<br/>Slack Webhook Handler"]
            CallbackEndpoint["/callbacks/{thread_id}<br/>LangGraph Callback Handler"]
            RequestHandler[AsyncSlackRequestHandler<br/>slack-bolt Integration]
        end
        
        subgraph "Async Processing Layer"
            TaskQueue[asyncio.Queue<br/>TASK_QUEUE]
            BackgroundWorker[Background Worker<br/>Async Task Processing]
        end
        
        subgraph "Integration Clients"
            SlackBoltApp[Slack Bolt AsyncApp<br/>Web API Client]
            LangGraphSDK[LangGraph SDK Client<br/>Platform Integration]
        end
        
        subgraph "Data Processing"
            ContextBuilder[Thread Context Builder<br/>Message History & User Names]
            MessageFormatter[Message Formatter<br/>Markdown → Slack Format]
            UserCache[User Name Cache<br/>In-Memory Display Names]
        end
        
        subgraph "Configuration"
            EnvConfig[Environment Configuration<br/>Slack & LangGraph Credentials]
        end
    end
    
    subgraph "LangGraph Deployment"
        ReactAgent[ReAct Agent<br/>Claude-3.5-Sonnet]
        MemoryTools[Memory Tools<br/>langmem Integration]
        GraphConfig[Graph Configuration<br/>langgraph.json]
    end
    
    %% External API Flows
    SlackWorkspace -->|Events: mentions, DMs, messages| SlackAPI
    SlackAPI -->|POST /events/slack| SlackEndpoint
    
    %% Internal Processing Flow
    SlackEndpoint --> RequestHandler
    RequestHandler -->|Queue Event| TaskQueue
    TaskQueue -->|Process Event| BackgroundWorker
    
    %% Context Building
    BackgroundWorker --> ContextBuilder
    ContextBuilder -->|Fetch Thread History| SlackBoltApp
    ContextBuilder -->|Resolve User Names| UserCache
    ContextBuilder -->|Cache Miss| SlackBoltApp
    
    %% LangGraph Integration
    BackgroundWorker -->|Create Run| LangGraphSDK
    LangGraphSDK -->|HTTP Request| LangGraphPlatform
    LangGraphPlatform -->|Execute| ReactAgent
    ReactAgent --> MemoryTools
    
    %% Callback Flow
    LangGraphPlatform -->|Webhook Callback| CallbackEndpoint
    CallbackEndpoint -->|Queue Callback| TaskQueue
    BackgroundWorker -->|Process Callback| MessageFormatter
    MessageFormatter -->|Post Message| SlackBoltApp
    SlackBoltApp -->|Response| SlackAPI
    SlackAPI -->|Deliver| SlackWorkspace
    
    %% Configuration Dependencies
    EnvConfig -.->|Configure| SlackBoltApp
    EnvConfig -.->|Configure| LangGraphSDK
    GraphConfig -.->|Define| ReactAgent
    
    classDef external fill:#ffebee,stroke:#c62828,stroke-width:2px
    classDef server fill:#e3f2fd,stroke:#1565c0,stroke-width:2px
    classDef processing fill:#f3e5f5,stroke:#7b1fa2,stroke-width:2px
    classDef integration fill:#e8f5e8,stroke:#2e7d32,stroke-width:2px
    classDef langgraph fill:#fff3e0,stroke:#ef6c00,stroke-width:2px
    
    class SlackAPI,SlackWorkspace,LangGraphPlatform external
    class SlackEndpoint,CallbackEndpoint,RequestHandler server
    class TaskQueue,BackgroundWorker,ContextBuilder,MessageFormatter,UserCache processing
    class SlackBoltApp,LangGraphSDK integration
    class ReactAgent,MemoryTools,GraphConfig langgraph
```

## Core Components

### FastAPI Server Layer
- **Slack Webhook Handler** (`/events/slack`): Receives and validates Slack events with signature verification
- **Callback Webhook Handler** (`/callbacks/{thread_id}`): Processes LangGraph completion callbacks
- **AsyncSlackRequestHandler**: slack-bolt integration for FastAPI with async request processing
- **Lifespan Management**: Background worker startup/shutdown with graceful termination

### Async Processing Layer
- **Task Queue** (`asyncio.Queue`): Thread-safe message queue for decoupling event reception from processing
- **Background Worker**: Long-running async task that processes queued events and callbacks
- **Event Types**: Handles `slack_message` events and `callback` events with different processing logic

### Integration Clients
- **Slack Bolt AsyncApp**: Async client for Slack Web API operations (messaging, user info, conversation history)
- **LangGraph SDK Client**: Platform integration for creating runs and managing AI assistant interactions
- **Authentication**: OAuth tokens for Slack, platform URLs and assistant IDs for LangGraph

### Data Processing Components
- **Thread Context Builder**: Fetches conversation history and builds contextual messages for AI processing
- **Message Formatter**: Converts AI responses from markdown to Slack-compatible formatting
- **User Name Cache**: In-memory cache for Slack user display name resolution with batch fetching

## Data Flow Architecture

### Slack Event Processing Flow
1. **Event Reception**: Slack POSTs event to `/events/slack` with signature verification
2. **Event Validation**: Filter for bot-directed messages (mentions, DMs) and validate structure
3. **Async Queuing**: Queue valid events in `TASK_QUEUE` for background processing
4. **Context Building**: Fetch thread history, resolve user names, build contextual prompt
5. **LangGraph Invocation**: Create run with processed message and callback webhook URL
6. **Acknowledgment**: Return 200 OK to Slack within 3-second timeout requirement

### LangGraph Callback Processing Flow
1. **Callback Reception**: LangGraph platform POSTs completion data to `/callbacks/{thread_id}`
2. **Response Extraction**: Extract latest message from LangGraph state values
3. **Content Formatting**: Convert markdown formatting to Slack-compatible syntax
4. **Slack Delivery**: Post formatted response to original Slack thread with preserved context
5. **Error Handling**: Log delivery failures while maintaining conversation continuity

### Thread Context Management
- **Thread Identification**: Generate UUIDs based on Slack thread timestamp and channel ID
- **History Retrieval**: Fetch conversation history with pagination support up to bot's last message
- **User Resolution**: Resolve user IDs to display names with caching and batch API calls
- **Context Formatting**: Structure messages with speaker attribution in XML-like format

## Scalability and Performance

### Async Processing Design
- **Non-blocking I/O**: All external API calls use async/await for concurrent processing
- **Background Workers**: Separate processing thread prevents webhook timeout issues
- **Task Queue**: In-memory queue with configurable processing concurrency
- **Connection Pooling**: Reuse HTTP connections for Slack API and LangGraph platform calls

### Caching Strategy
- **User Name Cache**: In-memory cache reduces Slack API calls for frequent user interactions
- **Thread Context**: Smart context building stops at bot's last message to prevent infinite context
- **Configuration Cache**: Environment variables cached at startup for performance

### Resource Management
- **Memory Usage**: Bounded task queue prevents memory exhaustion under high load
- **API Rate Limits**: Built-in slack-bolt rate limiting and retry logic for Slack API calls
- **Connection Management**: Proper cleanup of HTTP connections and async resources

## Security Architecture

### Authentication and Authorization
- **Slack Webhook Verification**: HMAC signature validation using signing secret
- **OAuth Token Security**: Bot tokens with minimal required scopes for functionality
- **LangGraph Platform**: Platform authentication via SDK configuration
- **Environment Security**: Sensitive credentials via environment variables only

### Data Privacy
- **No Persistent Storage**: All conversation data flows through without local persistence
- **User Context**: User names cached only for performance, not for data collection
- **Message Processing**: Messages processed and forwarded without logging sensitive content
- **Webhook Security**: Callback URLs include unique thread identifiers for request validation

### Network Security
- **HTTPS Only**: All external communications use encrypted connections
- **Webhook Endpoints**: Public endpoints with cryptographic verification
- **Internal Communication**: Local processing with secure external API integration

## Deployment Architecture

### LangGraph Platform Integration
- **Custom Routes**: Sanjer deployed as custom HTTP routes within LangGraph platform
- **Shared Runtime**: Benefits from LangGraph platform's scaling and infrastructure
- **Loopback Communication**: Internal communication via platform's service discovery
- **Configuration**: Managed via LangGraph platform environment and deployment settings

### Standalone Deployment Options
- **Docker Containerization**: Can be containerized for independent deployment
- **Environment Configuration**: Flexible configuration via environment variables
- **Health Checks**: Built-in health check endpoints for load balancer integration
- **Logging**: Structured logging for observability and monitoring integration

### Production Considerations
- **High Availability**: Multiple worker instances with shared state via external services
- **Load Balancing**: HTTP load balancing for webhook endpoints
- **Monitoring**: Integration with observability platforms for metrics and alerting
- **Backup Strategy**: Stateless design eliminates backup requirements for application data

## Error Handling and Resilience

### Slack Integration Resilience
- **Retry Logic**: Built-in slack-bolt retry mechanisms for API failures
- **Rate Limit Handling**: Automatic backoff and retry for rate limit scenarios
- **Webhook Reliability**: Proper HTTP status codes and error responses for Slack
- **Event Validation**: Robust parsing and validation of incoming Slack events

### LangGraph Integration Resilience
- **SDK Error Handling**: Proper exception handling for LangGraph platform failures
- **Callback Reliability**: Graceful handling of callback failures and retries
- **Timeout Management**: Appropriate timeouts for long-running AI assistant operations
- **State Recovery**: Stateless design enables recovery from platform disruptions

### System Resilience
- **Background Worker Recovery**: Worker restarts on unhandled exceptions with logging
- **Queue Management**: Bounded queues prevent memory exhaustion under load
- **Graceful Shutdown**: Proper cleanup of resources and in-flight requests
- **Monitoring Integration**: Structured error logging for operational visibility