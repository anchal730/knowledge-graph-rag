from app.llm.llm import LLMService

llm = LLMService().get_llm()

response = llm.invoke("Say Hello")

print(response.content)