"""
意图识别器 - 识别用户输入的创作意图
Intent Recognizer - Recognize user's creative intent
"""

from enum import Enum
from typing import Optional
import re


class IntentType(Enum):
    """意图类型枚举"""
    IDEA_DIRECTION = "idea_direction"          # 点子发散 - 询问故事发展方向
    IMPLEMENTATION_PATH = "implementation"     # 创意实现 - 询问具体实现方式
    WORLD_BUILDING = "world_building"         # 世界观构建 - 询问背景设定
    CHARACTER_DESIGN = "character_design"      # 角色设计 - 询问角色设定
    MODE_SWITCH = "mode_switch"               # 模式切换 - 切换到其他功能
    PARAM_CONFIG = "param_config"             # 参数配置 - 设置temperature/top_p
    GENERAL = "general"                        # 一般对话 - 不属于特定功能


class IntentRecognizer:
    """意图识别器"""

    # 意图关键词映射
    INTENT_KEYWORDS = {
        IntentType.IDEA_DIRECTION: [
            "点子", "方向", "走向", "发展", "会变成什么",
            "可以怎么发展", "有什么方向", "会走向", "如何发展"
        ],
        IntentType.IMPLEMENTATION_PATH: [
            "怎么实现", "具体怎么写", "创意", "怎么救", "怎么写",
            "如何写", "怎么设计", "具体方案", "实现方式"
        ],
        IntentType.WORLD_BUILDING: [
            "世界观", "背景设定", "这个世界", "地形", "规则",
            "社会结构", "核心设定", "力量体系", "禁忌"
        ],
        IntentType.CHARACTER_DESIGN: [
            "角色", "人物", "主角", "设定", "人物设定",
            "角色设定", "设计角色", "主角是谁", "配角"
        ],
        IntentType.MODE_SWITCH: [
            "切换到", "进入", "好", "选第一个", "选第二个", "用这个",
            "开始做", "开始吧"
        ],
        IntentType.PARAM_CONFIG: [
            "temperature", "top_p", "参数", "设置", "调整",
            "配置", "当前参数", "保存配置", "加载配置"
        ]
    }

    # 参数配置相关模式
    PARAM_PATTERNS = {
        "set_temperature": r'temperature\s*=\s*([\d.]+)',
        "set_top_p": r'top[_]?p\s*=\s*([\d.]+)',
        "view_params": r'(当前参数|查看设置|查看配置)',
        "save_config": r'(保存配置|记住设置|保存设置)',
        "load_config": r'(加载配置|读取配置|恢复配置)',
        "mode_preset": r'(点子发散模式|角色设计模式|世界观构建模式|路径规划模式)'
    }

    def __init__(self):
        """初始化意图识别器"""
        self.last_intent = None

    def recognize_intent(self, user_input: str) -> IntentType:
        """
        识别用户意图

        Args:
            user_input: 用户输入文本

        Returns:
            IntentType: 识别的意图类型
        """
        user_input_lower = user_input.lower()

        # 首先检查参数配置相关输入
        if self._is_param_config_input(user_input):
            self.last_intent = IntentType.PARAM_CONFIG
            return IntentType.PARAM_CONFIG

        # 检查其他意图
        intent_scores = {}
        for intent_type, keywords in self.INTENT_KEYWORDS.items():
            if intent_type == IntentType.PARAM_CONFIG:
                continue

            score = 0
            for keyword in keywords:
                if keyword.lower() in user_input_lower:
                    score += 1

            if score > 0:
                intent_scores[intent_type] = score

        # 返回得分最高的意图
        if intent_scores:
            best_intent = max(intent_scores.items(), key=lambda x: x[1])[0]
            self.last_intent = best_intent
            return best_intent

        # 默认返回一般对话
        self.last_intent = IntentType.GENERAL
        return IntentType.GENERAL

    def _is_param_config_input(self, user_input: str) -> bool:
        """
        检查是否是参数配置相关的输入

        Args:
            user_input: 用户输入文本

        Returns:
            bool: 是否是参数配置输入
        """
        # 检查是否匹配参数配置模式
        for pattern_name, pattern in self.PARAM_PATTERNS.items():
            if re.search(pattern, user_input, re.IGNORECASE):
                return True

        # 检查关键词
        param_keywords = self.INTENT_KEYWORDS[IntentType.PARAM_CONFIG]
        user_input_lower = user_input.lower()

        for keyword in param_keywords:
            if keyword.lower() in user_input_lower:
                return True

        return False

    def extract_keywords(self, user_input: str) -> list[str]:
        """
        从用户输入中提取关键词

        Args:
            user_input: 用户输入文本

        Returns:
            list[str]: 提取的关键词列表
        """
        all_keywords = []
        for keywords in self.INTENT_KEYWORDS.values():
            all_keywords.extend(keywords)

        found_keywords = []
        user_input_lower = user_input.lower()

        for keyword in all_keywords:
            if keyword.lower() in user_input_lower:
                found_keywords.append(keyword)

        return found_keywords

    def extract_book_name(self, user_input: str) -> Optional[str]:
        """
        从用户输入中提取书名

        Args:
            user_input: 用户输入文本

        Returns:
            Optional[str]: 提取的书名，如果未找到返回 None
        """
        # 匹配模式：《书名》或 "书名"
        patterns = [
            r'《([^》]+)》',
            r'"([^"]+)"',
            r"'([^']+)'",
            r'书名[是为]*\s*"?([^"\s]+)"?',
            r'作品[是为]*\s*"?([^"\s]+)"?'
        ]

        for pattern in patterns:
            match = re.search(pattern, user_input)
            if match:
                return match.group(1).strip()

        return None

    def extract_parameter_value(self, user_input: str, param_name: str) -> Optional[float]:
        """
        从用户输入中提取参数值

        Args:
            user_input: 用户输入文本
            param_name: 参数名（temperature 或 top_p）

        Returns:
            Optional[float]: 参数值，如果未找到返回 None
        """
        pattern_key = f"set_{param_name}"
        if pattern_key in self.PARAM_PATTERNS:
            match = re.search(self.PARAM_PATTERNS[pattern_key], user_input, re.IGNORECASE)
            if match:
                try:
                    return float(match.group(1))
                except ValueError:
                    return None

        return None

    def detect_mode_switch(self, user_input: str) -> Optional[str]:
        """
        检测模式切换请求

        Args:
            user_input: 用户输入文本

        Returns:
            Optional[str]: 目标模式，如果未检测到返回 None
        """
        user_input_lower = user_input.lower()

        mode_mapping = {
            "点子发散": ["点子发散", "发散点子", "方向探索"],
            "创意实现": ["创意实现", "实现方案", "具体创意"],
            "角色设计": ["角色设计", "设计角色", "角色设定"],
            "世界观构建": ["世界观", "背景设定", "构建世界"]
        }

        for mode, keywords in mode_mapping.items():
            for keyword in keywords:
                if keyword in user_input_lower:
                    return mode

        # 检查是否包含"选第一个"、"用这个"等切换词
        switch_keywords = ["好", "行", "可以", "选第一个", "选第二个", "用这个", "这个方向"]
        for keyword in switch_keywords:
            if keyword in user_input_lower:
                return "switch_to_previous"

        return None

    def get_intent_description(self, intent_type: IntentType) -> str:
        """
        获取意图类型的描述

        Args:
            intent_type: 意图类型

        Returns:
            str: 意图描述
        """
        descriptions = {
            IntentType.IDEA_DIRECTION: "点子发散 - 探索故事的发展方向",
            IntentType.IMPLEMENTATION_PATH: "创意实现 - 寻找具体的实现方式",
            IntentType.WORLD_BUILDING: "世界观构建 - 完善故事的背景设定",
            IntentType.CHARACTER_DESIGN: "角色设计 - 设计角色的详细信息",
            IntentType.MODE_SWITCH: "模式切换 - 切换到其他功能模块",
            IntentType.PARAM_CONFIG: "参数配置 - 设置 LLM 参数",
            IntentType.GENERAL: "一般对话 - 常规问答或闲聊"
        }

        return descriptions.get(intent_type, "未知意图")


# 全局实例
intent_recognizer = IntentRecognizer()
