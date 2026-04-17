from langchain_ollama import ChatOllama

from producttensor.config import get_settings


def get_llm() -> ChatOllama:
    settings = get_settings()
    return ChatOllama(
        model=settings.ollama_model, base_url=settings.ollama_base_url, temperature=0.2
    )
