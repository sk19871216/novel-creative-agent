# 🎭 小说创意助手 Agent

一个智能小说创作辅助工具，帮助作者发散创意、完善世界观、设计角色。

## ✨ 功能特性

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

### 🤖 MiniMax API 集成

集成了 MiniMax API，实现真正的智能创意生成：

- 使用 brainstorm skill 的创意发散技巧
- 使用 golden_finger skill 的金手指设计方法
- 支持 temperature 和 top_p 参数控制

### 📁 本地存储管理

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

## 🚀 快速开始

### 1. 安装依赖

```bash
# 克隆项目
git clone <repository-url>
cd novel_creative_agent

# 安装依赖
pip install -r requirements.txt
```

### 2. 设置 API 密钥

```bash
# 设置 MiniMax API 密钥
$env:MINIMAX_start='your-api-key'
```

### 3. 运行程序

```bash
# 交互式对话
python novel_creative_agent/main.py

# 功能演示
python novel_creative_agent/demo.py

# 测试
python novel_creative_agent/test_basic.py
python novel_creative_agent/test_api.py
```

## 💡 使用示例

### 点子发散

```
您: 我有个点子，主角获得了控制影子的能力
助手: 【故事发展方向】
     正在调用 MiniMax API 生成故事方向...
     使用 SCAMPER 等强制联想技巧生成多个故事走向：

     ## 走向 1：刺客成长线
     **核心设定**：主角利用影子能力成为世界第一刺客
     ...

     ## 走向 2：灵异复苏线
     ...
```

### 参数配置

```
您: 设置 temperature=0.85
助手: temperature 已设置为 0.85（高度创意模式）

您: 使用角色设计模式
助手: 已切换到 角色设计 模式（temperature=0.7, top_p=0.8）
```

### 角色设计

```
您: 帮我设计一个玄幻小说的主角
助手: 【角色设计 - 主角】
     正在调用 MiniMax API 设计金手指...
     基于 golden_finger skill 的四大标准设计角色能力：

     1. **简单 - 一眼就懂**
     2. **清晰 - 功能明确**
     3. **有成长空间 - 可以不断升级**
     4. **能推动剧情 - 天然带来任务和冲突**
```

## 📂 项目结构

```
novel_creative_agent/
├── __init__.py              # 包初始化
├── main.py                  # 主入口（交互式对话）
├── demo.py                  # 功能演示脚本
├── test_basic.py            # 基础功能测试
├── test_full.py             # 完整端到端测试
├── test_api.py              # API 集成测试
├── README.md                # 项目文档
├── API_INTEGRATION_GUIDE.md # API 集成指南
├── requirements.txt          # 依赖列表
│
├── storage/                 # 存储管理
│   └── file_manager.py     # 文件读写工具
│
├── intent/                  # 意图识别
│   └── recognizer.py        # 意图识别器
│
├── llm_config/              # LLM 参数配置
│   └── config_manager.py    # 温度/Top-P 管理器
│
├── llm_api/                 # LLM API 集成
│   ├── config.py           # API 配置
│   ├── client.py           # API 客户端
│   └── prompts.py           # Prompt 模板
│
├── features/                 # 功能模块
│   ├── brainstorm_handler.py  # 点子发散
│   ├── character_designer.py  # 角色设计
│   └── world_builder.py      # 世界观构建
│
└── skills/                  # Skill 集成
    └── skill_loader.py     # Skill 加载器
```

## 🎨 创意场景推荐参数

| 场景 | temperature | top_p | 效果 |
|------|------------|-------|------|
| 点子发散 | 0.9 | 0.9 | 高创意模式，最大化多样性 |
| 路径规划 | 0.8 | 0.85 | 平衡创意和逻辑 |
| 角色设计 | 0.7 | 0.8 | 有创意但稳定 |
| 世界观构建 | 0.6 | 0.75 | 逻辑性强 |

## 🔧 开发

### 添加新的 Skill

1. 在 `skills/` 目录下创建新的 Skill 文件夹
2. 添加 `SKILL.md` 文件
3. 在相应的 Handler 中调用

### 集成其他 API

在 `llm_api/` 模块中添加新的 API 客户端即可。

## 📖 文档

- [README.md](README.md) - 项目主文档
- [API_INTEGRATION_GUIDE.md](novel_creative_agent/API_INTEGRATION_GUIDE.md) - API 集成指南
- [规范文档](.trae/specs/build-novel-creative-assistant/) - 项目规范

## 🧪 测试

```bash
# 基础功能测试
python novel_creative_agent/test_basic.py

# API 集成测试
python novel_creative_agent/test_api.py

# 完整端到端测试
python novel_creative_agent/test_full.py
```

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📝 许可证

MIT License

## 🙏 致谢

- [brainstorm skill](skills/brainstorm/) - 创意头脑风暴专家
- [golden_finger skill](skills/golden_finger/) - 金手指设计专家
- [MiniMax API](https://www.minimaxi.com/) - 大语言模型 API

---

**版本**: 0.2.0
**更新时间**: 2026-04-15
