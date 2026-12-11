"""Модуль для логирования событий в формате XML."""
import datetime
import xml.etree.ElementTree as ET


class EventLogger:
    """Класс для записи событий в XML-файл."""

    def __init__(self, log_path: str) -> None:
        """Инициализирует логгер.

        Args:
            log_path: Путь к файлу лога.
        """
        self.log_path = log_path
        if self.log_path:
            self.root = ET.Element("logs")
            self._save()

    def _save(self) -> None:
        """Сохраняет текущее дерево XML на диск."""
        if not self.log_path:
            return
        tree = ET.ElementTree(self.root)
        try:
            tree.write(self.log_path, encoding="utf-8", xml_declaration=True)
        except OSError:
            pass

    def log(self, command: str, error: str = "") -> None:
        """Добавляет запись о событии.

        Args:
            command: Введенная команда.
            error: Текст ошибки (если есть).
        """
        if not self.log_path:
            return
        event = ET.SubElement(self.root, "event")
        time_str = datetime.datetime.now().isoformat()
        event.set("time", time_str)
        
        cmd_el = ET.SubElement(event, "command")
        cmd_el.text = command
        
        if error:
            err_el = ET.SubElement(event, "error")
            err_el.text = error
            
        self._save()
