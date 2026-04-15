"""
世界观构建器 - 调用 MiniMax API 生成世界背景设定
World Builder - Generate world background settings using MiniMax API
"""

from typing import Optional, Dict
from ..llm_config.config_manager import LLMConfigManager
from ..storage.file_manager import FileManager
from ..llm_api.client import MiniMaxClient, api_config_manager
from ..llm_api.prompts import PromptTemplates


class WorldBuilder:
    """世界观构建器"""

    def __init__(
        self,
        config_manager: Optional[LLMConfigManager] = None,
        file_manager: Optional[FileManager] = None,
        minimax_client: Optional[MiniMaxClient] = None
    ):
        """
        初始化世界观构建器

        Args:
            config_manager: LLM配置管理器
            file_manager: 文件管理器
            minimax_client: MiniMax API 客户端
        """
        self.config_manager = config_manager or LLMConfigManager()
        self.file_manager = file_manager or FileManager()
        self.minimax_client = minimax_client or MiniMaxClient(api_config_manager.config)
        self.prompt_templates = PromptTemplates()

    async def build_world(
        self,
        book_name: str,
        genre: Optional[str] = None,
        theme: Optional[str] = None
    ) -> str:
        """
        构建世界观设定

        Args:
            book_name: 书籍名称
            genre: 题材类型（可选）
            theme: 主题或核心概念（可选）

        Returns:
            str: 生成的世界设定
        """
        # 获取当前 LLM 参数
        api_params = self.config_manager.get_api_params()

        output = f"【世界观构建 - {book_name}】\n\n"
        output += f"当前参数：temperature={api_params['temperature']}, top_p={api_params['top_p']}\n\n"

        # 检查 API 配置
        if not api_config_manager.config.is_configured():
            output += "⚠️ API 未配置，请提供更多信息来构建世界观：\n"
            output += self._get_info_request_message()
            return output

        # 构建 prompt
        system_prompt, user_prompt = self.prompt_templates.get_world_building_prompt(
            book_name=book_name,
            genre=genre,
            theme=theme,
        )

        # 调用 API
        output += "正在调用 MiniMax API 构建世界观...\n\n"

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
                output += "请提供更多信息来构建世界观：\n"
                output += self._get_info_request_message()

        except Exception as e:
            output += f"⚠️ 发生错误：{str(e)}\n\n"
            output += "请提供更多信息来构建世界观：\n"
            output += self._get_info_request_message()

        return output

    def _get_info_request_message(self) -> str:
        """获取信息请求消息"""
        return """
请提供以下信息来帮助我构建世界观：

1. **基本信息**：
   - 地形（山川河流平原等）
   - 气候（季节、温度带等）
   - 地理位置

2. **核心设定**：
   - 世界驱动力（修仙、文明进化、魔法潮汐等）
   - 世界核心规则（等级体系、力量来源等）
   - 世界禁忌

3. **社会结构**：
   - 阶层分布
   - 势力划分
   - 主要组织
"""

    async def save_world_setting(self, book_name: str, world_data: Dict) -> str:
        """
        保存世界观设定

        Args:
            book_name: 书籍名称
            world_data: 世界设定数据

        Returns:
            str: 保存结果
        """
        # 生成世界观设定 Markdown
        md_content = self._generate_world_markdown(book_name, world_data)

        # 保存到文件
        file_path = self.file_manager.save_markdown(
            "world_setting.md",
            md_content,
            book_name
        )

        return f"世界观设定已保存到：{file_path}\n\n{md_content}"

    def _generate_world_markdown(self, book_name: str, data: Dict) -> str:
        """
        生成世界观设定的 Markdown 格式

        Args:
            book_name: 书籍名称
            data: 世界设定数据

        Returns:
            str: Markdown 格式的世界设定
        """
        md = f"# 世界观设定 - {book_name}\n\n"

        # 基本信息
        md += "## 基本信息\n"
        md += f"- **地形**：[{data.get('terrain', '待填充')}]\n"
        md += f"- **气候**：[{data.get('climate', '待填充')}]\n"
        md += f"- **地理位置**：[{data.get('geography', '待填充')}]\n\n"

        # 核心设定
        md += "## 核心设定\n"
        md += f"- **世界驱动力**：[{data.get('driving_force', '待填充')}]\n"
        md += f"- **核心规则**：[{data.get('core_rules', '待填充')}]\n"
        md += f"- **力量体系**：[{data.get('power_system', '待填充')}]\n"
        md += f"- **等级体系**：[{data.get('level_system', '待填充')}]\n\n"

        # 世界禁忌
        md += "## 世界禁忌\n"
        md += f"[{data.get('taboos', '待填充')}]\n\n"

        # 社会结构
        md += "## 社会结构\n"
        md += f"- **阶层分布**：[{data.get('social_class', '待填充')}]\n"
        md += f"- **势力划分**：[{data.get('factions', '待填充')}]\n"
        md += f"- **主要组织**：[{data.get('organizations', '待填充')}]\n\n"

        return md

    def load_world_setting(self, book_name: str) -> Optional[str]:
        """
        加载世界观设定

        Args:
            book_name: 书籍名称

        Returns:
            Optional[str]: 世界设定内容，如果不存在返回 None
        """
        file_path = self.file_manager.get_world_setting_path(book_name)
        return self.file_manager.load_markdown(str(file_path))


# 全局实例
world_builder = WorldBuilder()
