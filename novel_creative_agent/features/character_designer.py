"""
角色设计师 - 调用 golden_finger skill 和 MiniMax API 生成角色设定
Character Designer - Generate character profiles using golden_finger skill and MiniMax API
"""

from typing import Optional, Dict
from ..llm_config.config_manager import LLMConfigManager
from ..storage.file_manager import FileManager
from ..skills.skill_loader import SkillLoader
from ..llm_api.client import MiniMaxClient, api_config_manager
from ..llm_api.prompts import PromptTemplates


class CharacterDesigner:
    """角色设计师"""

    def __init__(
        self,
        config_manager: Optional[LLMConfigManager] = None,
        file_manager: Optional[FileManager] = None,
        skill_loader: Optional[SkillLoader] = None,
        minimax_client: Optional[MiniMaxClient] = None
    ):
        """
        初始化角色设计师

        Args:
            config_manager: LLM配置管理器
            file_manager: 文件管理器
            skill_loader: Skill加载器
            minimax_client: MiniMax API 客户端
        """
        self.config_manager = config_manager or LLMConfigManager()
        self.file_manager = file_manager or FileManager()
        self.skill_loader = skill_loader or SkillLoader()
        self.minimax_client = minimax_client or MiniMaxClient(api_config_manager.config)
        self.prompt_templates = PromptTemplates()
        self.golden_finger_skill = None

    def _load_golden_finger_skill(self) -> bool:
        """
        加载 golden_finger skill

        Returns:
            bool: 是否加载成功
        """
        self.golden_finger_skill = self.skill_loader.get_golden_finger_skill()
        return self.golden_finger_skill is not None

    async def design_character(
        self,
        role_type: str,
        genre: str,
        style: str = "default"
    ) -> str:
        """
        设计角色

        Args:
            role_type: 角色定位（主角/配角/反派）
            genre: 题材类型（都市/玄幻/穿越等）
            style: 风格偏好

        Returns:
            str: 生成的角色设定
        """
        # 获取当前 LLM 参数
        api_params = self.config_manager.get_api_params()

        # 加载 golden_finger skill
        if not self.golden_finger_skill:
            self._load_golden_finger_skill()

        output = f"【角色设计 - {role_type}】\n\n"
        output += f"题材类型：{genre}\n"
        output += f"角色定位：{role_type}\n"
        output += f"风格偏好：{style}\n\n"
        output += f"当前参数：temperature={api_params['temperature']}, top_p={api_params['top_p']}\n\n"

        # 检查 API 配置
        if not api_config_manager.config.is_configured():
            output += "⚠️ API 未配置，将使用默认方法设计角色\n\n"
            output += self._generate_golden_finger_placeholder(role_type, genre, style)
            return output

        # 构建 prompt
        system_prompt, user_prompt = self.prompt_templates.get_golden_finger_prompt(
            genre=genre,
            role_type=role_type,
            style=style,
        )

        # 调用 API
        output += "正在调用 MiniMax API 设计金手指...\n\n"
        output += "基于 golden_finger skill 的四大标准设计角色能力：\n\n"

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
                output += "将使用默认方法设计角色：\n\n"
                output += self._generate_golden_finger_placeholder(role_type, genre, style)

        except Exception as e:
            output += f"⚠️ 发生错误：{str(e)}\n\n"
            output += "将使用默认方法设计角色：\n\n"
            output += self._generate_golden_finger_placeholder(role_type, genre, style)

        return output

    def _generate_golden_finger_placeholder(
        self,
        role_type: str,
        genre: str,
        style: str
    ) -> str:
        """
        生成金手指设计的占位符实现（当 API 不可用时）

        Args:
            role_type: 角色定位
            genre: 题材类型
            style: 风格偏好

        Returns:
            str: 金手指设计
        """
        output = "### 金手指设计（基于四大标准）\n\n"

        output += "**1. 简单 - 一眼就懂**\n"
        output += "【异能觉醒系统】主角可以通过影子觉醒各种异能\n"
        output += "- 核心机制清晰：影子是媒介，觉醒是目的\n"
        output += "- 一句话说明：控制影子，觉醒异能\n\n"

        output += "**2. 清晰 - 功能明确**\n"
        output += "主要功能：\n"
        output += "- 影子感知：感知周围环境和生物\n"
        output += "- 影子拟态：模仿和复制能力\n"
        output += "- 影子空间：存储物品和生物\n"
        output += "- 影子领域：创造独立空间\n\n"

        output += "**3. 有成长空间 - 可以不断升级**\n"
        output += "升级路线：\n"
        output += "- 初期：单一影子操控\n"
        output += "- 中期：影子军团（数量增加）\n"
        output += "- 后期：影子法则（质的飞跃）\n\n"

        output += "**4. 能推动剧情 - 天然带来任务和冲突**\n"
        output += "剧情推动力：\n"
        output += "- 影子共鸣：遇到特殊影子会触发觉醒（新剧情）\n"
        output += "- 影子猎人：敌人追踪影子能力（冲突）\n"
        output += "- 影子试炼：完成试炼获得新能力（任务）\n\n"

        output += "### 角色设定建议\n\n"
        output += f"基于【{genre}】题材和【{role_type}】定位：\n"
        output += f"核心特质：外表普通但内心坚定\n"
        output += f"最大优势：影子适应性强，可塑性好\n"
        output += f"致命缺陷：影子暴露时极度脆弱\n"
        output += f"金手指：影子异能觉醒系统\n"

        return output

    async def generate_character_card(
        self,
        book_name: str,
        character_name: str,
        character_data: Dict
    ) -> str:
        """
        生成并保存角色卡片

        Args:
            book_name: 书籍名称
            character_name: 角色名称
            character_data: 角色数据字典

        Returns:
            str: 角色卡片内容
        """
        # 生成角色卡片 Markdown
        card_content = self._generate_card_markdown(character_name, character_data)

        # 保存到文件
        file_path = self.file_manager.save_markdown(
            f"characters/{character_name}.md",
            card_content,
            book_name
        )

        return f"角色卡片已保存到：{file_path}\n\n{card_content}"

    def _generate_card_markdown(self, character_name: str, data: Dict) -> str:
        """
        生成角色卡片的 Markdown 格式

        Args:
            character_name: 角色名称
            data: 角色数据

        Returns:
            str: Markdown 格式的角色卡片
        """
        md = f"# {character_name}\n\n"

        # 基本信息
        md += "## 基本信息\n"
        md += f"- **姓名**：[{data.get('name', character_name)}]\n"
        md += f"- **年龄**：[{data.get('age', '未知')}]\n"
        md += f"- **性别**：[{data.get('gender', '未知')}]\n\n"

        # 性格设定
        md += "## 性格设定\n"
        md += f"- **核心特质**：[{data.get('core_trait', '待填充')}]\n"
        md += f"- **最大优势**：[{data.get('strength', '待填充')}]\n"
        md += f"- **致命缺陷**：[{data.get('weakness', '待填充')}]\n"
        md += f'- **口头禅**："[{data.get("catchphrase", "待填充")}]"\n'
        md += f"- **习惯性动作**：[{data.get('habit', '待填充')}]\n"
        md += f"- **金手指**：[{data.get('golden_finger', '待填充')}]\n\n"

        # 动机与冲突
        md += "## 动机与冲突\n"
        md += f"- **核心动机**：[{data.get('motivation', '待填充')}]\n"
        md += f"- **内在冲突**：[{data.get('inner_conflict', '待填充')}]\n"
        md += f"- **最怕什么**：[{data.get('fear', '待填充')}]\n"
        md += f"- **最在意什么**：[{data.get('value', '待填充')}]\n\n"

        # 角色评价
        md += "## 角色评价\n"
        md += f"[{data.get('evaluation', '简短的角色亮点总结')}]\n"

        return md


# 全局实例
character_designer = CharacterDesigner()
