"""
Skill 加载器 - 加载和管理 brainstorm、golden_finger 等技能
Skill Loader - Load and manage skills like brainstorm and golden_finger
"""

from pathlib import Path
from typing import Optional, Dict


class SkillLoader:
    """Skill 加载器"""

    def __init__(self, skills_dir: Optional[str] = None):
        """
        初始化 Skill 加载器

        Args:
            skills_dir: skills 目录路径，如果为 None 则使用默认路径
        """
        if skills_dir:
            self.skills_dir = Path(skills_dir)
        else:
            # 默认在项目根目录的 skills 文件夹（f:/trae_project/booktest/skills）
            self.skills_dir = Path("f:/trae_project/booktest/skills")

        self._loaded_skills: Dict[str, dict] = {}

    def load_skill(self, skill_name: str) -> Optional[dict]:
        """
        加载指定的 skill

        Args:
            skill_name: skill 名称

        Returns:
            Optional[dict]: skill 数据，如果加载失败返回 None
        """
        if skill_name in self._loaded_skills:
            return self._loaded_skills[skill_name]

        skill_path = self.skills_dir / skill_name / "SKILL.md"

        if not skill_path.exists():
            print(f"警告: Skill '{skill_name}' 不存在，路径: {skill_path}")
            return None

        try:
            with open(skill_path, 'r', encoding='utf-8') as f:
                content = f.read()

            # 解析 skill 元数据（YAML front matter）
            skill_data = self._parse_skill_file(content)
            skill_data['content'] = content
            skill_data['path'] = str(skill_path)

            self._loaded_skills[skill_name] = skill_data
            return skill_data

        except Exception as e:
            print(f"加载 Skill '{skill_name}' 失败: {str(e)}")
            return None

    def _parse_skill_file(self, content: str) -> dict:
        """
        解析 skill 文件，提取元数据

        Args:
            content: skill 文件内容

        Returns:
            dict: 解析后的元数据
        """
        import re

        # 提取 YAML front matter
        yaml_pattern = r'^---\s*\n(.*?)\n---\s*\n'
        match = re.match(yaml_pattern, content, re.DOTALL)

        if match:
            yaml_content = match.group(1)
            metadata = {}

            for line in yaml_content.split('\n'):
                if ':' in line:
                    key, value = line.split(':', 1)
                    metadata[key.strip()] = value.strip()

            return metadata

        return {}

    def get_brainstorm_skill(self) -> Optional[dict]:
        """
        获取 brainstorm skill

        Returns:
            Optional[dict]: brainstorm skill 数据
        """
        return self.load_skill("brainstorm")

    def get_golden_finger_skill(self) -> Optional[dict]:
        """
        获取 golden_finger skill

        Returns:
            Optional[dict]: golden_finger skill 数据
        """
        return self.load_skill("golden_finger")

    def list_available_skills(self) -> list[str]:
        """
        列出所有可用的 skills

        Returns:
            list[str]: skill 名称列表
        """
        if not self.skills_dir.exists():
            return []

        skills = []
        for item in self.skills_dir.iterdir():
            if item.is_dir() and (item / "SKILL.md").exists():
                skills.append(item.name)

        return sorted(skills)

    def get_skill_description(self, skill_name: str) -> Optional[str]:
        """
        获取 skill 的描述

        Args:
            skill_name: skill 名称

        Returns:
            Optional[str]: skill 描述
        """
        skill = self.load_skill(skill_name)
        if skill:
            return skill.get('description', '无描述')
        return None

    def reload_skill(self, skill_name: str) -> Optional[dict]:
        """
        重新加载指定的 skill

        Args:
            skill_name: skill 名称

        Returns:
            Optional[dict]: skill 数据
        """
        if skill_name in self._loaded_skills:
            del self._loaded_skills[skill_name]

        return self.load_skill(skill_name)


# 全局实例
skill_loader = SkillLoader()
