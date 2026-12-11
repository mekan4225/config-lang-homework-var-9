"""Виртуальная файловая система (VFS)."""
import os


class VFS:
    """Класс для загрузки файловой системы в память."""

    def __init__(self, physical_path: str = "") -> None:
        """Инициализирует VFS."""
        self.root = {"type": "dir", "children": {}, "owner": "root"}
        self.current_path = "/"
        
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
        """Рекурсивно читает папку."""
        node = {"type": "dir", "children": {}, "owner": "root"}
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
                        "content": content,
                        "owner": "root"
                    }
                elif entry.is_dir():
                    node["children"][entry.name] = self._load_directory(entry.path)
        except PermissionError:
            pass
        return node

    def get_node(self, path: str) -> dict:
        """Возвращает узел по указанному пути."""
        if not path or path == "/":
            return self.root
            
        if path.startswith("/"):
            current_node = self.root
            parts = [p for p in path.split("/") if p]
        else:
            current_node = self.get_node(self.current_path)
            parts = [p for p in path.split("/") if p]

        for part in parts:
            if part == "..":
                if self.current_path != "/":
                    parent_path = "/".join(self.current_path.split("/")[:-1])
                    if not parent_path:
                        parent_path = "/"
                    current_node = self.get_node(parent_path)
            elif part == ".":
                continue
            else:
                if "children" in current_node and part in current_node["children"]:
                    current_node = current_node["children"][part]
                else:
                    raise FileNotFoundError(f"Нет такого файла или каталога: {path}")
        return current_node

    def change_dir(self, path: str) -> None:
        """Меняет текущую директорию."""
        target_node = self.get_node(path)
        if target_node.get("type") != "dir":
            raise NotADirectoryError(f"Не является каталогом: {path}")
            
        if path.startswith("/"):
            self.current_path = path
        else:
            if path == "..":
                if self.current_path != "/":
                    self.current_path = "/".join(self.current_path.split("/")[:-1])
                    if not self.current_path:
                        self.current_path = "/"
            elif path != ".":
                if self.current_path == "/":
                    self.current_path = f"/{path}"
                else:
                    self.current_path = f"{self.current_path}/{path}"
        while "//" in self.current_path:
            self.current_path = self.current_path.replace("//", "/")

    def change_owner(self, path: str, new_owner: str) -> None:
        """Меняет владельца файла или папки."""
        node = self.get_node(path)
        node["owner"] = new_owner

    def save_to_disk(self, dest_path: str) -> None:
        """Сохраняет VFS из памяти на диск."""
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
