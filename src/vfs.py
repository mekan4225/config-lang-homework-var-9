"""Виртуальная файловая система (VFS)."""
import os


class VFS:
    """Класс для загрузки файловой системы в память."""

    def __init__(self, physical_path: str = "") -> None:
        """Инициализирует VFS.
        
        Args:
            physical_path: Путь к реальной папке на диске.
        """
        self.root = {"type": "dir", "children": {}}
        
        if physical_path and os.path.isdir(physical_path):
            self.root = self._load_directory(physical_path)
            print(f"VFS загружена из: {physical_path}")
        else:
            if physical_path:
                print(f"Ошибка VFS: путь '{physical_path}' не найден. "
                      "Создана пустая VFS в памяти.")
            else:
                print("Создана VFS по умолчанию в памяти.")

    def _load_directory(self, path: str) -> dict:
        """Рекурсивно читает папку и возвращает словарь.
        
        Args:
            path: Путь к папке.
            
        Returns:
            Словарь с содержимым папки.
        """
        node = {"type": "dir", "children": {}}
        try:
            for entry in os.scandir(path):
                if entry.is_file():
                    node["children"][entry.name] = {
                        "type": "file", 
                        "size": entry.stat().st_size
                    }
                elif entry.is_dir():
                    node["children"][entry.name] = self._load_directory(entry.path)
        except PermissionError:
            pass
        return node

    def get_root(self) -> dict:
        """Возвращает корень VFS."""
        return self.root
