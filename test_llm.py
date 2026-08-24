from src.config import llm

response = llm.invoke(
    "You are a technical support engineer. "
    "Explain HTTP status code 429 in one short sentence."
)

print(response.content)