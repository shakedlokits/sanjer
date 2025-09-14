import os
from dotenv import load_dotenv
from pydantic import BaseModel

load_dotenv()

class Configuration(BaseModel):
    SLACK_SIGNING_SECRET: str
    SLACK_BOT_TOKEN: str
    ANTHROPIC_API_KEY: str
    LANGGRAPH_ASSISTANT_ID: str = "chat"
    LANGSMITH_PROJECT: str = None
    LANGSMITH_API_KEY: str = None
    LANGGRAPH_CONFIG: str = None
    MONGO_URI: str

configuration = Configuration(**os.environ)