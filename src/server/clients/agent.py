import uuid
from langgraph_sdk import get_client
from pydantic import validate_call
from typing import Unpack, TypedDict
from server.models import LangGraphResponse
from utils.configuration import configuration

langgraph_client = get_client(
    url=configuration.LANGGRAPH_DEPLOYMENT_URL,
    api_key=configuration.LANGSMITH_API_KEY,
)

class AgentCallParameters(TypedDict):
    bot_user_id: str
    user_id: str
    channel_id: str
    thread_ts: str
    message: str

@validate_call
async def call_agent(**kwargs: Unpack[AgentCallParameters]) -> LangGraphResponse:
    thread_id = str(uuid.uuid5(uuid.NAMESPACE_DNS, f'{kwargs["channel_id"]}:{kwargs["thread_ts"]}'))
    response = await langgraph_client.runs.wait(
        thread_id=thread_id,
        assistant_id=configuration.LANGGRAPH_ASSISTANT_ID,
        multitask_strategy="interrupt",
        if_not_exists="create",
        on_disconnect="cancel",
        metadata={
            "bot_user_id": kwargs["bot_user_id"],
            "user_id": kwargs["user_id"],
            "channel_id": kwargs["channel_id"],
            "thread_ts": kwargs["thread_ts"],
        },
        config={
            "configurable": {
                "user_id": kwargs["user_id"]
            }
        },
        input={
            "messages": [
                {
                    "role": "user",
                    "content": kwargs["message"],
                }
            ]
        }
    )
    return response