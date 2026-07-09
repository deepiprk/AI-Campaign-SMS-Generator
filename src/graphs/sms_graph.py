from langgraph.graph import StateGraph, END

from src.models.state import SMSState
from src.agents.prompt_builder import PromptBuilder
from src.agents.sms_generator import SMSGenerator


builder = PromptBuilder()
generator = SMSGenerator()


def prompt_node(state):
    return builder.build_prompt(state)


def generator_node(state):
    return generator.generate(state)


workflow = StateGraph(SMSState)

workflow.add_node("Prompt Builder", prompt_node)
workflow.add_node("SMS Generator", generator_node)

workflow.set_entry_point("Prompt Builder")

workflow.add_edge("Prompt Builder", "SMS Generator")
workflow.add_edge("SMS Generator", END)

graph = workflow.compile()