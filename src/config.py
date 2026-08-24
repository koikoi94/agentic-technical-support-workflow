import os

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

provider = os.getenv("LLM_PROVIDER", "openai")

if provider == "openai":
    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0,
    )
else:
    raise ValueError(f"Unsupported LLM provider: {provider}")