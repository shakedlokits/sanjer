# Sanjer - LangGraph Slack Assistant

Sanjer is a Slack assistant built on LangGraph. It's a simple React agent that can be that can be interacted with via Slack and simply expanded to include more features.

> NOTE: This is a work in progress. If you have any questions or suggestions, please open an issue or a PR.
> For any other questions, please reach out to Shaked Lokits.

## Getting Started

1. Install `uv` (optional) and dependencies.
    ```shell
    curl -LsSf https://astral.sh/uv/install.sh | sh
    uv sync --dev
    ```

2. Source the local virtual environment.
    ```shell
    source .venv/bin/activate
    ```
   
3. Run the application.
    ```shell
    uv run langgraph dev
    ```

It will open the langgraph studio in the browser so you can test your development.

## Deployment

1. Install `uv` (optional) and dependencies.
    ```shell
    curl -LsSf https://astral.sh/uv/install.sh | sh
    uv sync --dev
    ```

2. Create a Slack app https://api.slack.com/apps/ and select `From A Manifest`.

3. Copy the below manifest and paste it into the `Manifest` field.

   * Replace `<ASSISTANT_NAME>` with your app's name and `<ASSISTANT_DESCRIPTION>` with your app's description.
   * Replace `<YOUR_LANGGRAPH_DEPLOYMENT_URL>` with your LangGraph platform URL (if you're testing locally, you can use something like ngrok for tunneling)
   * The scopes give the app the necessary permissions to read and write messages.
   * The events are what we want to receive from Slack.

    ```JSON
    {
      "display_information": {
        "name": "<ASSISTANT_NAME>"
      },
      "features": {
        "bot_user": {
          "display_name": "Sanjer",
          "always_online": true
        },
        "assistant_view": {
          "assistant_description": "<ASSISTANT_DESCRIPTION>"
        }
      },
      "oauth_config": {
        "scopes": {
          "bot": [
            "app_mentions:read",
            "channels:history",
            "channels:join",
            "channels:read",
            "chat:write",
            "chat:write.public",
            "groups:history",
            "groups:read",
            "im:history",
            "im:read",
            "im:write",
            "mpim:history",
            "assistant:write"
          ]
        }
      },
      "settings": {
        "event_subscriptions": {
          "request_url": "<YOUR_LANGGRAPH_DEPLOYMENT_URL>/events/slack",
          "bot_events": [
            "app_mention",
            "assistant_thread_context_changed",
            "assistant_thread_started",
            "message.channels",
            "message.im",
            "message.mpim"
          ]
        },
        "org_deploy_enabled": false,
        "socket_mode_enabled": false,
        "token_rotation_enabled": false
      }
    }
    ```

4. Got to `OAuth & Permissions` and `Install App to Workspace`.

5. Copy `SLACK_BOT_TOKEN` and `SLACK_SIGNING_SECRET` to the `.env` file: 
   * `OAuth & Permissions` page will expose the app's `SLACK_BOT_TOKEN` after installation.
   * Go to "Basic Information" and get `SLACK_SIGNING_SECRET`.
   * `SLACK_BOT_TOKEN` is used to authenticate API calls FROM your bot TO Slack.
   * `SLACK_SIGNING_SECRET` is used to verify that incoming requests TO your server are actually FROM Slack.

6. Copy your LangGraph deployment's URL and assistant ID (or graph name) to the `.env` file.
   * The `.env.example` file shows the required environment variables.
   * Example environment variables:
    ```shell
    # Slack configuration
    SLACK_SIGNING_SECRET=your-slack-signing-secret
    SLACK_BOT_TOKEN=xoxb-your-slack-bot-token
    
    # Anthropic API (Claude models)
    ANTHROPIC_API_KEY=your-anthropic-api-key
    
    # LangGraph configuration
    LANGSMITH_PROJECT=your-langsmith-project-name
    LANGSMITH_API_KEY=your-langsmith-api-key
    LANGGRAPH_CONFIG={}
    ```

7. Deploy your application to the LangGraph platform with custom routes.  
    The Slack routes are added directly to the API server deployed on the LangGraph platform, using the custom routes support as documented at https://langchain-ai.github.io/langgraph/how-tos/http/custom_routes/.
    The langgraph client uses the loopback route to send run requests back to the LangGraph platform.

8. Add your LangGraph platform URL to `Event Subscriptions` in Slack with `/events/slack` appended.
   * E.g., `https://your-langgraph-platform-url/events/slack` as the request URL. 
   * This is the URL that Slack will send events to.

## Acknowledgements

This project is based on the [LangGraph Application Integration with Slack](https://github.com/langchain-ai/langgraph-messaging-integrations) example.