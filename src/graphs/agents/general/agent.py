from langchain_anthropic import ChatAnthropic
from langgraph.prebuilt import create_react_agent
from langmem import create_manage_memory_tool, create_search_memory_tool

model = ChatAnthropic(model_name="claude-sonnet-4-20250514")

agent = create_react_agent(
    name="general_agent",
    model=model,
    tools=[
        create_manage_memory_tool(("memories", "{user_id}")),
        create_search_memory_tool(("memories", "{user_id}")),
    ],
)

