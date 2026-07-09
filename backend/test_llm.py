from services.llm_service import LLMService

llm = LLMService()

response = llm.generate(
    "Reply with only one word: SUCCESS"
)

print(response)
