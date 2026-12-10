"""Точка входа в приложение."""
import tkinter as tk

try:
    from src.gui import EmulatorGUI
except ImportError:
    from gui import EmulatorGUI


def main() -> None:
    """Запускает приложение."""
    root = tk.Tk()
    EmulatorGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
