"""
文件管理器 - 处理所有文件读写操作
File Manager - Handle all file I/O operations
"""

import json
from pathlib import Path
from typing import Optional
from datetime import datetime


class FileManager:
    """文件管理器，处理MD文件和配置文件的读写"""

    def __init__(self, works_dir: str = "works"):
        """
        初始化文件管理器

        Args:
            works_dir: 工作目录，默认为 "works"
        """
        self.works_dir = Path(works_dir)
        self.config_dir = self.works_dir / "_config"
        self.ensure_works_dir()

    def ensure_works_dir(self) -> None:
        """确保工作目录存在"""
        self.works_dir.mkdir(parents=True, exist_ok=True)
        self.config_dir.mkdir(parents=True, exist_ok=True)

    def ensure_book_dir(self, book_name: str) -> Path:
        """
        确保书籍目录存在

        Args:
            book_name: 书籍名称

        Returns:
            Path: 书籍目录路径
        """
        book_name = self._sanitize_name(book_name)
        book_dir = self.works_dir / book_name
        characters_dir = book_dir / "characters"
        story_directions_dir = book_dir / "story_directions"
        plot_paths_dir = book_dir / "plot_paths"

        book_dir.mkdir(parents=True, exist_ok=True)
        characters_dir.mkdir(parents=True, exist_ok=True)
        story_directions_dir.mkdir(parents=True, exist_ok=True)
        plot_paths_dir.mkdir(parents=True, exist_ok=True)

        return book_dir

    def _sanitize_name(self, name: str) -> str:
        """
        清理名称，移除或替换非法字符

        Args:
            name: 原始名称

        Returns:
            str: 清理后的名称
        """
        invalid_chars = '<>:"/\\|?*'
        for char in invalid_chars:
            name = name.replace(char, '_')
        return name.strip()

    def save_markdown(self, file_path: str, content: str, book_name: Optional[str] = None) -> Path:
        """
        保存 Markdown 文件

        Args:
            file_path: 文件路径（可以是绝对路径或相对于书籍目录的路径）
            content: Markdown 内容
            book_name: 书籍名称（如果提供，将创建书籍目录）

        Returns:
            Path: 保存的文件路径
        """
        if book_name:
            book_dir = self.ensure_book_dir(book_name)
            if not Path(file_path).is_absolute():
                full_path = book_dir / file_path
            else:
                full_path = Path(file_path)
        else:
            full_path = Path(file_path)

        full_path.parent.mkdir(parents=True, exist_ok=True)

        with open(full_path, 'w', encoding='utf-8') as f:
            f.write(content)

        return full_path

    def load_markdown(self, file_path: str) -> Optional[str]:
        """
        读取 Markdown 文件

        Args:
            file_path: 文件路径

        Returns:
            Optional[str]: 文件内容，如果文件不存在返回 None
        """
        path = Path(file_path)
        if not path.exists():
            return None

        try:
            with open(path, 'r', encoding='utf-8') as f:
                return f.read()
        except Exception:
            return None

    def save_json_config(self, file_name: str, data: dict) -> Path:
        """
        保存 JSON 配置文件

        Args:
            file_name: 文件名
            data: 配置数据

        Returns:
            Path: 保存的文件路径
        """
        file_path = self.config_dir / file_name

        if not file_path.suffix == '.json':
            file_path = file_path.with_suffix('.json')

        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

        return file_path

    def load_json_config(self, file_name: str) -> Optional[dict]:
        """
        读取 JSON 配置文件

        Args:
            file_name: 文件名

        Returns:
            Optional[dict]: 配置数据，如果文件不存在返回 None
        """
        file_path = self.config_dir / file_name

        if not file_path.suffix == '.json':
            file_path = file_path.with_suffix('.json')

        if not file_path.exists():
            return None

        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception:
            return None

    def list_books(self) -> list[str]:
        """
        列出所有书籍

        Returns:
            list[str]: 书籍名称列表
        """
        if not self.works_dir.exists():
            return []

        books = []
        for item in self.works_dir.iterdir():
            if item.is_dir() and item.name != "_config":
                books.append(item.name)

        return sorted(books)

    def list_characters(self, book_name: str) -> list[str]:
        """
        列出书籍的所有角色

        Args:
            book_name: 书籍名称

        Returns:
            list[str]: 角色文件列表
        """
        book_name = self._sanitize_name(book_name)
        characters_dir = self.works_dir / book_name / "characters"

        if not characters_dir.exists():
            return []

        characters = []
        for file in characters_dir.glob("*.md"):
            characters.append(file.stem)

        return sorted(characters)

    def get_world_setting_path(self, book_name: str) -> Path:
        """
        获取世界观设定文件路径

        Args:
            book_name: 书籍名称

        Returns:
            Path: 世界设定文件路径
        """
        book_name = self._sanitize_name(book_name)
        return self.works_dir / book_name / "world_setting.md"

    def get_character_path(self, book_name: str, character_name: str) -> Path:
        """
        获取角色卡片文件路径

        Args:
            book_name: 书籍名称
            character_name: 角色名称

        Returns:
            Path: 角色卡片文件路径
        """
        book_name = self._sanitize_name(book_name)
        character_name = self._sanitize_name(character_name)
        return self.works_dir / book_name / "characters" / f"{character_name}.md"


# 全局实例
file_manager = FileManager()
