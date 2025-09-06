"""Tests for the assistant server using an in-memory Slack client."""

import asyncio
import logging
from types import SimpleNamespace

from langgraph_slack.assistant_server import (
    respond_in_assistant_thread,
    start_assistant_thread,
)
from langgraph_slack.mock_slack_client import MockSlackClient


def test_respond_in_assistant_thread_returns_test_message():
    messages = []

    async def say(text: str):
        messages.append(text)

    async def set_status(_: str):
        pass

    async def get_thread_context():
        return SimpleNamespace(channel_id=None)

    client = MockSlackClient()
    context = SimpleNamespace(channel_id="C123", thread_ts="123")
    payload = {"text": "Hello"}
    logger = logging.getLogger(__name__)

    asyncio.run(
        respond_in_assistant_thread(
            payload, logger, context, set_status, get_thread_context, client, say
        )
    )

    assert messages == ["Test message"]


def test_start_assistant_thread_sends_initial_prompt():
    messages: list[str] = []
    captured = {}

    async def say(text: str):
        messages.append(text)

    async def get_thread_context():
        return SimpleNamespace(channel_id=None)

    async def set_suggested_prompts(prompts):
        captured["prompts"] = prompts

    logger = logging.getLogger(__name__)

    asyncio.run(
        start_assistant_thread(
            say, get_thread_context, set_suggested_prompts, logger
        )
    )

    assert messages == ["How can I help you?"]
    assert captured["prompts"][0]["title"] == "What does Slack stand for?"
