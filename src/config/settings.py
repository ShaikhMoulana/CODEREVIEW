"""
Settings — Load .env and expose validated configuration via Pydantic Settings.
"""
from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field, field_validator


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=str(Path(__file__).resolve().parents[2] / ".env"),
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # OpenAI
    openai_api_key: str = Field(..., description="OpenAI API key")
    openai_model: str = Field(default="gpt-4", description="Model name")
    openai_temperature: float = Field(default=0.3, ge=0.0, le=2.0)
    openai_max_tokens: int = Field(default=2000, gt=0)

    # LangChain
    langchain_tracing_v2: bool = Field(default=False)
    langchain_api_key: str = Field(default="", description="LangSmith API key (optional)")

    # Analyzer
    analysis_depth: str = Field(default="high", pattern="^(high|medium|low)$")
    include_test_generation: bool = Field(default=True)
    max_issues_per_file: int = Field(default=20, gt=0)

    # Vector Store
    chroma_persist_dir: str = Field(default="./chroma_db")
    chroma_collection_name: str = Field(default="code_patterns")

    # Logging
    log_level: str = Field(default="INFO")
    log_file: str = Field(default="analyzer.log")

    # Project
    project_name: str = Field(default="python-code-quality-analyzer")
    version: str = Field(default="1.0.0")

    @field_validator("openai_api_key")
    @classmethod
    def validate_api_key(cls, v: str) -> str:
        if not v or v.startswith("sk-xxx") or v == "sk-your-api-key-here":
            raise ValueError(
                "OPENAI_API_KEY is not set or is still a placeholder. "
                "Please add your real key to .env"
            )
        return v


# Singleton — import `settings` everywhere
# Gracefully fail if .env is missing or OPENAI_API_KEY is not set,
# so tests and offline use don't crash on import.
try:
    settings = Settings()
except Exception as _settings_error:  # noqa: BLE001
    settings = None  # type: ignore[assignment]
    import warnings
    warnings.warn(
        f"Settings could not be loaded: {_settings_error}. "
        "Ensure OPENAI_API_KEY is set in your .env file before using LLM features.",
        stacklevel=1,
    )
