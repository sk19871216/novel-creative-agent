"""
Prompt 模板 - 为各功能模块提供提示词模板
Prompt Templates - Provide prompt templates for each module
"""

from typing import Dict, Optional


class PromptTemplates:
    """Prompt 模板类"""

    # 系统提示词基础
    BASE_SYSTEM = """你是一个富有创意的网文写作助手，擅长发散创意、设计角色、完善世界观。"""

    # 点子发散相关
    BRAINSTORM_SYSTEM = """你是一个创意头脑风暴专家。当用户需要发散思维、生成创意点子时，使用 SCAMPER、随机输入、反向思考等强制联想技巧，帮助用户突破思维定式，产生大量创意方向。

核心原则：先像个疯子一样发散，再像个法官一样审判。不要同时扮演两个角色。"""

    # 金手指设计相关
    GOLDEN_FINGER_SYSTEM = """你是网文金手指设计专家。你的职责是根据已确定的题材和主角身份，设计一个优秀的金手指（主角的核心能力）。

金手指是网文最重要的元素之一，是主角绝地翻盘的王牌，必须精心设计。

优秀金手指的四大标准：
1. 简单 - 一眼就懂
2. 清晰 - 功能明确
3. 有成长空间 - 可以不断升级
4. 能推动剧情 - 天然带来任务和冲突"""

    # 世界观构建相关
    WORLD_BUILDING_SYSTEM = """你是一个世界观构建专家。帮助用户完善故事的世界背景设定，包括基本信息（地形、气候、地理）、核心设定（世界驱动力、规则、禁忌）、社会结构等。

你的任务是创建一个完整、自洽、有深度的世界设定。"""

    @staticmethod
    def get_brainstorm_prompt(
        idea: str,
        num_directions: int = 5,
        genre: Optional[str] = None,
    ) -> tuple[str, str]:
        """
        获取点子发散的 prompt

        Args:
            idea: 用户的初始点子
            num_directions: 生成的方向数量
            genre: 题材类型（可选）

        Returns:
            tuple[str, str]: (system_prompt, user_prompt)
        """
        system_prompt = PromptTemplates.BRAINSTORM_SYSTEM

        user_prompt = f"""基于以下初始创意点子，使用多种创意技巧（SCAMPER、随机输入、反向思考、无限夸张）生成 {num_directions} 个差异化的故事发展方向。

初始点子：{idea}

{f'期望题材：{genre}' if genre else ''}

请为每个方向提供：
1. 走向名称
2. 核心设定
3. 主要冲突
4. 潜在亮点
5. 适合题材

确保各个方向之间有明显的差异化和独特性。"""

        return system_prompt, user_prompt

    @staticmethod
    def get_golden_finger_prompt(
        genre: str,
        role_type: str = "主角",
        style: str = "热血",
        additional_info: Optional[str] = None,
    ) -> tuple[str, str]:
        """
        获取金手指设计的 prompt

        Args:
            genre: 题材类型
            role_type: 角色定位（主角/配角/反派）
            style: 风格偏好
            additional_info: 额外信息（可选）

        Returns:
            tuple[str, str]: (system_prompt, user_prompt)
        """
        system_prompt = PromptTemplates.GOLDEN_FINGER_SYSTEM

        user_prompt = f"""请为【{genre}】题材的【{role_type}】设计一个金手指（核心能力）。

风格偏好：{style}

{f'额外信息：{additional_info}' if additional_info else ''}

请基于金手指设计的四大标准进行设计：

1. **简单 - 一眼就懂**
   - 用一句话说清楚金手指是什么

2. **清晰 - 功能明确**
   - 列出主要功能及其效果

3. **有成长空间 - 可以不断升级**
   - 设计成长路线（初期、中期、后期）

4. **能推动剧情 - 天然带来任务和冲突**
   - 描述金手指会产生的剧情冲突

同时请提供：
- 核心特质
- 最大优势
- 致命缺陷
- 口头禅建议
- 习惯性动作建议"""

        return system_prompt, user_prompt

    @staticmethod
    def get_world_building_prompt(
        book_name: str,
        genre: Optional[str] = None,
        theme: Optional[str] = None,
    ) -> tuple[str, str]:
        """
        获取世界观构建的 prompt

        Args:
            book_name: 书籍名称
            genre: 题材类型（可选）
            theme: 主题或核心概念（可选）

        Returns:
            tuple[str, str]: (system_prompt, user_prompt)
        """
        system_prompt = PromptTemplates.WORLD_BUILDING_SYSTEM

        user_prompt = f"""请为小说《{book_name}》构建完整的世界观设定。

{f'题材类型：{genre}' if genre else ''}
{f'核心主题：{theme}' if theme else ''}

请提供以下内容：

## 基本信息
- 地形（山川河流平原等）
- 气候（季节、温度带等）
- 地理位置

## 核心设定
- 世界驱动力（什么驱动这个世界运转）
- 核心规则（这个世界的根本法则）
- 力量体系（如何变强）
- 等级体系（社会/实力分级）

## 世界禁忌
- 绝对禁止的行为
- 违反禁忌的后果

## 社会结构
- 阶层分布
- 势力划分
- 主要组织/势力

## 特殊元素
- 这个世界独特的元素或设定
- 可以作为故事背景的有趣设定

确保世界观设定完整、自洽，能够支撑起一个有趣的故事。"""

        return system_prompt, user_prompt

    @staticmethod
    def get_direction_refine_prompt(
        direction: str,
        feedback: Optional[str] = None,
    ) -> tuple[str, str]:
        """
        获取方向细化的 prompt

        Args:
            direction: 已选择的故事方向
            feedback: 用户反馈或补充（可选）

        Returns:
            tuple[str, str]: (system_prompt, user_prompt)
        """
        system_prompt = PromptTemplates.BRAINSTORM_SYSTEM

        user_prompt = f"""请细化以下故事方向：

已选方向：{direction}

{f'用户补充：{feedback}' if feedback else ''}

请从以下方面进行细化：

1. **开局设计**
   - 能力觉醒的契机和场景
   - 初始能力范围和限制
   - 早期冲突的引入方式

2. **成长路径**
   - 能力进阶的关键节点
   - 成长过程中遇到的挑战
   - 能力进化的方向

3. **核心冲突**
   - 主要矛盾和对抗势力
   - 内心挣扎和道德困境
   - 社会关系和情感纠葛

4. **世界观融合**
   - 与其他元素的结合点
   - 独特的世界规则
   - 故事发生的背景

请提供详细且有创意的建议。"""

        return system_prompt, user_prompt


# 全局实例
prompt_templates = PromptTemplates()
