"""Sample tests demonstrating the mock Slack client behaviour."""

import asyncio

from langgraph_slack.mock_slack_client import MockSlackClient


def test_chat_postMessage_and_history_roundtrip():
    async def scenario():
        client = MockSlackClient()
        await client.chat_postMessage(channel="C123", text="hi")
        return await client.conversations_history("C123")

    history = asyncio.run(scenario())
    assert history == {"messages": [{"text": "hi", "user": "U_MOCK"}]}


def test_thread_replies():
    async def scenario():
        client = MockSlackClient()
        await client.chat_postMessage(channel="C123", text="root")
        await client.chat_postMessage(channel="C123", text="reply", thread_ts="1")
        return await client.conversations_replies("C123", "1")

    replies = asyncio.run(scenario())
    assert replies == {"messages": [{"text": "reply", "user": "U_MOCK"}]}
