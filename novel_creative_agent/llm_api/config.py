"""
API 配置管理 - 管理 MiniMax API 的配置信息
API Config Manager - Manage MiniMax API configuration
"""

import os
from typing import Optional
from dataclasses import dataclass


@dataclass
class APIConfig:
    """API 配置数据类"""

    base_url: str = "https://api.minimaxi.com/anthropic"
    model: str = "MiniMax-M2.7"
    max_tokens: int = 4096
    api_key: Optional[str] = None
    timeout: int = 60

    def __post_init__(self):
        """初始化后自动从环境变量加载 API key"""
        if self.api_key is None:
            self.api_key = os.environ.get("MINIMAX_start")

    def is_configured(self) -> bool:
        """检查 API 是否已配置"""
        return self.api_key is not None and len(self.api_key) > 0

    def validate(self) -> tuple[bool, str]:
        """
        验证配置是否有效

        Returns:
            tuple[bool, str]: (是否有效, 错误消息)
        """
        if not self.api_key:
            return False, "API 密钥未设置。请设置环境变量 MINIMAX_start"

        if not self.model:
            return False, "模型名称未设置"

        if self.max_tokens <= 0:
            return False, "max_tokens 必须大于 0"

        return True, "配置有效"

    def to_dict(self) -> dict:
        """转换为字典（不包含敏感信息）"""
        return {
            "base_url": self.base_url,
            "model": self.model,
            "max_tokens": self.max_tokens,
            "timeout": self.timeout,
            "has_api_key": self.is_configured(),
        }


class APIConfigManager:
    """API 配置管理器"""

    _instance: Optional['APIConfigManager'] = None
    _config: Optional[APIConfig] = None

    def __new__(cls):
        """单例模式"""
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        """初始化配置管理器"""
        if self._config is None:
            self._config = APIConfig()

    @property
    def config(self) -> APIConfig:
        """获取当前配置"""
        return self._config

    def update_api_key(self, api_key: str) -> None:
        """更新 API 密钥"""
        self._config.api_key = api_key

    def update_model(self, model: str) -> None:
        """更新模型名称"""
        self._config.model = model

    def update_max_tokens(self, max_tokens: int) -> None:
        """更新最大 token 数"""
        if max_tokens > 0:
            self._config.max_tokens = max_tokens

    def get_status(self) -> str:
        """
        获取配置状态

        Returns:
            str: 配置状态描述
        """
        status = "【MiniMax API 配置状态】\n"
        status += f"• Base URL: {self._config.base_url}\n"
        status += f"• Model: {self._config.model}\n"
        status += f"• Max Tokens: {self._config.max_tokens}\n"
        status += f"• API Key: {'已设置 ✓' if self._config.is_configured() else '未设置 ✗'}\n"

        is_valid, message = self._config.validate()
        status += f"• 状态: {message}\n"

        return status


# 全局实例
api_config_manager = APIConfigManager()
