"""
小说创意助手 Agent - 主入口
Novel Creative Assistant Agent - Main Entry Point
"""

import asyncio
from typing import Optional
from .intent.recognizer import IntentRecognizer, IntentType
from .llm_config.config_manager import LLMConfigManager
from .storage.file_manager import FileManager
from .features.brainstorm_handler import BrainstormHandler
from .features.character_designer import CharacterDesigner
from .features.world_builder import WorldBuilder


class NovelCreativeAgent:
    """小说创意助手 Agent"""

    def __init__(self):
        """初始化 Agent"""
        # 初始化各组件
        self.file_manager = FileManager()
        self.config_manager = LLMConfigManager(self.file_manager)
        self.intent_recognizer = IntentRecognizer()

        # 初始化功能处理器
        self.brainstorm_handler = BrainstormHandler(self.config_manager)
        self.character_designer = CharacterDesigner(
            self.config_manager,
            self.file_manager
        )
        self.world_builder = WorldBuilder(
            self.config_manager,
            self.file_manager
        )

        # 上下文状态
        self.current_book = None
        self.selected_direction = None
        self.conversation_history = []

        # 检查 API 配置
        self._check_api_config()

    def _check_api_config(self) -> None:
        """检查 API 配置状态"""
        if not self.config_manager.config.is_configured():
            print("\n⚠️  警告：MiniMax API 未配置")
            print("   请设置环境变量：$env:MINIMAX_start='your-api-key'")
            print("   或者功能将使用默认方法生成内容\n")

    async def handle_user_input(self, user_input: str) -> str:
        """
        处理用户输入

        Args:
            user_input: 用户输入文本

        Returns:
            str: Agent 响应
        """
        # 记录对话历史
        self.conversation_history.append({"role": "user", "content": user_input})

        # 识别意图
        intent = self.intent_recognizer.recognize_intent(user_input)

        # 根据意图处理
        response = await self._route_intent(intent, user_input)

        # 记录响应
        self.conversation_history.append({"role": "assistant", "content": response})

        return response

    async def _route_intent(self, intent: IntentType, user_input: str) -> str:
        """
        根据意图路由到相应的处理函数

        Args:
            intent: 识别的意图类型
            user_input: 用户输入

        Returns:
            str: 处理结果
        """
        # 首先处理参数配置相关输入
        if intent == IntentType.PARAM_CONFIG:
            return await self._handle_param_config(user_input)

        # 处理其他意图
        handlers = {
            IntentType.IDEA_DIRECTION: self._handle_idea_direction,
            IntentType.IMPLEMENTATION_PATH: self._handle_implementation,
            IntentType.WORLD_BUILDING: self._handle_world_building,
            IntentType.CHARACTER_DESIGN: self._handle_character_design,
            IntentType.MODE_SWITCH: self._handle_mode_switch,
            IntentType.GENERAL: self._handle_general,
        }

        handler = handlers.get(intent, self._handle_general)
        return await handler(user_input)

    async def _handle_param_config(self, user_input: str) -> str:
        """处理参数配置请求"""
        # 检查参数设置
        temp_value = self.intent_recognizer.extract_parameter_value(user_input, "temperature")
        top_p_value = self.intent_recognizer.extract_parameter_value(user_input, "top_p")

        # 检查模式预设
        mode_switch = self.intent_recognizer.detect_mode_switch(user_input)
        if mode_switch and mode_switch != "switch_to_previous":
            success, message = self.config_manager.apply_mode(mode_switch)
            if success:
                self.config_manager.save_config()
            return message

        # 处理参数设置
        if temp_value is not None:
            success, message = self.config_manager.update_temperature(temp_value)
            if success:
                self.config_manager.save_config()
            return message

        if top_p_value is not None:
            success, message = self.config_manager.update_top_p(top_p_value)
            if success:
                self.config_manager.save_config()
            return message

        # 检查其他配置操作
        user_input_lower = user_input.lower()

        if "当前参数" in user_input_lower or "查看设置" in user_input_lower:
            return self.config_manager.get_status()

        if "保存配置" in user_input_lower or "记住设置" in user_input_lower:
            self.config_manager.save_config()
            return "✓ 参数配置已保存，下次启动时自动加载"

        if "加载配置" in user_input_lower or "恢复配置" in user_input_lower:
            self.config_manager.load_config()
            return self.config_manager.get_status()

        if "模式推荐" in user_input_lower or "推荐参数" in user_input_lower:
            return self.config_manager.get_mode_recommendations()

        return "请提供有效的参数设置，如：\n" \
               "- 设置 temperature=0.9\n" \
               "- 设置 top_p=0.95\n" \
               "- 使用点子发散模式"

    async def _handle_idea_direction(self, user_input: str) -> str:
        """处理点子发散请求"""
        # 提取书名
        book_name = self.intent_recognizer.extract_book_name(user_input)
        if book_name:
            self.current_book = book_name
            self.file_manager.ensure_book_dir(book_name)

        # 调用点子发散处理器
        output = await self.brainstorm_handler.generate_directions(user_input)

        return output

    async def _handle_implementation(self, user_input: str) -> str:
        """处理创意实现请求"""
        output = await self.brainstorm_handler.refine_direction(
            self.selected_direction or "",
            user_input
        )
        return output

    async def _handle_world_building(self, user_input: str) -> str:
        """处理世界观构建请求"""
        # 提取书名
        book_name = self.intent_recognizer.extract_book_name(user_input)
        if book_name:
            self.current_book = book_name

        if self.current_book:
            output = await self.world_builder.build_world(self.current_book)
        else:
            output = "请提供书籍名称，如：《书名》或直接告诉我书名"

        return output

    async def _handle_character_design(self, user_input: str) -> str:
        """处理角色设计请求"""
        # 提取书名
        book_name = self.intent_recognizer.extract_book_name(user_input)
        if book_name:
            self.current_book = book_name

        if self.current_book:
            output = await self.character_designer.design_character(
                role_type="主角",
                genre="通用",
                style="default"
            )
        else:
            output = "请提供书籍名称，如：《书名》或直接告诉我书名"

        return output

    async def _handle_mode_switch(self, user_input: str) -> str:
        """处理模式切换"""
        mode = self.intent_recognizer.detect_mode_switch(user_input)

        if mode and mode != "switch_to_previous":
            success, message = self.config_manager.apply_mode(mode)
            if success:
                self.config_manager.save_config()
            return message

        return "请告诉我您想切换到哪个模式：\n" \
               "- 点子发散模式\n" \
               "- 角色设计模式\n" \
               "- 世界观构建模式"

    async def _handle_general(self, user_input: str) -> str:
        """处理一般对话"""
        return "我是小说创意助手，可以帮助您：\n\n" \
               "1. **点子发散** - 将简单点子发展成多个故事方向\n" \
               "2. **创意实现** - 为已确定的方向提供具体实现方案\n" \
               "3. **世界观构建** - 完善故事的背景设定\n" \
               "4. **角色设计** - 创建立体的角色档案\n\n" \
               "您还可以通过以下方式控制创意质量：\n" \
               "- 设置 temperature 和 top_p 参数\n" \
               "- 使用预设的创意模式\n\n" \
               "请告诉我您想做什么？"


async def main():
    """主函数 - 交互式对话"""
    agent = NovelCreativeAgent()

    print("=" * 60)
    print("小说创意助手 Agent")
    print("=" * 60)
    print("\n欢迎使用小说创意助手！我可以帮助您：")
    print("1. 点子发散 - 探索故事发展方向")
    print("2. 创意实现 - 寻找具体实现方案")
    print("3. 世界观构建 - 完善背景设定")
    print("4. 角色设计 - 创建角色档案")
    print("\n提示：您可以随时设置 temperature 和 top_p 参数来优化创意效果")
    print("输入 'quit' 或 'exit' 退出程序")
    print("=" * 60)

    while True:
        try:
            user_input = input("\n您: ").strip()

            if user_input.lower() in ['quit', 'exit', '退出']:
                print("\n感谢使用小说创意助手，再见！")
                break

            if not user_input:
                continue

            response = await agent.handle_user_input(user_input)
            print(f"\n助手: {response}")

        except KeyboardInterrupt:
            print("\n\n程序被中断，感谢使用小说创意助手，再见！")
            break
        except Exception as e:
            print(f"\n发生错误: {str(e)}")
            print("请重试或输入 'quit' 退出程序")


if __name__ == "__main__":
    asyncio.run(main())
