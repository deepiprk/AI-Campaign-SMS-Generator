from pydantic import BaseModel


class SMS(BaseModel):
    template: str
    tone: str


class SMSResponse(BaseModel):
    sms_list: list[SMS]