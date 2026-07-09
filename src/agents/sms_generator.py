from src.services.llm import get_llm


class SMSGenerator:

    def __init__(self):
        self.llm = get_llm()

    def generate(self, state):

        response = self.llm.invoke(state["prompt"])

        state["generated_sms"] = response.content

        return state