import logging
from fastapi import FastAPI, Request
from slack_sdk.web.async_client import AsyncWebClient
from typing import List, Dict
from slack_sdk.errors import SlackApiError
from slack_bolt.adapter.fastapi.async_handler import AsyncSlackRequestHandler
from slack_bolt.async_app import AsyncApp, AsyncAssistant, AsyncSay, AsyncGetThreadContext, AsyncSetSuggestedPrompts, AsyncSetStatus, AsyncBoltContext
import uvicorn

from langgraph_slack import config

assistant = AsyncAssistant()

# This listener is invoked when a human user opened an assistant thread
@assistant.thread_started
async def start_assistant_thread(
        say: AsyncSay,
        get_thread_context: AsyncGetThreadContext,
        set_suggested_prompts: AsyncSetSuggestedPrompts,
        logger: logging.Logger,
):
    try:
        await say("How can I help you?")

        prompts: List[Dict[str, str]] = [
            {
                "title": "What does Slack stand for?",
                "message": "Slack, a business communication service, was named after an acronym. Can you guess what it stands for?",
            },
            {
                "title": "Write a draft announcement",
                "message": "Can you write a draft announcement about a new feature my team just released? It must include how impactful it is.",
            },
            {
                "title": "Suggest names for my Slack app",
                "message": "Can you suggest a few names for my Slack app? The app helps my teammates better organize information and plan priorities and action items.",
            },
        ]

        thread_context = await get_thread_context()
        if thread_context is not None and thread_context.channel_id is not None:
            summarize_channel = {
                "title": "Summarize the referred channel",
                "message": "Can you generate a brief summary of the referred channel?",
            }
            prompts.append(summarize_channel)

        await set_suggested_prompts(prompts=prompts)
    except Exception as e:
        logger.exception(f"Failed to handle an assistant_thread_started event: {e}", e)
        await say(f":warning: Something went wrong! ({e})")


# This listener is invoked when the human user sends a reply in the assistant thread
@assistant.user_message
async def respond_in_assistant_thread(
        payload: dict,
        logger: logging.Logger,
        context: AsyncBoltContext,
        set_status: AsyncSetStatus,
        get_thread_context: AsyncGetThreadContext,
        client: AsyncWebClient,
        say: AsyncSay,
):
    try:
        user_message = payload["text"]
        await set_status("is typing...")

        if user_message == "Can you generate a brief summary of the referred channel?":
            # the logic here requires the additional bot scopes:
            # channels:join, channels:history, groups:history
            thread_context = await get_thread_context()
            referred_channel_id = thread_context.get("channel_id")
            try:
                channel_history = client.conversations_history(channel=referred_channel_id, limit=50)
            except SlackApiError as e:
                if e.response["error"] == "not_in_channel":
                    # If this app's bot user is not in the public channel,
                    # we'll try joining the channel and then calling the same API again
                    await client.conversations_join(channel=referred_channel_id)
                    channel_history = await client.conversations_history(channel=referred_channel_id, limit=50)
                else:
                    raise e

            prompt = f"Can you generate a brief summary of these messages in a Slack channel <#{referred_channel_id}>?\n\n"
            for message in reversed(channel_history.get("messages")):
                if message.get("user") is not None:
                    prompt += f"\n<@{message['user']}> says: {message['text']}\n"
            messages_in_thread = [{"role": "user", "content": prompt}]

            # TODO: We introduce the LLM here.
            returned_message = "Test message"
            await say(returned_message)
            return

        replies = await client.conversations_replies(
            channel=context.channel_id,
            ts=context.thread_ts,
            oldest=context.thread_ts,
            limit=10,
        )
        messages_in_thread: List[Dict[str, str]] = []
        for message in replies["messages"]:
            role = "user" if message.get("bot_id") is None else "assistant"
            messages_in_thread.append({"role": role, "content": message["text"]})

        # TODO: We introduce the LLM here.
        returned_message = "Test message"
        await say(returned_message)

    except Exception as e:
        logger.exception(f"Failed to handle a user message event: {e}")
        await say(f":warning: Something went wrong! ({e})")


slack_app = AsyncSlackRequestHandler(AsyncApp(
    logger=logging.getLogger(__name__),
    token=config.SLACK_BOT_TOKEN,
    signing_secret=config.SLACK_SIGNING_SECRET,
    ignoring_self_assistant_message_events_enabled=False,
))
slack_app.app.use(assistant)


@slack_app.app.event("message")
async def handle_message_events(body, logger):
    logger.info(body)

# TODO: Add lifespan management
app = FastAPI()


@app.post("/events/slack")
async def slack_endpoint(req: Request):
    return await slack_app.handle(req)


if __name__ == "__main__":
    uvicorn.run("langgraph_slack.assistant_server:app", host="0.0.0.0", port=2024)
