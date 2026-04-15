"""
LLM 参数配置管理器 - 管理 temperature 和 top_p 参数
LLM Config Manager - Manage temperature and top_p parameters
"""

from dataclasses import dataclass, asdict
from typing import Optional
from datetime import datetime
import json

from ..storage.file_manager import FileManager


@dataclass
class LLMConfig:
    """LLM 配置数据类"""
    temperature: float = 0.7
    top_p: float = 0.9
    mode: str = "general"
    last_updated: Optional[str] = None

    def __post_init__(self):
        """验证和限制参数范围"""
        self.temperature = self._clamp(self.temperature, 0.0, 1.0)
        self.top_p = self._clamp(self.top_p, 0.0, 1.0)

    @staticmethod
    def _clamp(value: float, min_val: float, max_val: float) -> float:
        """将值限制在指定范围内"""
        return max(min_val, min(max_val, value))

    def to_dict(self) -> dict:
        """转换为字典"""
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict) -> 'LLMConfig':
        """从字典创建实例"""
        if 'last_updated' not in data or data['last_updated'] is None:
            data['last_updated'] = datetime.now().isoformat()
        return cls(**data)


class LLMConfigManager:
    """LLM 配置管理器"""

    # 创意场景推荐参数
    MODE_RECOMMENDATIONS = {
        "点子发散": {
            "temperature": 0.9,
            "top_p": 0.9,
            "description": "高创意模式，最大化故事走向的多样性"
        },
        "路径规划": {
            "temperature": 0.8,
            "top_p": 0.85,
            "description": "平衡模式，在创意和逻辑之间取得平衡"
        },
        "角色设计": {
            "temperature": 0.7,
            "top_p": 0.8,
            "description": "稳定模式，产出独特但符合逻辑的角色"
        },
        "世界观构建": {
            "temperature": 0.6,
            "top_p": 0.75,
            "description": "严谨模式，产出自洽且逻辑严密的世界设定"
        }
    }

    # 参数效果描述
    TEMPERATURE_DESCRIPTIONS = {
        (0.0, 0.3): "保守模式 - 输出确定性高、聚焦性强",
        (0.3, 0.5): "适度模式 - 平衡创意和稳定性",
        (0.5, 0.7): "平衡模式 - 有一定的创意空间",
        (0.7, 0.85): "创意模式 - 较高的随机性和多样性",
        (0.85, 1.0): "高度创意模式 - 最大化创意输出"
    }

    TOP_P_DESCRIPTIONS = {
        (0.0, 0.5): "集中采样 - 只考虑高概率词汇",
        (0.5, 0.7): "适度采样 - 平衡词汇多样性",
        (0.7, 0.85): "多元采样 - 考虑更多词汇选择",
        (0.85, 1.0): "高度多元 - 最大化词汇变化"
    }

    def __init__(self, file_manager: Optional[FileManager] = None):
        """
        初始化 LLM 配置管理器

        Args:
            file_manager: 文件管理器实例，如果为 None 则使用默认实例
        """
        self.file_manager = file_manager or FileManager()
        self._config = LLMConfig()
        self.load_config()

    def load_config(self) -> LLMConfig:
        """从文件加载配置"""
        config_data = self.file_manager.load_json_config("llm_config")

        if config_data:
            self._config = LLMConfig.from_dict(config_data)
        else:
            # 使用默认配置
            self._config = LLMConfig()

        return self._config

    def save_config(self) -> None:
        """保存配置到文件"""
        self._config.last_updated = datetime.now().isoformat()
        config_data = self._config.to_dict()
        self.file_manager.save_json_config("llm_config", config_data)

    def get_config(self) -> LLMConfig:
        """获取当前配置"""
        return self._config

    @property
    def temperature(self) -> float:
        """获取当前 temperature 值"""
        return self._config.temperature

    @property
    def top_p(self) -> float:
        """获取当前 top_p 值"""
        return self._config.top_p

    @property
    def mode(self) -> str:
        """获取当前模式"""
        return self._config.mode

    def update_temperature(self, value: float) -> tuple[bool, str]:
        """
        更新 temperature 参数

        Args:
            value: 新的 temperature 值

        Returns:
            tuple[bool, str]: (是否成功, 消息)
        """
        old_value = self._config.temperature

        # 限制在有效范围内
        if value < 0.0 or value > 1.0:
            value = self._config._clamp(value, 0.0, 1.0)
            message = f"temperature 值已限制在有效范围 0.0-1.0 内（已从 {old_value} 调整为 {value}）"
            self._config.temperature = value
            return False, message

        self._config.temperature = value
        description = self._get_temperature_description(value)
        message = f"temperature 已设置为 {value}（{description}）"
        return True, message

    def update_top_p(self, value: float) -> tuple[bool, str]:
        """
        更新 top_p 参数

        Args:
            value: 新的 top_p 值

        Returns:
            tuple[bool, str]: (是否成功, 消息)
        """
        old_value = self._config.top_p

        # 限制在有效范围内
        if value < 0.0 or value > 1.0:
            value = self._config._clamp(value, 0.0, 1.0)
            message = f"top_p 值已限制在有效范围 0.0-1.0 内（已从 {old_value} 调整为 {value}）"
            self._config.top_p = value
            return False, message

        self._config.top_p = value
        description = self._get_top_p_description(value)
        message = f"top_p 已设置为 {value}（{description}）"
        return True, message

    def apply_mode(self, mode: str) -> tuple[bool, str]:
        """
        应用模式推荐参数

        Args:
            mode: 模式名称

        Returns:
            tuple[bool, str]: (是否成功, 消息)
        """
        if mode not in self.MODE_RECOMMENDATIONS:
            available_modes = ", ".join(self.MODE_RECOMMENDATIONS.keys())
            return False, f"未知模式。可用模式：{available_modes}"

        config = self.MODE_RECOMMENDATIONS[mode]
        self._config.temperature = config["temperature"]
        self._config.top_p = config["top_p"]
        self._config.mode = mode

        message = f"已切换到 {mode} 模式（temperature={config['temperature']}, top_p={config['top_p']}）\n"
        message += f"效果：{config['description']}"

        return True, message

    def _get_temperature_description(self, value: float) -> str:
        """获取 temperature 参数的效果描述"""
        for (min_val, max_val), description in self.TEMPERATURE_DESCRIPTIONS.items():
            if min_val <= value < max_val:
                return description
        return "未知效果"

    def _get_top_p_description(self, value: float) -> str:
        """获取 top_p 参数的效果描述"""
        for (min_val, max_val), description in self.TOP_P_DESCRIPTIONS.items():
            if min_val <= value < max_val:
                return description
        return "未知效果"

    def get_status(self) -> str:
        """
        获取当前配置状态

        Returns:
            str: 配置状态描述
        """
        temp_desc = self._get_temperature_description(self._config.temperature)
        top_p_desc = self._get_top_p_description(self._config.top_p)

        status = "【当前 LLM 参数配置】\n"
        status += f"• temperature: {self._config.temperature}\n"
        status += f"  {temp_desc}\n\n"
        status += f"• top_p: {self._config.top_p}\n"
        status += f"  {top_p_desc}\n\n"
        status += f"• 当前模式: {self._config.mode}\n"

        if self._config.last_updated:
            status += f"• 上次更新: {self._config.last_updated}"

        return status

    def get_mode_recommendations(self) -> str:
        """
        获取模式推荐参数表

        Returns:
            str: 模式推荐参数表
        """
        table = "【创意场景推荐参数】\n\n"
        table += "| 场景 | temperature | top_p | 效果 |\n"
        table += "|------|------------|-------|------|\n"

        for mode, config in self.MODE_RECOMMENDATIONS.items():
            table += f"| {mode} | {config['temperature']} | {config['top_p']} | {config['description']} |\n"

        return table

    def get_api_params(self) -> dict:
        """
        获取 API 调用所需的参数字典

        Returns:
            dict: 包含 temperature 和 top_p 的字典
        """
        return {
            "temperature": self._config.temperature,
            "top_p": self._config.top_p
        }


# 全局实例
llm_config_manager = LLMConfigManager()
