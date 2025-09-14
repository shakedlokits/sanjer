from langchain_anthropic import ChatAnthropic
from langgraph.prebuilt import create_react_agent

model = ChatAnthropic(model="claude-3-7-sonnet-20250219")

endpoint_path_merge_agent = create_react_agent(
    name="endpoint_path_merge_agent",
    model=model,
    prompt="You are a helpful agent in charge of merging endpoint paths.",
    tools=[],
)