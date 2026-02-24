import os
from langchain_openai import ChatOpenAI

class LLM:
    def __init__(self):
        self.model= ChatOpenAI(
            model="gpt-4o-mini",
            temperature=0
        )

    def generate(self, prompt):
        response= self.model.invoke(prompt)
        return response.content