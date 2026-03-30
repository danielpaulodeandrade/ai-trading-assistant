import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    API_NAME = "AI Trading Assistant"

    OLLAMA_BASE_URL = os.getenv(
        "OLLAMA_BASE_URL",
        "http://localhost:11434"
    )

    DEFAULT_MODEL = os.getenv(
        "DEFAULT_MODEL",
        "gemma3:12b"
    )