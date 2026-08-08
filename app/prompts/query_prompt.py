QUERY_ENTITY_PROMPT = """
You are an AI assistant.

Extract only the important entities from the user's question.

Return ONLY valid JSON.

Format

{{
    "entities":[
        ""
    ]
}}

Question

{question}
"""