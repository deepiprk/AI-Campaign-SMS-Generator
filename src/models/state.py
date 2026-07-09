from typing import TypedDict


class SMSState(TypedDict):
    product: str
    persona: str
    tone: str
    campaign: str
    objective: str
    reference_sms: str

    prompt: str

    generated_sms: str