from langgraph.prebuilt import create_react_agent
from langmem import create_manage_memory_tool, create_search_memory_tool


agent = create_react_agent(
    "anthropic:claude-3-7-sonnet-20250219",
    tools=[
        create_manage_memory_tool(("memories", "{user_id}")),
        create_search_memory_tool(("memories", "{user_id}")),
    ],
)
