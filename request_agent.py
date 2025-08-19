from agents import Agent, Runner, set_default_openai_key
from agent_tools import list_users_tool, list_tickets_tool, list_comments_tool
from agent_instructions import general_agent_instructions
from agent_guardrails import help_desk_guardrail_input, help_desk_guardrail_output

request_agent = Agent(
    name="Request Agent",
    tools=[list_users_tool, list_tickets_tool, list_comments_tool],
    instructions= general_agent_instructions,
    output_guardrails=[help_desk_guardrail_output],
    input_guardrails=[help_desk_guardrail_input],
)
