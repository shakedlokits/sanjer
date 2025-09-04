# Usage Guide

## Overview
Sanjer enables Slack users to interact with LangGraph AI assistants directly through Slack messages, mentions, and direct messages.

## Slack Interface Usage

### Mentioning the Bot in Channels
```
@YourBotName What is the weather like today?
```
- Bot responds in thread to maintain conversation context
- Works in any channel where the bot is a member
- Supports multi-turn conversations within threads

### Direct Messages
```
Hello! Can you help me with a task?
```
- No need to @mention the bot in DMs
- Bot responds directly in the DM conversation
- Maintains conversation history across DM sessions

### Thread Conversations
- Bot maintains context within Slack threads
- References previous messages in the conversation
- Stops context building at the bot's last message to prevent loops

## Bot Capabilities

### Memory and Context
- **Conversation Memory**: Uses langmem tools to remember information across conversations
- **Thread Context**: Maintains awareness of conversation history within Slack threads
- **User Recognition**: Remembers user names and references within conversations

### Response Features
- **Markdown Support**: Bot responses support basic Slack markdown formatting
- **Code Blocks**: Code snippets are properly formatted for Slack display
- **Links and References**: External links are converted to Slack-compatible format

## Configuration for Workspace Admins

### Slack App Installation
1. **Create Slack App**: Use provided manifest or configure manually
2. **Install to Workspace**: OAuth installation with required bot scopes
3. **Configure Webhooks**: Set webhook URL to your LangGraph deployment
4. **Test Integration**: Verify bot responds to mentions and DMs

### Bot Scopes Required
- `app_mentions:read` - Receive @mentions in channels
- `channels:history` - Read channel message history for context
- `channels:read` - Basic channel information access
- `chat:write` - Send messages in channels and DMs
- `chat:write.public` - Send messages in public channels
- `im:history` - Read direct message history
- `im:write` - Send direct messages
- `users:read` - Resolve user display names

### Environment Configuration
```bash
# Required Slack Configuration
SLACK_BOT_TOKEN=xoxb-your-workspace-specific-token
SLACK_SIGNING_SECRET=your-app-signing-secret

# Required LangGraph Configuration
LANGGRAPH_ASSISTANT_ID=chat  # Or your specific assistant ID
DEPLOYMENT_URL=https://your-deployment-url

# Optional Configuration
ANTHROPIC_API_KEY=your-anthropic-key  # For Claude model access
CONFIG={"custom": "configuration"}     # Custom assistant configuration
SLACK_BOT_USER_ID=your-bot-user-id    # Auto-detected if not provided
```

## Usage Examples

### Basic Question and Answer
**User**: `@MyBot What is Python?`
**Bot Response**: 
```
Python is a high-level, interpreted programming language known for its simplicity and readability...
```

### Follow-up Conversations
**User**: `@MyBot Can you help me write a function?`
**Bot Response**: `I'd be happy to help! What kind of function are you looking to write?`
**User**: `A function to calculate fibonacci numbers`
**Bot Response**: 
```python
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)
```

### Memory Integration
**User**: `@MyBot Remember that I prefer Python over JavaScript`
**Bot Response**: `I'll remember that you prefer Python over JavaScript for future conversations.`
**User** (later): `@MyBot What programming language should I use?`
**Bot Response**: `Based on your preference for Python over JavaScript, I'd recommend Python for...`

## Troubleshooting

### Bot Not Responding
- **Check Bot Membership**: Ensure bot is added to the channel
- **Verify Mention Format**: Use proper @mention syntax
- **Review Bot Scopes**: Confirm all required permissions are granted
- **Check Webhook Configuration**: Verify webhook URL is correct and accessible

### Formatting Issues
- **Markdown Rendering**: Bot converts markdown to Slack-compatible formatting
- **Code Block Display**: Multi-line code uses Slack's code block formatting
- **Link Formatting**: External links converted to Slack's link format

### Performance Considerations
- **Response Time**: Initial response may take longer for complex queries
- **Context Loading**: Thread responses include conversation history processing
- **Rate Limiting**: Bot respects Slack API rate limits for high-volume usage

## Best Practices

### For End Users
- **Clear Questions**: Ask specific, clear questions for better responses
- **Use Threads**: Keep related conversations in threads for better context
- **Be Patient**: Complex queries may take longer to process

### For Administrators
- **Monitor Usage**: Track bot usage patterns and response quality
- **Update Configuration**: Regularly review and update assistant configuration
- **Manage Permissions**: Ensure appropriate channel access and user permissions
- **Backup Configuration**: Document bot configuration and deployment settings