# 小说创意助手 Agent 验证清单

## Task 1: 目录结构和存储系统

- [ ] SubTask 1.1: works 目录存在且结构正确
- [ ] SubTask 1.2: 文件读写函数可以正确保存和读取UTF-8编码的MD文件
- [ ] SubTask 1.3: 新书创建时自动生成目录结构：`works/{书名}/characters/`
- [ ] SubTask 1.4: 书名和角色名中的特殊字符被正确处理

## Task 2: 意图识别与路由

- [ ] SubTask 2.1: 意图类型枚举包含：IDEA_DIRECTION, IMPLEMENTATION_PATH, WORLD_BUILDING, CHARACTER_DESIGN, MODE_SWITCH
- [ ] SubTask 2.2: "点子"、"方向"、"走向"、"发展" 等关键词正确映射到 IDEA_DIRECTION
- [ ] SubTask 2.3: "怎么实现"、"创意"、"怎么救" 等关键词正确映射到 IMPLEMENTATION_PATH
- [ ] SubTask 2.4: "世界观"、"背景设定"、"这个世界" 等关键词正确映射到 WORLD_BUILDING
- [ ] SubTask 2.5: "角色"、"人物"、"主角"、"设定" 等关键词正确映射到 CHARACTER_DESIGN
- [ ] SubTask 2.6: 路由函数根据识别到的意图正确调用对应处理模块

## Task 3: 点子发散模式

- [ ] SubTask 3.1: brainstorm skill 被正确加载和调用
- [ ] SubTask 3.2: 输入"主角获得了控制影子的能力"能生成至少3个差异化走向
- [ ] SubTask 3.3: 每个走向包含：走向名称、核心设定、主要冲突、潜在亮点、适合题材
- [ ] SubTask 3.4: 用户选择后可保存到文件（可选）

## Task 4: 创意实现途径

- [ ] SubTask 4.1: brainstorm skill 支持 SCAMPER、反向思维等具体技巧参数
- [ ] SubTask 4.2: 输入"英雄救美"能生成救的方式、救的目的等具体创意
- [ ] SubTask 4.3: 输出格式清晰，包含多个可选方案
- [ ] SubTask 4.4: 创意方案具有可行性和独特性

## Task 5: 世界观构建器

- [ ] SubTask 5.1: 收集流程包含基本信息收集步骤
- [ ] SubTask 5.2: 收集流程包含核心设定收集步骤
- [ ] SubTask 5.3: 世界设定保存为 MD 文件，格式规范
- [ ] SubTask 5.4: MD 文件包含：基本信息（地形、气候、地理）、核心设定（驱动力、规则、禁忌、社会结构）
- [ ] SubTask 5.5: 文件路径为 `works/{书名}/world_setting.md`

## Task 6: 角色设计师

- [ ] SubTask 6.1: golden_finger skill 被正确加载和调用
- [ ] SubTask 6.2: 角色信息收集包含定位、题材、风格
- [ ] SubTask 6.3: 金手指设计符合四大标准：简单、清晰、有成长空间、能推动剧情
- [ ] SubTask 6.4: 角色卡片包含基本信息（姓名、年龄、性别）
- [ ] SubTask 6.5: 角色卡片包含性格设定（核心特质、最大优势、致命缺陷、口头禅、习惯性动作、金手指）
- [ ] SubTask 6.6: 角色卡片包含动机冲突（核心动机、内在冲突、最怕什么、最在意什么）
- [ ] SubTask 6.7: 角色卡片保存为 MD 文件，格式规范
- [ ] SubTask 6.8: 文件路径为 `works/{书名}/characters/{角色名}.md`

## Task 7: 功能间切换

- [ ] SubTask 7.1: 上下文信息可以在不同功能间传递
- [ ] SubTask 7.2: "好，我选第一个"、"帮我设计主角" 等切换命令被正确识别
- [ ] SubTask 7.3: 切换后前序设定（如选定的故事方向）被保留并传递给新模块
- [ ] SubTask 7.4: 切换过程无信息丢失，用户体验流畅

## Task 8: 集成测试

- [ ] SubTask 8.1: 意图识别准确率达到 90% 以上（测试用例覆盖）
- [ ] SubTask 8.2: 各功能模块输出格式符合规范
- [ ] SubTask 8.3: 文件存储和读取操作 100% 成功
- [ ] SubTask 8.4: 功能间切换测试全部通过
- [ ] SubTask 8.5: 端到端测试：从用户输入到文件输出的完整流程正常

## Task 9: LLM 参数配置系统

- [ ] SubTask 9.1: LLM 配置数据模型定义正确，包含 temperature、top_p、mode 字段
- [ ] SubTask 9.2: 参数配置文件路径为 `works/_config/llm_config.json`
- [ ] SubTask 9.3: 参数加载功能正常：启动时自动加载保存的配置
- [ ] SubTask 9.4: 参数保存功能正常：用户可以保存当前参数配置
- [ ] SubTask 9.5: 参数配置对话界面可用：
  - 查看当前参数（"当前参数是多少"）
  - 设置 temperature（"设置 temperature=0.9"）
  - 设置 top_p（"设置 top_p=0.95"）
  - 批量设置（"使用点子发散模式"）
  - 保存配置（"保存当前配置"）
  - 加载配置（"加载保存的配置"）
- [ ] SubTask 9.6: 参数验证正确：
  - 超出范围的值被限制在 0.0-1.0
  - 非数值输入被正确拒绝
  - 用户收到清晰的错误提示
- [ ] SubTask 9.7: 模式切换自动应用推荐参数：
  - "点子发散模式" → temperature=0.8-1.0, top_p=0.85-0.95
  - "角色设计模式" → temperature=0.6-0.75, top_p=0.75-0.85
  - "世界观构建模式" → temperature=0.5-0.7, top_p=0.7-0.85
- [ ] SubTask 9.8: 参数注入机制正常：
  - Task 3（点子发散）调用 LLM 时应用当前参数
  - Task 4（创意实现）调用 LLM 时应用当前参数
  - Task 6（角色设计）调用 LLM 时应用当前参数
- [ ] SubTask 9.9: 不同参数组合产生预期效果差异：
  - 高 temperature/top_p → 更多样化的创意输出
  - 低 temperature/top_p → 更稳定、一致的输出
- [ ] SubTask 9.10: 参数配置持久化测试：
  - 修改参数后保存，关闭程序
  - 重新启动，加载保存的配置
  - 确认参数值正确恢复
