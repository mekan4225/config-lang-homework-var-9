"""Точка входа в приложение."""
import argparse
import tkinter as tk

try:
    from src.gui import EmulatorGUI
    from src.vfs import VFS
except ImportError:
    from gui import EmulatorGUI
    from vfs import VFS


def parse_args() -> argparse.Namespace:
    """Парсит аргументы командной строки."""
    parser = argparse.ArgumentParser(
        description="Эмулятор командной строки (Вариант 9)"
    )
    parser.add_argument(
        "--vfs", type=str, default="", help="Путь к расположению VFS"
    )
    parser.add_argument(
        "--log", type=str, default="", help="Путь к лог-файлу"
    )
    parser.add_argument(
        "--script", type=str, default="", help="Путь к стартовому скрипту"
    )
    return parser.parse_args()


def main() -> None:
    """Запускает приложение."""
    args = parse_args()
    
    print("--- Отладочный вывод параметров ---")
    print(f"Путь к VFS: {args.vfs or 'не задан'}")
    print(f"Путь к лог-файлу: {args.log or 'не задан'}")
    print(f"Путь к скрипту: {args.script or 'не задан'}")
    print("-----------------------------------")

    # Загружаем VFS
    vfs = VFS(args.vfs)
    vfs_name = args.vfs if args.vfs else "default_vfs"

    root = tk.Tk()
    EmulatorGUI(
        root, 
        vfs_name=vfs_name,
        vfs_path=args.vfs, 
        log_path=args.log, 
        script_path=args.script,
        vfs_instance=vfs
    )
    root.mainloop()


if __name__ == "__main__":
    main()
