"""Модуль для парсинга ввода пользователя."""
import shlex


def parse_input(raw_input: str) -> list[str]:
    """Разбирает строку ввода на команду и аргументы.

    Корректно обрабатывает аргументы в кавычках.

    Args:
        raw_input: Сырая строка, введенная пользователем.

    Returns:
        Список токенов (команда и аргументы).

    Raises:
        ValueError: Если кавычки не закрыты.
    """
    try:
        return shlex.split(raw_input)
    except ValueError as error:
        raise ValueError(f"Ошибка парсинга: {error}") from error
