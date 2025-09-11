import logging
from slack_bolt import AssistantThreadContext
from slack_bolt.context.get_thread_context.async_get_thread_context import AsyncGetThreadContext
from slack_sdk.errors import SlackApiError
from slack_sdk.web.async_client import AsyncWebClient, AsyncSlackResponse
from typing import Optional

from server.models import ConversationInfoResponse, ConversationsHistoryResponse, ConversationsHistorySuccess

async def get_thread_context(getter: AsyncGetThreadContext) -> Optional[AssistantThreadContext]:
    try:
        return await getter()
    except Exception as e:
        logging.error(f"Failed to fetch thread context: {e}")
        return None

async def get_channel_information(channel_id: str, client: AsyncWebClient) -> Optional[ConversationInfoResponse]:
    try:
        channel_info = await client.conversations_info(channel=channel_id)
    except Exception as e:
        logging.error(f"Failed to fetch channel information for channel {channel_id}: {e}")
        return None

    channel_data: ConversationInfoResponse = channel_info.data
    if not channel_data.get("ok", False):
        logging.error(f"Error reported by server while fetching channel information: {channel_info.data}")
        return None

    return channel_data

async def get_channel_conversation_history(channel_id: str, client: AsyncWebClient, limit: int = 50) -> Optional[ConversationsHistorySuccess]:
    try:
        channel_history: AsyncSlackResponse = await client.conversations_history(channel=channel_id, limit=limit)
    except SlackApiError as e:
        if e.response["error"] == "not_in_channel":
            await client.conversations_join(channel=channel_id)
            channel_history = await client.conversations_history(
                channel=channel_id,
                limit=limit,
                include_all_metadata=False,
            )
        else:
            logging.error(f"Failed to fetch channel history for channel {channel_id}: {e}")
            return None

    channel_data: ConversationsHistoryResponse = channel_history.data
    if not channel_data.get("ok", False):
        logging.error(f"Error reported by server while fetching channel history: {channel_history.data}")
        return None

    return channel_data