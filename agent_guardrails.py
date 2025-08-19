from pydantic import BaseModel
from agents import (
    Agent,
    GuardrailFunctionOutput,
    InputGuardrailTripwireTriggered,
    RunContextWrapper,
    Runner,
    TResponseInputItem,
    input_guardrail,
    output_guardrail,
    set_default_openai_key,
)


class HelpDeskOutput(BaseModel):
    is_help_desk_related: bool
    reasoning: str

class MessageOutput(BaseModel):
    message: str


guardrail_agent = Agent(
    name="Help Desk Related Guardrail check",
    instructions="Check if the user is asking about help desk related questions. These include questions about tickets, users, and comments.",
    output_type=HelpDeskOutput,
)

@input_guardrail
async def help_desk_guardrail_input(
    ctx: RunContextWrapper[None],
    agent: Agent,
    input: str | list[TResponseInputItem]
) -> GuardrailFunctionOutput:
    result = await Runner.run(guardrail_agent, input, context=ctx.context)

    return GuardrailFunctionOutput(
        output_info=result.final_output,
        tripwire_triggered = not result.final_output.is_help_desk_related
    )

@output_guardrail
async def help_desk_guardrail_output(
    ctx: RunContextWrapper,
    agent: Agent,
    output: MessageOutput | str
) -> GuardrailFunctionOutput:
    message = output.message if isinstance(output, MessageOutput) else output

    result = await Runner.run(guardrail_agent, message, context=ctx.context)

    return GuardrailFunctionOutput(
        output_info=result.final_output,
        tripwire_triggered = not result.final_output.is_help_desk_related
    )
