import json

from app.prompts.query_prompt import QUERY_ENTITY_PROMPT


class QueryEntityExtractor:

    def __init__(self, llm):

        self.llm = llm

    def extract(self, question):

        prompt = QUERY_ENTITY_PROMPT.format(
            question=question
        )

        response = self.llm.invoke(prompt)

        content = response.content.strip()

        # Remove markdown
        if content.startswith("```json"):
            content = content.replace("```json", "", 1)

        if content.startswith("```"):
            content = content.replace("```", "", 1)

        if content.endswith("```"):
            content = content[:-3]

        content = content.strip()

        return json.loads(content)