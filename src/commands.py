"""Модуль с реализацией команд эмулятора."""


def execute_stub(command: str, args: list[str]) -> str:
    """Выполняет команду-заглушку.

    Args:
        command: Имя команды.
        args: Список аргументов.

    Returns:
        Строка с результатом выполнения.
    """
    if command in ("ls", "cd"):
        return f"Выполнена команда '{command}' с аргументами: {args}"
    return f"Команда не найдена: {command}"
