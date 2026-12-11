"""Графический интерфейс эмулятора (Tkinter)."""
import tkinter as tk
from tkinter import ttk

try:
    from src.parser import parse_input
    from src.commands import execute_stub
    from src.logger import EventLogger
except ImportError:
    from parser import parse_input
    from commands import execute_stub
    from logger import EventLogger

# Константы (чтобы не было "магических чисел" по правилам)
WINDOW_WIDTH = 600
WINDOW_HEIGHT = 400
DEFAULT_VFS_NAME = "default_vfs"


class EmulatorGUI:
    """Класс графического интерфейса эмулятора."""

    def __init__(
        self, 
        root: tk.Tk, 
        vfs_name: str = DEFAULT_VFS_NAME,
        vfs_path: str = "",
        log_path: str = "",
        script_path: str = "",
        vfs_instance=None
    ) -> None:
        """Инициализирует окно и виджеты.

        Args:
            root: Главное окно Tkinter.
            vfs_name: Имя текущей VFS.
            vfs_path: Путь к физическому расположению VFS.
            log_path: Путь к лог-файлу.
            script_path: Путь к стартовому скрипту.
            vfs_instance: Экземпляр загруженной VFS.
        """
        self.root = root
        self.vfs_name = vfs_name
        self.vfs_path = vfs_path
        self.log_path = log_path
        self.vfs = vfs_instance
        self.logger = EventLogger(log_path)

        self.root.title(f"Эмулятор - VFS: {self.vfs_name}")
        self.root.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")

        self._setup_ui()
        
        if script_path:
            self.root.after(500, lambda: self._run_script(script_path))

    def _setup_ui(self) -> None:
        """Создает элементы интерфейса."""
        self.output_text = tk.Text(
            self.root, state=tk.DISABLED, wrap=tk.WORD, bg="black", fg="white"
        )
        self.output_text.pack(expand=True, fill=tk.BOTH, padx=5, pady=5)

        input_frame = tk.Frame(self.root, bg="gray")
        input_frame.pack(fill=tk.X, padx=5, pady=(0, 5))

        self.input_var = tk.StringVar()
        self.entry = ttk.Entry(input_frame, textvariable=self.input_var)
        self.entry.pack(fill=tk.X, padx=2, pady=2)
        self.entry.bind("<Return>", self._on_enter)
        self.entry.focus()

    def _append_output(self, text: str) -> None:
        """Добавляет текст в область вывода."""
        self.output_text.config(state=tk.NORMAL)
        self.output_text.insert(tk.END, text + "\n")
        self.output_text.see(tk.END)
        self.output_text.config(state=tk.DISABLED)

    def _run_script(self, script_path: str) -> None:
        """Выполняет команды из стартового скрипта."""
        try:
            with open(script_path, "r", encoding="utf-8") as file:
                for line in file:
                    cmd = line.strip()
                    if cmd:
                        self._append_output(f"~$ {cmd}")
                        self._process_command(cmd)
        except FileNotFoundError:
            error_msg = f"Ошибка: файл скрипта '{script_path}' не найден"
            self._append_output(error_msg)
            self.logger.log("startup_script", error_msg)

    def _on_enter(self, event: tk.Event) -> None:
        """Обрабатывает нажатие клавиши Enter."""
        raw_input = self.input_var.get()
        self.input_var.set("")
        if not raw_input.strip():
            return
        self._append_output(f"~$ {raw_input}")
        self._process_command(raw_input)

    def _process_command(self, raw_input: str) -> None:
        """Выполняет введенную команду."""
        try:
            tokens = parse_input(raw_input)
        except ValueError as error:
            self._append_output(str(error))
            self.logger.log(raw_input, str(error))
            return

        if not tokens:
            return

        command = tokens[0]
        args = tokens[1:]

        if command == "exit":
            self.root.quit()
        elif command == "conf-dump":
            self._append_output(f"vfs_path={self.vfs_path}")
            self._append_output(f"log_path={self.log_path}")
            self._append_output(f"vfs_name={self.vfs_name}")
            self.logger.log(raw_input)
        elif command == "vfs-save":
            if not args:
                self._append_output("Ошибка: укажите путь для сохранения")
            else:
                try:
                    self.vfs.save_to_disk(args[0])
                    self._append_output(f"VFS успешно сохранена в {args[0]}")
                    self.logger.log(raw_input)
                except Exception as error:
                    self._append_output(f"Ошибка сохранения: {error}")
                    self.logger.log(raw_input, str(error))
        else:
            result = execute_stub(command, args)
            self._append_output(result)
            
            if command not in ("ls", "cd"):
                self.logger.log(raw_input, "Команда не найдена")
            else:
                self.logger.log(raw_input)
