from pydantic import BaseModel
from typing import List

from langchain_core.messages import BaseMessage as LangGraphMessage

class LangGraphResponse(BaseModel):
    messages: List[LangGraphMessage]