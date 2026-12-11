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
        """Рекурсивно читает папку и возвращает словарь."""
        node = {"type": "dir", "children": {}}
        try:
            for entry in os.scandir(path):
                if entry.is_file():
                    try:
                        with open(entry.path, "r", encoding="utf-8") as f:
                            content = f.read()
                    except UnicodeDecodeError:
                        content = ""
                    
                    node["children"][entry.name] = {
                        "type": "file", 
                        "size": entry.stat().st_size,
                        "content": content
                    }
                elif entry.is_dir():
                    node["children"][entry.name] = self._load_directory(entry.path)
        except PermissionError:
            pass
        return node

    def save_to_disk(self, dest_path: str) -> None:
        """Сохраняет VFS из памяти на диск.
        
        Args:
            dest_path: Путь, куда сохранять.
        """
        os.makedirs(dest_path, exist_ok=True)
        self._write_directory(self.root, dest_path)

    def _write_directory(self, node: dict, current_path: str) -> None:
        """Рекурсивно записывает словарь на диск."""
        for name, child in node.get("children", {}).items():
            child_path = os.path.join(current_path, name)
            if child["type"] == "file":
                with open(child_path, "w", encoding="utf-8") as f:
                    f.write(child.get("content", ""))
            elif child["type"] == "dir":
                os.makedirs(child_path, exist_ok=True)
                self._write_directory(child, child_path)

    def get_root(self) -> dict:
        """Возвращает корень VFS."""
        return self.root
