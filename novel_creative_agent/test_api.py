"""
API 集成测试 - 测试 MiniMax API 集成功能
"""

import sys
sys.path.insert(0, 'f:/trae_project/booktest')

from novel_creative_agent.llm_api.config import api_config_manager
from novel_creative_agent.llm_api.client import MiniMaxClient
from novel_creative_agent.llm_api.prompts import PromptTemplates
import asyncio


async def test_api_config():
    """测试 API 配置"""
    print("=" * 60)
    print("测试 1: API 配置")
    print("=" * 60)

    config = api_config_manager.config
    print(f"API 配置状态：")
    print(f"  - Base URL: {config.base_url}")
    print(f"  - Model: {config.model}")
    print(f"  - Max Tokens: {config.max_tokens}")
    print(f"  - API Key: {'已设置 ✓' if config.is_configured() else '未设置 ✗'}")

    is_valid, message = config.validate()
    print(f"  - 验证: {message}")

    print()
    return config.is_configured()


async def test_api_connection():
    """测试 API 连接"""
    print("=" * 60)
    print("测试 2: API 连接")
    print("=" * 60)

    client = MiniMaxClient()

    try:
        success, message = client.test_connection()
        print(f"连接测试: {message}")
        print()
        return success
    except Exception as e:
        print(f"连接测试失败: {str(e)}")
        print()
        return False


async def test_brainstorm_prompt():
    """测试点子发散 prompt"""
    print("=" * 60)
    print("测试 3: 点子发散 Prompt")
    print("=" * 60)

    templates = PromptTemplates()

    idea = "主角获得了控制影子的能力"
    system_prompt, user_prompt = templates.get_brainstorm_prompt(idea, num_directions=3)

    print(f"系统提示词长度: {len(system_prompt)} 字符")
    print(f"用户提示词长度: {len(user_prompt)} 字符")
    print(f"\n用户提示词预览：")
    print(user_prompt[:500] + "...")
    print()

    return True


async def test_golden_finger_prompt():
    """测试金手指 prompt"""
    print("=" * 60)
    print("测试 4: 金手指 Prompt")
    print("=" * 60)

    templates = PromptTemplates()

    system_prompt, user_prompt = templates.get_golden_finger_prompt(
        genre="玄幻",
        role_type="主角",
        style="热血"
    )

    print(f"系统提示词长度: {len(system_prompt)} 字符")
    print(f"用户提示词长度: {len(user_prompt)} 字符")
    print(f"\n用户提示词预览：")
    print(user_prompt[:500] + "...")
    print()

    return True


async def test_world_building_prompt():
    """测试世界观构建 prompt"""
    print("=" * 60)
    print("测试 5: 世界观构建 Prompt")
    print("=" * 60)

    templates = PromptTemplates()

    system_prompt, user_prompt = templates.get_world_building_prompt(
        book_name="影子传奇",
        genre="玄幻",
        theme="影子异能"
    )

    print(f"系统提示词长度: {len(system_prompt)} 字符")
    print(f"用户提示词长度: {len(user_prompt)} 字符")
    print(f"\n用户提示词预览：")
    print(user_prompt[:500] + "...")
    print()

    return True


async def test_api_call():
    """测试实际 API 调用"""
    print("=" * 60)
    print("测试 6: 实际 API 调用")
    print("=" * 60)

    if not api_config_manager.config.is_configured():
        print("⚠️ API 未配置，跳过 API 调用测试")
        print()
        return False

    client = MiniMaxClient()
    templates = PromptTemplates()

    # 测试点子发散
    print("正在调用 MiniMax API 生成故事方向...")
    print("(使用 temperature=0.9, top_p=0.9)\n")

    system_prompt, user_prompt = templates.get_brainstorm_prompt(
        idea="主角获得了控制影子的能力",
        num_directions=3
    )

    try:
        response = client.create_message(
            system=system_prompt,
            user_message=user_prompt,
            temperature=0.9,
            top_p=0.9,
            max_tokens=2048
        )

        if response.is_success:
            print("✓ API 调用成功！\n")
            print("生成内容预览：")
            print(response.text[:1000] + "..." if len(response.text) > 1000 else response.text)
            print()

            if response.thinking:
                print("思考过程预览：")
                print(response.thinking[:500] + "..." if len(response.thinking) > 500 else response.thinking)
                print()

            print(f"Token 使用情况：")
            print(f"  - 输入: {response.usage.get('input_tokens', 0)}")
            print(f"  - 输出: {response.usage.get('output_tokens', 0)}")
            print()
            return True
        else:
            print(f"✗ API 调用失败: {response.error}")
            print()
            return False

    except Exception as e:
        print(f"✗ API 调用异常: {str(e)}")
        print()
        return False


async def main():
    """主函数"""
    print("\n")
    print("=" * 60)
    print("小说创意助手 Agent - API 集成测试")
    print("=" * 60)
    print()

    # 测试配置
    is_configured = await test_api_config()

    # 测试 prompts
    await test_brainstorm_prompt()
    await test_golden_finger_prompt()
    await test_world_building_prompt()

    # 如果配置了 API，测试实际调用
    if is_configured:
        await test_api_call()
    else:
        print("=" * 60)
        print("测试跳过：API 未配置")
        print("=" * 60)
        print()
        print("请设置环境变量后再测试实际 API 调用：")
        print("  $env:MINIMAX_start='your-api-key'")
        print()

    print("=" * 60)
    print("测试完成！")
    print("=" * 60)
    print()


if __name__ == "__main__":
    asyncio.run(main())
