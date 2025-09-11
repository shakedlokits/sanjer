from dotenv import dotenv_values
from pydantic import BaseModel

class Configuration(BaseModel):
    SLACK_SIGNING_SECRET: str
    SLACK_BOT_TOKEN: str
    ANTHROPIC_API_KEY: str
    LANGGRAPH_DEPLOYMENT_URL: str
    LANGGRAPH_ASSISTANT_ID: str = "chat"
    LANGSMITH_PROJECT: str
    LANGSMITH_API_KEY: str
    LANGGRAPH_CONFIG: str

configuration = Configuration(**dotenv_values())