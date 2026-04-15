"""
MiniMax API 客户端 - 封装 API 调用
MiniMax API Client - Wrapper for API calls
"""

import anthropic
from typing import Optional, Dict, Any, List
from dataclasses import dataclass

from .config import APIConfig, api_config_manager


@dataclass
class MessageBlock:
    """消息块"""
    type: str
    text: Optional[str] = None
    thinking: Optional[str] = None


@dataclass
class APIResponse:
    """API 响应"""
    thinking: str
    text: str
    model: str
    usage: Dict[str, Any]
    error: Optional[str] = None

    @property
    def is_success(self) -> bool:
        """是否成功"""
        return self.error is None


class MiniMaxClient:
    """MiniMax API 客户端"""

    def __init__(self, config: Optional[APIConfig] = None):
        """
        初始化 API 客户端

        Args:
            config: API 配置，如果为 None 则使用全局配置
        """
        self.config = config or api_config_manager.config
        self._client: Optional[anthropic.Anthropic] = None

    def _get_client(self) -> anthropic.Anthropic:
        """
        获取或创建 API 客户端

        Returns:
            anthropic.Anthropic: API 客户端实例
        """
        if self._client is None:
            if not self.config.is_configured():
                raise ValueError("API 密钥未配置。请设置环境变量 MINIMAX_start")

            self._client = anthropic.Anthropic(
                base_url=self.config.base_url,
                api_key=self.config.api_key,
                timeout=self.config.timeout,
            )

        return self._client

    def create_message(
        self,
        system: str,
        user_message: str,
        temperature: float = 0.7,
        top_p: Optional[float] = None,
        max_tokens: Optional[int] = None,
    ) -> APIResponse:
        """
        创建消息（调用 API）

        Args:
            system: 系统提示词
            user_message: 用户消息
            temperature: 温度参数（0.0-1.0）
            top_p: 核采样参数（0.0-1.0），可选
            max_tokens: 最大 token 数，可选

        Returns:
            APIResponse: API 响应
        """
        # 验证配置
        is_valid, message = self.config.validate()
        if not is_valid:
            return APIResponse(
                thinking="",
                text="",
                model=self.config.model,
                usage={},
                error=message
            )

        # 限制参数范围
        temperature = max(0.0, min(1.0, temperature))
        if top_p is not None:
            top_p = max(0.0, min(1.0, top_p))
        if max_tokens is None:
            max_tokens = self.config.max_tokens

        try:
            client = self._get_client()

            # 构建消息
            messages = [
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text",
                            "text": user_message
                        }
                    ]
                }
            ]

            # 构建请求参数
            request_kwargs = {
                "model": self.config.model,
                "max_tokens": max_tokens,
                "system": system,
                "messages": messages,
                "temperature": temperature,
            }

            # 如果提供了 top_p，则添加到请求中
            if top_p is not None:
                request_kwargs["top_p"] = top_p

            # 调用 API
            response = client.messages.create(**request_kwargs)

            # 解析响应
            thinking_content = ""
            text_content = ""

            for block in response.content:
                if hasattr(block, 'type'):
                    if block.type == "thinking":
                        thinking_content = block.thinking or ""
                    elif block.type == "text":
                        text_content = block.text or ""

            return APIResponse(
                thinking=thinking_content,
                text=text_content,
                model=response.model,
                usage={
                    "input_tokens": response.usage.input_tokens if hasattr(response.usage, 'input_tokens') else 0,
                    "output_tokens": response.usage.output_tokens if hasattr(response.usage, 'output_tokens') else 0,
                }
            )

        except Exception as e:
            return APIResponse(
                thinking="",
                text="",
                model=self.config.model,
                usage={},
                error=str(e)
            )

    def create_messages_stream(
        self,
        system: str,
        user_message: str,
        temperature: float = 0.7,
        top_p: Optional[float] = None,
        max_tokens: Optional[int] = None,
    ):
        """
        创建流式消息（调用 API，流式返回）

        Args:
            system: 系统提示词
            user_message: 用户消息
            temperature: 温度参数（0.0-1.0）
            top_p: 核采样参数（0.0-1.0），可选
            max_tokens: 最大 token 数，可选

        Yields:
            str: 生成的文本片段
        """
        # 验证配置
        is_valid, message = self.config.validate()
        if not is_valid:
            yield f"[错误] {message}"
            return

        # 限制参数范围
        temperature = max(0.0, min(1.0, temperature))
        if top_p is not None:
            top_p = max(0.0, min(1.0, top_p))
        if max_tokens is None:
            max_tokens = self.config.max_tokens

        try:
            client = self._get_client()

            # 构建消息
            messages = [
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text",
                            "text": user_message
                        }
                    ]
                }
            ]

            # 构建请求参数
            request_kwargs = {
                "model": self.config.model,
                "max_tokens": max_tokens,
                "system": system,
                "messages": messages,
                "temperature": temperature,
            }

            # 如果提供了 top_p，则添加到请求中
            if top_p is not None:
                request_kwargs["top_p"] = top_p

            # 调用 API（流式）
            with client.messages.stream(**request_kwargs) as stream:
                for text in stream.text_stream:
                    yield text

        except Exception as e:
            yield f"[错误] {str(e)}"

    def test_connection(self) -> tuple[bool, str]:
        """
        测试 API 连接

        Returns:
            tuple[bool, str]: (是否成功, 消息)
        """
        try:
            response = self.create_message(
                system="你是一个测试助手。",
                user_message="请回复 '连接成功'",
                temperature=0.5,
                max_tokens=100,
            )

            if response.is_success:
                return True, f"连接成功！模型: {response.model}"
            else:
                return False, f"连接失败: {response.error}"

        except Exception as e:
            return False, f"连接异常: {str(e)}"


# 全局实例
minimax_client = MiniMaxClient()
