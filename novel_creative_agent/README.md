# 小说创意助手 Agent

一个智能小说创作辅助工具，帮助作者发散创意、完善世界观、设计角色。

## 功能特性

### 🎯 核心功能

1. **点子发散** - 将简单的创意点子发展成多个差异化的故事方向
2. **创意实现** - 为已确定的故事方向提供具体实现方案
3. **世界观构建** - 完善故事背景设定（地形、气候、规则、社会结构等）
4. **角色设计** - 创建立体的角色档案（金手指、性格、动机等）

### ⚙️ LLM 参数控制

支持灵活配置 `temperature` 和 `top_p` 参数，优化创意生成效果：

```python
# 查看当前参数
"当前参数是多少"

# 自定义设置
"设置 temperature=0.9"
"设置 top_p=0.95"

# 模式切换（自动应用推荐参数）
"使用点子发散模式"  # temperature=0.9, top_p=0.9
"使用角色设计模式"  # temperature=0.7, top_p=0.8
"使用世界观构建模式"  # temperature=0.6, top_p=0.75
```

### 📁 存储管理

按书名建立文件夹，存储创意内容为 Markdown 文件：

```
works/
├── {书名}/
│   ├── world_setting.md      # 世界背景设定
│   ├── characters/           # 角色卡片目录
│   │   ├── {角色1}.md
│   │   └── {角色2}.md
│   ├── story_directions/     # 故事走向（可选）
│   └── plot_paths/          # 剧情路径（可选）
└── _config/
    └── llm_config.json       # LLM 参数配置
```

## 安装

```bash
# 克隆项目
git clone <repository-url>
cd novel_creative_agent

# 安装依赖
pip install -r requirements.txt
```

## 使用方法

### 交互式对话

```bash
python novel_creative_agent/main.py
```

示例对话：
```
您: 我有个点子，主角获得了控制影子的能力
助手: 【故事发展方向】
     - 刺客成长线
     - 灵异复苏线
     - 影子军团线
     ...

您: 设置 temperature=0.85
助手: temperature 已设置为 0.85（高度创意模式）

您: 使用角色设计模式
助手: 已切换到 角色设计 模式（temperature=0.7, top_p=0.8）
```

### 作为模块使用

```python
from novel_creative_agent import NovelCreativeAgent
import asyncio

agent = NovelCreativeAgent()

async def main():
    # 点子发散
    response = await agent.handle_user_input("我有个点子，主角能控制影子")

    # 参数配置
    response = await agent.handle_user_input("设置 temperature=0.9")

    # 角色设计
    response = await agent.handle_user_input("帮我设计一个玄幻小说的主角")

asyncio.run(main())
```

## 项目结构

```
novel_creative_agent/
├── __init__.py              # 包初始化
├── main.py                  # 主入口（交互式对话）
├── demo.py                  # 功能演示脚本
├── test_basic.py            # 基础功能测试
├── requirements.txt          # 依赖列表
│
├── storage/                 # 存储管理
│   └── file_manager.py      # 文件读写工具
│
├── intent/                  # 意图识别
│   └── recognizer.py        # 意图识别器
│
├── llm_config/              # LLM 参数配置
│   └── config_manager.py    # 参数管理器
│
├── features/                # 功能模块
│   ├── brainstorm_handler.py # 点子发散
│   ├── character_designer.py # 角色设计
│   └── world_builder.py     # 世界观构建
│
└── skills/                  # Skill 集成
    └── skill_loader.py      # Skill 加载器
```

## 创意场景推荐参数

| 场景 | temperature | top_p | 效果 |
|------|------------|-------|------|
| 点子发散 | 0.8-1.0 | 0.85-0.95 | 最大创意空间 |
| 路径规划 | 0.7-0.85 | 0.8-0.9 | 平衡创意和逻辑 |
| 角色设定 | 0.6-0.75 | 0.75-0.85 | 有创意但稳定 |
| 世界观构建 | 0.5-0.7 | 0.7-0.85 | 逻辑性强 |

## Skill 集成

项目集成了以下 Skill：

- **brainstorm** - 头脑风暴专家，使用 SCAMPER 等技巧发散创意
- **golden_finger** - 金手指设计专家，设计主角的核心能力

## 依赖

- Python 3.8+
- pathlib2 (跨平台路径处理)
- pydantic (数据验证)

可选依赖（用于 API 调用）：
- anthropic (Claude API)
- openai (OpenAI API)

## 开发

### 运行测试

```bash
# 基础功能测试
python novel_creative_agent/test_basic.py

# 功能演示
python novel_creative_agent/demo.py
```

### 代码规范

```bash
# 格式化代码
black novel_creative_agent/

# 类型检查
mypy novel_creative_agent/

# 代码检查
flake8 novel_creative_agent/
```

## 扩展

### 集成 LLM API

在 `features/` 模块中实现 API 调用逻辑：

```python
# 示例：调用 Claude API
from anthropic import Anthropic

client = Anthropic()

def call_claude(prompt: str, temperature: float, top_p: float):
    response = client.messages.create(
        model="claude-3-5-sonnet-20241022",
        max_tokens=1024,
        temperature=temperature,
        top_p=top_p,
        messages=[{"role": "user", "content": prompt}]
    )
    return response.content[0].text
```

### 添加新的 Skill

1. 在 `skills/` 目录下创建新的 Skill 文件夹
2. 添加 `SKILL.md` 文件
3. 在相应的 Handler 中调用

## License

MIT License

## 贡献

欢迎提交 Issue 和 Pull Request！
