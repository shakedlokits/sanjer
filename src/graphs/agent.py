from langgraph_supervisor import create_supervisor, create_forward_message_tool
from langchain_anthropic import ChatAnthropic
from graphs.agents import endpoint_path_merge_agent, malicious_endpoint_finder_agent, general_agent

model = ChatAnthropic(model="claude-3-7-sonnet-20250219")

agent = create_supervisor(
    model=model,
    agents=[endpoint_path_merge_agent, malicious_endpoint_finder_agent, general_agent],
    tools=[create_forward_message_tool()],
    prompt=(
        "Delegate to the correct agent. When the agent has the final answer, "
        "Call the `forward_message` tool to forward that agent’s last reply to the user verbatim."
        "If you’re unsure which agent to assign work to, assign it to the general agent."
    ),
    output_mode="last_message",
).compile()