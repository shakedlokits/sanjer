from __future__ import annotations

from typing import Any, Dict, List, Tuple


class MockSlackClient:
    """In-memory mock of Slack's :class:`AsyncWebClient`.

    This mock implements a minimal subset of the methods used by
    :mod:`langgraph_slack.assistant_server` so the server can be exercised
    without contacting the real Slack API. Messages are stored in-memory and
    can be pre-loaded for predictable responses during tests.
    """

    def __init__(
        self,
        channels: Dict[str, List[Dict[str, str]]] | None = None,
        threads: Dict[Tuple[str, str], List[Dict[str, str]]] | None = None,
    ) -> None:
        self.channels = channels or {}
        self.threads = threads or {}

    async def conversations_history(self, channel: str, limit: int = 50) -> Dict[str, List[Dict[str, str]]]:
        """Return recent messages for a channel."""
        messages = self.channels.get(channel, [])
        return {"messages": messages[-limit:]}

    async def conversations_join(self, channel: str) -> Dict[str, Any]:
        """Simulate joining a channel."""
        self.channels.setdefault(channel, [])
        return {"ok": True, "channel": channel}

    async def conversations_replies(
        self,
        channel: str,
        ts: str,
        oldest: str | None = None,
        limit: int = 10,
    ) -> Dict[str, List[Dict[str, str]]]:
        """Return messages in a thread."""
        messages = self.threads.get((channel, ts), [])
        return {"messages": messages[-limit:]}

    async def chat_postMessage(
        self,
        channel: str,
        text: str,
        thread_ts: str | None = None,
    ) -> Dict[str, Any]:
        """Store a message in the appropriate channel or thread."""
        message = {"text": text, "user": "U_MOCK"}
        if thread_ts:
            self.threads.setdefault((channel, thread_ts), []).append(message)
        else:
            self.channels.setdefault(channel, []).append(message)
        return {"ok": True, "ts": "0"}
