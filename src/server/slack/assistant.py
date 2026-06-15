import logging
from slack_sdk.web.async_client import AsyncWebClient
from typing import Optional
from slack_bolt.adapter.fastapi.async_handler import AsyncSlackRequestHandler
from slack_bolt.async_app import (
    AsyncApp,
    AsyncAssistant,
    AsyncSay,
    AsyncGetThreadContext,
    AsyncSetSuggestedPrompts,
    AsyncSetStatus,
    AsyncBoltContext,
    AsyncSetTitle,
)

from server.clients.agent import call_agent
from utils.configuration import configuration
from utils.string_normalizer import to_slack_text

assistant = AsyncAssistant()


@assistant.thread_started
async def start_assistant_thread(
    say: AsyncSay,
    get_thread_context: AsyncGetThreadContext,
    set_suggested_prompts: AsyncSetSuggestedPrompts,
    logger: logging.Logger,
):
    try:
        await say(
            "Hi there! How can I help you today? :robot_face: \nI'm a work in progress, to add new features, please add them to my GitHub repository: https://github.com/Secful/sanjer"
        )
    except Exception as e:
        logger.exception(f"Failed to handle an assistant_thread_started event: {e}", e)
        await say(f":warning: Something went wrong! ({e})")


@assistant.user_message
async def respond_in_assistant_thread(
    payload: dict,
    logger: logging.Logger,
    context: AsyncBoltContext,
    set_status: AsyncSetStatus,
    set_title: AsyncSetTitle,
    get_thread_context: Optional[AsyncGetThreadContext],
    client: AsyncWebClient,
    say: AsyncSay,
):
    try:
        await set_status("is typing...")

        logger.info(
            "Received a user message event",
            extra={
                "bot_user_id": context.bot_user_id,
                "user_id": context.user_id,
                "channel_id": context.channel_id,
                "thread_ts": context.thread_ts,
                "text": payload["text"],
            },
        )
        response = await call_agent(
            bot_user_id=context.bot_user_id,
            user_id=context.user_id,
            channel_id=context.channel_id,
            thread_ts=context.thread_ts,
            message=payload["text"],
        )

        reply = response["messages"][-1]["content"]
        parsed_reply = to_slack_text(reply)
        logger.info(
            "Reply from agent", extra={"reply": reply, "parsed_reply": parsed_reply}
        )

        await say(parsed_reply)

    except Exception as e:
        logger.exception(f"Failed to handle a user message event: {e}")
        await say(f":warning: Something went wrong! ({e})")


slack_app = AsyncSlackRequestHandler(
    AsyncApp(
        logger=logging.getLogger(__name__),
        token=configuration.SLACK_BOT_TOKEN,
        signing_secret=configuration.SLACK_SIGNING_SECRET,
        ignoring_self_assistant_message_events_enabled=True,
    )
)
slack_app.app.use(assistant)
