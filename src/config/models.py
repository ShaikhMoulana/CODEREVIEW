"""
Models — Abstract LLM client and OpenAI implementation.
"""
from abc import ABC, abstractmethod
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage


class LLMClient(ABC):
    """Abstract base class for LLM clients."""

    @abstractmethod
    def chat(self, system_prompt: str, user_prompt: str) -> str:
        """Send a chat message and return the response text."""

    @abstractmethod
    def is_available(self) -> bool:
        """Check if the LLM service is reachable."""


class OpenAIClient(LLMClient):
    """OpenAI LLM client using LangChain's ChatOpenAI."""

    def __init__(self, api_key: str, model: str, temperature: float, max_tokens: int):
        self._llm = ChatOpenAI(
            api_key=api_key,
            model=model,
            temperature=temperature,
            max_tokens=max_tokens,
        )

    def chat(self, system_prompt: str, user_prompt: str) -> str:
        """Send a chat message and return the response as a string."""
        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=user_prompt),
        ]
        response = self._llm.invoke(messages)
        return response.content

    def is_available(self) -> bool:
        """Return True if the client is configured (API key present)."""
        return bool(self._llm.openai_api_key)


def get_llm_client() -> LLMClient:
    """Factory: return a configured LLM client from settings."""
    from src.config.settings import settings  # lazy import to avoid circular deps

    return OpenAIClient(
        api_key=settings.openai_api_key,
        model=settings.openai_model,
        temperature=settings.openai_temperature,
        max_tokens=settings.openai_max_tokens,
    )
