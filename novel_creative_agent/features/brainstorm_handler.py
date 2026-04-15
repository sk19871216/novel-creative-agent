"""
点子发散处理器 - 调用 brainstorm skill 和 MiniMax API 生成故事发展方向
Brainstorm Handler - Generate story development directions using brainstorm skill and MiniMax API
"""

from typing import Optional
from ..llm_config.config_manager import LLMConfigManager
from ..skills.skill_loader import SkillLoader
from ..llm_api.client import MiniMaxClient, api_config_manager
from ..llm_api.prompts import PromptTemplates


class BrainstormHandler:
    """点子发散处理器"""

    def __init__(
        self,
        config_manager: Optional[LLMConfigManager] = None,
        skill_loader: Optional[SkillLoader] = None,
        minimax_client: Optional[MiniMaxClient] = None
    ):
        """
        初始化点子发散处理器

        Args:
            config_manager: LLM配置管理器
            skill_loader: Skill加载器
            minimax_client: MiniMax API 客户端
        """
        self.config_manager = config_manager or LLMConfigManager()
        self.skill_loader = skill_loader or SkillLoader()
        self.minimax_client = minimax_client or MiniMaxClient(api_config_manager.config)
        self.prompt_templates = PromptTemplates()
        self.brainstorm_skill = None

    def _load_brainstorm_skill(self) -> bool:
        """
        加载 brainstorm skill

        Returns:
            bool: 是否加载成功
        """
        self.brainstorm_skill = self.skill_loader.get_brainstorm_skill()
        return self.brainstorm_skill is not None

    async def generate_directions(
        self,
        idea: str,
        num_directions: int = 5
    ) -> str:
        """
        基于初始点子生成多个故事发展方向

        Args:
            idea: 用户的初始点子
            num_directions: 生成的方向数量，默认5个

        Returns:
            str: 生成的故事发展方向列表
        """
        # 获取当前 LLM 参数
        api_params = self.config_manager.get_api_params()

        # 加载 brainstorm skill
        if not self.brainstorm_skill:
            self._load_brainstorm_skill()

        output = f"【故事发展方向 - 基于您的点子】\n\n"
        output += f"初始点子：{idea}\n\n"
        output += f"当前参数：temperature={api_params['temperature']}, top_p={api_params['top_p']}\n\n"

        # 检查 API 配置
        if not api_config_manager.config.is_configured():
            output += "⚠️ API 未配置，将使用默认方法生成方向\n\n"
            output += self._generate_directions_placeholder(idea, num_directions)
            return output

        # 构建 prompt
        system_prompt, user_prompt = self.prompt_templates.get_brainstorm_prompt(
            idea=idea,
            num_directions=num_directions,
        )

        # 调用 API
        output += "正在调用 MiniMax API 生成创意方向...\n"
        output += "使用 SCAMPER 等强制联想技巧生成多个故事走向：\n\n"

        try:
            response = self.minimax_client.create_message(
                system=system_prompt,
                user_message=user_prompt,
                temperature=api_params['temperature'],
                top_p=api_params['top_p'],
            )

            if response.is_success:
                output += response.text
                if response.thinking:
                    output += f"\n\n---\n**思考过程**：\n{response.thinking[:500]}..."
            else:
                output += f"⚠️ API 调用失败：{response.error}\n\n"
                output += "将使用默认方法生成方向：\n\n"
                output += self._generate_directions_placeholder(idea, num_directions)

        except Exception as e:
            output += f"⚠️ 发生错误：{str(e)}\n\n"
            output += "将使用默认方法生成方向：\n\n"
            output += self._generate_directions_placeholder(idea, num_directions)

        return output

    def _generate_directions_placeholder(
        self,
        idea: str,
        num_directions: int
    ) -> str:
        """
        生成方向的占位符实现（当 API 不可用时）

        Args:
            idea: 用户的初始点子
            num_directions: 生成的方向数量

        Returns:
            str: 生成的方向列表
        """
        directions = [
            {
                "name": "刺客成长线",
                "core": "主角利用影子能力成为世界第一刺客",
                "conflict": "黑暗中的生存法则与刺客信条",
                "highlight": "影子刺客的暗杀艺术",
                "genre": "玄幻/黑暗"
            },
            {
                "name": "灵异复苏线",
                "core": "影子连接灵异世界，引发灵异复苏",
                "conflict": "现实与灵异的边界模糊",
                "highlight": "影子中的古老存在觉醒",
                "genre": "灵异/悬疑"
            },
            {
                "name": "影子军团线",
                "core": "主角建立影子军团征战天下",
                "conflict": "军团管理与个人成长的平衡",
                "highlight": "万影归宗的霸气",
                "genre": "玄幻/战争"
            },
            {
                "name": "现实交织线",
                "core": "影子与现实相互影响的双线叙事",
                "conflict": "两个世界的抉择",
                "highlight": "影子中的另一个自己",
                "genre": "都市/奇幻"
            },
            {
                "name": "影之法则线",
                "core": "探索影子能力的本质和法则",
                "conflict": "法则与自由的对抗",
                "highlight": "影之法则的终极奥义",
                "genre": "玄幻/哲学"
            }
        ]

        output = ""
        for i, direction in enumerate(directions[:num_directions], 1):
            output += f"## 走向 {i}：{direction['name']}\n"
            output += f"**核心设定**：{direction['core']}\n"
            output += f"**主要冲突**：{direction['conflict']}\n"
            output += f"**潜在亮点**：{direction['highlight']}\n"
            output += f"**适合题材**：{direction['genre']}\n\n"

        output += "---\n"
        output += "请告诉我您更倾向于哪个走向，我可以为您进一步细化。"

        return output

    async def refine_direction(
        self,
        direction: str,
        user_feedback: Optional[str] = None
    ) -> str:
        """
        细化指定的故事发展方向

        Args:
            direction: 已选择的故事方向
            user_feedback: 用户反馈或补充信息

        Returns:
            str: 细化后的方向描述
        """
        # 获取当前 LLM 参数
        api_params = self.config_manager.get_api_params()

        output = f"【方向细化】\n\n"
        output += f"已选方向：{direction}\n\n"

        if user_feedback:
            output += f"您的补充：{user_feedback}\n\n"

        output += f"当前参数：temperature={api_params['temperature']}, top_p={api_params['top_p']}\n\n"

        # 检查 API 配置
        if not api_config_manager.config.is_configured():
            output += "⚠️ API 未配置，将使用默认方法细化方向\n\n"
            output += self._refine_direction_placeholder(direction, user_feedback)
            return output

        # 构建 prompt
        system_prompt, user_prompt = self.prompt_templates.get_direction_refine_prompt(
            direction=direction,
            feedback=user_feedback,
        )

        # 调用 API
        output += "正在调用 MiniMax API 细化故事方向...\n\n"
        output += "使用 SCAMPER、反向思维等技巧进行深度发散：\n\n"

        try:
            response = self.minimax_client.create_message(
                system=system_prompt,
                user_message=user_prompt,
                temperature=api_params['temperature'],
                top_p=api_params['top_p'],
            )

            if response.is_success:
                output += response.text
                if response.thinking:
                    output += f"\n\n---\n**思考过程**：\n{response.thinking[:500]}..."
            else:
                output += f"⚠️ API 调用失败：{response.error}\n\n"
                output += "将使用默认方法细化方向：\n\n"
                output += self._refine_direction_placeholder(direction, user_feedback)

        except Exception as e:
            output += f"⚠️ 发生错误：{str(e)}\n\n"
            output += "将使用默认方法细化方向：\n\n"
            output += self._refine_direction_placeholder(direction, user_feedback)

        return output

    def _refine_direction_placeholder(
        self,
        direction: str,
        user_feedback: Optional[str]
    ) -> str:
        """
        细化方向的占位符实现（当 API 不可用时）

        Args:
            direction: 已选择的故事方向
            user_feedback: 用户反馈

        Returns:
            str: 细化后的方向描述
        """
        output = "### 细化的关键元素\n\n"

        output += "**1. 开局设计**\n"
        output += "- 能力觉醒的契机和场景\n"
        output += "- 初始能力范围和限制\n"
        output += "- 早期冲突的引入方式\n\n"

        output += "**2. 成长路径**\n"
        output += "- 能力进阶的关键节点\n"
        output += "- 成长过程中遇到的挑战\n"
        output += "- 能力进化的方向和可能\n\n"

        output += "**3. 核心冲突**\n"
        output += "- 主要矛盾和对抗势力\n"
        output += "- 内心挣扎和道德困境\n"
        output += "- 社会关系和情感纠葛\n\n"

        output += "**4. 世界观融合**\n"
        output += "- 与其他元素的结合点\n"
        output += "- 独特的世界规则和法则\n"
        output += "- 故事发生的地理和社会背景\n\n"

        output += "---\n"
        output += "您想深入了解哪个方面？或者告诉我您想要的风格，我可以进一步调整。"

        return output


# 全局实例
brainstorm_handler = BrainstormHandler()
