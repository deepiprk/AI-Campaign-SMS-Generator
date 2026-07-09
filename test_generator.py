from src.agents.prompt_builder import PromptBuilder
from src.agents.sms_generator import SMSGenerator

state = {
    "product": "Card Collections",
    "persona": "Salaried Professional",
    "tone": "Soft Reminder",
    "campaign": "Payment Due Today",
    "objective": "Encourage payment",
    "reference_sms": ""
}

print("Initial State:")
print(state)

builder = PromptBuilder()
generator = SMSGenerator()

state = builder.build_prompt(state)

print("\nPrompt Generated:")
print(state["prompt"])

state = generator.generate(state)

print("\nGenerated SMS:")
print(state["generated_sms"])