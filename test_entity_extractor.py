from app.llm.llm import LLMService
from app.graph.entity_extractor import EntityExtractor


llm = LLMService().get_llm()

extractor = EntityExtractor(llm)

text = """
Google acquired YouTube in 2006.

Larry Page founded Google.

Sundar Pichai is CEO of Google.
"""

result = extractor.extract(text)

print(result)