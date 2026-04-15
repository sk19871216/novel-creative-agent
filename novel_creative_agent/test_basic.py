"""
基础功能测试脚本
"""

import sys
sys.path.insert(0, 'f:/trae_project/booktest')

from novel_creative_agent.storage.file_manager import FileManager
from novel_creative_agent.intent.recognizer import IntentRecognizer, IntentType
from novel_creative_agent.llm_config.config_manager import LLMConfigManager


def test_file_manager():
    """测试文件管理器"""
    print("=" * 60)
    print("测试 1: 文件管理器")
    print("=" * 60)

    fm = FileManager()

    # 测试创建书籍目录
    book_dir = fm.ensure_book_dir("测试书籍")
    print(f"✓ 书籍目录创建成功: {book_dir}")

    # 测试保存和读取 Markdown
    test_content = "# 测试\n\n这是一段测试内容。"
    saved_path = fm.save_markdown("test.md", test_content, "测试书籍")
    print(f"✓ Markdown 文件保存成功: {saved_path}")

    # 测试读取
    loaded_content = fm.load_markdown(str(saved_path))
    if loaded_content == test_content:
        print("✓ Markdown 文件读取成功，内容一致")
    else:
        print("✗ Markdown 文件读取失败")

    print()


def test_intent_recognizer():
    """测试意图识别器"""
    print("=" * 60)
    print("测试 2: 意图识别器")
    print("=" * 60)

    ir = IntentRecognizer()

    test_cases = [
        ("我有个点子，主角能控制影子", IntentType.IDEA_DIRECTION),
        ("这个故事怎么实现英雄救美", IntentType.IMPLEMENTATION_PATH),
        ("帮我设计一个玄幻世界", IntentType.WORLD_BUILDING),
        ("我想设计一个主角", IntentType.CHARACTER_DESIGN),
        ("设置 temperature=0.9", IntentType.PARAM_CONFIG),
        ("当前参数是多少", IntentType.PARAM_CONFIG),
    ]

    for text, expected_intent in test_cases:
        recognized_intent = ir.recognize_intent(text)
        status = "✓" if recognized_intent == expected_intent else "✗"
        print(f"{status} 输入: '{text}'")
        print(f"   期望: {expected_intent.value}, 识别: {recognized_intent.value}")
        print()

    print()


def test_llm_config_manager():
    """测试 LLM 配置管理器"""
    print("=" * 60)
    print("测试 3: LLM 配置管理器")
    print("=" * 60)

    lcm = LLMConfigManager()

    # 测试获取配置
    print("当前配置:")
    print(lcm.get_status())
    print()

    # 测试更新参数
    success, msg = lcm.update_temperature(0.9)
    print(f"更新 temperature: {msg}")

    success, msg = lcm.update_top_p(0.95)
    print(f"更新 top_p: {msg}")
    print()

    # 测试模式切换
    success, msg = lcm.apply_mode("点子发散")
    print(f"切换模式: {msg}")
    print()

    # 测试保存配置
    lcm.save_config()
    print("✓ 配置已保存")

    # 测试模式推荐
    print("\n模式推荐参数表:")
    print(lcm.get_mode_recommendations())
    print()

    # 测试 API 参数
    api_params = lcm.get_api_params()
    print(f"API 调用参数: temperature={api_params['temperature']}, top_p={api_params['top_p']}")

    print()


def main():
    """主函数"""
    print("\n")
    print("=" * 60)
    print("小说创意助手 Agent - 基础功能测试")
    print("=" * 60)
    print()

    try:
        test_file_manager()
        test_intent_recognizer()
        test_llm_config_manager()

        print("=" * 60)
        print("所有基础测试完成！")
        print("=" * 60)
        print()

    except Exception as e:
        print(f"\n✗ 测试失败: {str(e)}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
