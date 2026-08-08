import json

from app.prompts.entity_prompt import ENTITY_EXTRACTION_PROMPT


class EntityExtractor:

    def __init__(self, llm):
        self.llm = llm

    def extract(self, text):

        prompt = ENTITY_EXTRACTION_PROMPT.format(text=text)

        response = self.llm.invoke(prompt)

        content = response.content.strip()

        print("\n========== RAW RESPONSE ==========\n")
        print(content)

        # Remove markdown code fences
        if content.startswith("```json"):
            content = content.replace("```json", "", 1)

        if content.startswith("```"):
            content = content.replace("```", "", 1)

        if content.endswith("```"):
            content = content[:-3]

        content = content.strip()

        print("\n========== CLEANED JSON ==========\n")
        print(content)

        return json.loads(content)