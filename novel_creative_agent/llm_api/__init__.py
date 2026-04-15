"""
LLM API 模块 - MiniMax API 集成
LLM API Module - MiniMax API Integration
"""

from .config import APIConfig
from .client import MiniMaxClient
from .prompts import PromptTemplates

__all__ = [
    "APIConfig",
    "MiniMaxClient",
    "PromptTemplates",
]
