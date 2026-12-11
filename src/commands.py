"""Модуль с реализацией команд эмулятора."""


def execute_command(command: str, args: list[str], vfs, history: list[str]) -> str:
    """Выполняет команду."""
    if command == "history":
        return "\n".join(f"{i+1}  {cmd}" for i, cmd in enumerate(history))
        
    elif command == "ls":
        target = args[0] if args else vfs.current_path
        try:
            node = vfs.get_node(target)
            if node["type"] == "file":
                return target
            result = []
            for name, child in node.get("children", {}).items():
                suffix = "/" if child["type"] == "dir" else ""
                result.append(f"{name}{suffix}")
            return "  ".join(result) if result else "(пусто)"
        except FileNotFoundError as e:
            return str(e)
            
    elif command == "du":
        target = args[0] if args else vfs.current_path
        try:
            node = vfs.get_node(target)
            size = _calculate_size(node)
            return f"{size}\t{target}"
        except FileNotFoundError as e:
            return str(e)
            
    elif command == "cd":
        if not args:
            return "Ошибка: не указан путь"
        try:
            vfs.change_dir(args[0])
            return "" 
        except (FileNotFoundError, NotADirectoryError) as e:
            return str(e)
            
    elif command == "chown":
        if len(args) < 2:
            return "Ошибка: используйте chown <новый_владелец> <путь>"
        new_owner = args[0]
        target = args[1]
        try:
            vfs.change_owner(target, new_owner)
            return f"Владелец '{target}' изменен на '{new_owner}'"
        except FileNotFoundError as e:
            return str(e)
            
    elif command in ("ls", "cd"):
        return f"Заглушка: {command} {args}"
        
    return f"Команда не найдена: {command}"


def _calculate_size(node: dict) -> int:
    """Рекурсивно считает размер файлов (для du)."""
    if node.get("type") == "file":
        return node.get("size", 0)
    total = 0
    for child in node.get("children", {}).values():
        total += _calculate_size(child)
    return total
