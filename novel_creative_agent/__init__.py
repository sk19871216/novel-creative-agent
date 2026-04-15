"""
小说创意助手 Agent
Novel Creative Assistant Agent
"""

from .storage.file_manager import FileManager
from .intent.recognizer import IntentRecognizer, IntentType
from .llm_config.config_manager import LLMConfigManager, LLMConfig
from .llm_api.client import MiniMaxClient
from .llm_api.config import APIConfig, api_config_manager
from .llm_api.prompts import PromptTemplates
from .main import NovelCreativeAgent

__version__ = "0.2.0"

__all__ = [
    "FileManager",
    "IntentRecognizer",
    "IntentType",
    "LLMConfigManager",
    "LLMConfig",
    "MiniMaxClient",
    "APIConfig",
    "api_config_manager",
    "PromptTemplates",
    "NovelCreativeAgent",
]
