from src.prompts.card_prompt import SYSTEM_PROMPT
from src.services.reference_loader import load_card_references


class PromptBuilder:
    """
    Responsible for constructing prompts
    for the SMS Generator Agent.
    """

    def build_prompt(self, state):

        reference_templates = load_card_references()

        prompt = f"""
{SYSTEM_PROMPT}

=========================
REFERENCE SMS TEMPLATES
=========================

{reference_templates}

=========================
CAMPAIGN DETAILS
=========================

Product:
{state['product']}

Customer Persona:
{state['persona']}

Campaign Type:
{state['campaign']}

Tone:
{state['tone']}

Business Objective:
{state['objective']}

=========================
TASK
=========================

Generate 3 completely NEW SMS templates for the above campaign.

Do NOT copy any reference template.

Use the reference templates only to understand:
- Writing style
- Tone
- Sentence structure
- Call-to-action style

=========================
RULES
=========================

1. Generate exactly 3 SMS.
2. Each SMS must be unique.
3. Maximum generated text should be 100 characters.
4. Total SMS including placeholders should not exceed 160 characters.
5. Preserve all placeholders exactly as:
   {{#var#}}
6. Never replace placeholders with actual values.
7. Include a clear payment call-to-action.
8. Use professional banking language.
9. Avoid threatening or abusive wording.
10. Do not repeat sentences from the reference templates.
11. Return only the 3 SMS templates without any explanation.

"""

        state["prompt"] = prompt

        return state