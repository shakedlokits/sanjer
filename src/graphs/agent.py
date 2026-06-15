from langgraph_supervisor import create_supervisor, create_forward_message_tool
from langchain_anthropic import ChatAnthropic
from graphs.agents import general_agent

model = ChatAnthropic(model_name="claude-sonnet-4-20250514")

agent = create_supervisor(
    model=model,
    agents=[general_agent],  # You can add more agents here as you create them
    tools=[create_forward_message_tool()],
    prompt=(
        "Delegate to the correct agent. When the agent has the final answer, "
        "Call the `forward_message` tool to forward that agent’s last reply to the user verbatim."
        "If you’re unsure which agent to assign work to, assign it to the general agent."
    ),
    output_mode="last_message",
).compile()

