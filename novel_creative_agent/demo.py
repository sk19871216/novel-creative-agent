"""
小说创意助手 Agent - 功能演示
Demonstration of Novel Creative Assistant Agent
"""

import sys
sys.path.insert(0, 'f:/trae_project/booktest')

from novel_creative_agent import NovelCreativeAgent
import asyncio


async def demo():
    """演示功能"""
    print("\n")
    print("=" * 60)
    print("小说创意助手 Agent - 功能演示")
    print("=" * 60)
    print()

    agent = NovelCreativeAgent()

    # 演示1: 参数配置
    print("【演示1: 参数配置】")
    print("-" * 60)
    response = await agent.handle_user_input("当前参数是多少")
    print(response)
    print()

    # 演示2: 切换到点子发散模式
    print("【演示2: 切换到点子发散模式】")
    print("-" * 60)
    response = await agent.handle_user_input("使用点子发散模式")
    print(response)
    print()

    # 演示3: 点子发散
    print("【演示3: 点子发散】")
    print("-" * 60)
    response = await agent.handle_user_input("我有个点子，主角获得了控制影子的能力")
    print(response)
    print()

    # 演示4: 模式推荐参数
    print("【演示4: 查看模式推荐参数】")
    print("-" * 60)
    response = await agent.handle_user_input("模式推荐参数")
    print(response)
    print()

    # 演示5: 自定义参数
    print("【演示5: 自定义参数】")
    print("-" * 60)
    response = await agent.handle_user_input("设置 temperature=0.85")
    print(response)
    print()

    response = await agent.handle_user_input("设置 top_p=0.92")
    print(response)
    print()

    print("=" * 60)
    print("演示完成！")
    print("=" * 60)
    print()
    print("提示：要运行完整的交互式对话，请运行：")
    print("  python novel_creative_agent/main.py")
    print()


if __name__ == "__main__":
    asyncio.run(demo())
