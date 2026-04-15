# 集成 MiniMax LLM API 实现计划

## 目标

将 MiniMax LLM API 集成到小说创意助手 Agent 中，实现真正的创意生成功能。

## 参考代码分析

从 `temperature_test.py` 中提取的 API 调用方式：

```python
import anthropic

# 1. 创建客户端
client = anthropic.Anthropic(
    base_url="https://api.minimaxi.com/anthropic",
    api_key=api_key,
)

# 2. 调用 API
message = client.messages.create(
    model="MiniMax-M2.7",
    max_tokens=4096,
    system="系统提示词",
    messages=[
        {
            "role": "user",
            "content": [
                {
                    "type": "text",
                    "text": "用户提示词"
                }
            ]
        }
    ],
    temperature=0.9,  # 支持 temperature 参数
)
```

## 实施步骤

### 1. 创建 LLM API 客户端模块

**文件**: `novel_creative_agent/llm_api/client.py`

- 创建 `MiniMaxClient` 类
- 实现 API 客户端初始化
- 实现消息发送方法
- 处理 thinking 和 text 两种输出类型
- 支持 temperature 和 top_p 参数

### 2. 创建 Prompt 模板模块

**文件**: `novel_creative_agent/llm_api/prompts.py`

- 创建 brainstorm skill 的 prompt 模板
- 创建 golden_finger skill 的 prompt 模板
- 创建各功能模块的 prompt 模板
- 支持动态插入参数

### 3. 更新点子发散处理器

**文件**: `novel_creative_agent/features/brainstorm_handler.py`

- 集成 API 客户端
- 构建 brainstorm skill 的 prompt
- 调用 API 生成故事发展方向
- 处理返回结果
- 应用当前 temperature 和 top_p 参数

### 4. 更新角色设计师

**文件**: `novel_creative_agent/features/character_designer.py`

- 集成 API 客户端
- 构建 golden_finger skill 的 prompt
- 调用 API 生成金手指设计
- 处理返回结果
- 应用当前参数

### 5. 更新世界观构建器

**文件**: `novel_creative_agent/features/world_builder.py`

- 集成 API 客户端
- 构建世界观构建的 prompt
- 调用 API 生成世界观设定
- 处理返回结果
- 应用当前参数

### 6. 创建 API 配置管理

**文件**: `novel_creative_agent/llm_api/config.py`

- 管理 API 密钥（从环境变量读取）
- 管理 API 配置（base_url, model, max_tokens）
- 提供默认配置

### 7. 更新主入口

**文件**: `novel_creative_agent/main.py`

- 初始化 API 客户端
- 传递 API 客户端到各功能模块
- 错误处理

### 8. 更新依赖

**文件**: `novel_creative_agent/requirements.txt`

- 添加 anthropic 包

## 文件结构

```
novel_creative_agent/
├── llm_api/
│   ├── __init__.py
│   ├── config.py      # API 配置
│   ├── client.py      # API 客户端
│   └── prompts.py     # Prompt 模板
│
└── features/
    ├── brainstorm_handler.py   # 更新：集成 API
    ├── character_designer.py   # 更新：集成 API
    └── world_builder.py        # 更新：集成 API
```

## 实现顺序

1. **config.py** - API 配置管理
2. **client.py** - API 客户端封装
3. **prompts.py** - Prompt 模板
4. **brainstorm_handler.py** - 点子发散处理器（优先级最高）
5. **character_designer.py** - 角色设计师
6. **world_builder.py** - 世界观构建器
7. **main.py** - 主入口更新
8. **requirements.txt** - 更新依赖

## 环境变量

需要设置环境变量：
```bash
$env:MINIMAX_start='your-api-key'
```

## 验证步骤

1. 测试 API 连接
2. 测试点子发散功能
3. 测试角色设计功能
4. 测试世界观构建功能
5. 验证参数（temperature/top_p）是否正确传递

## 预期输出

- 点子发散：基于 brainstorm skill 生成多个故事走向
- 角色设计：基于 golden_finger skill 生成金手指设计
- 世界观构建：生成完整的世界设定

## 注意事项

- API 密钥安全管理（使用环境变量）
- 错误处理（API 调用失败时）
- 参数验证（temperature/top_p 范围检查）
- 响应解析（处理 thinking 和 text 类型）
