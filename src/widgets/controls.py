"""Модуль виджетов управления параметрами анимации."""

import tkinter as tk
from typing import Callable


class ControlPanel(tk.Frame):
    """Панель со слайдерами и кнопками для интерактивного управления."""

    def __init__(self, parent: tk.Widget, on_change_callback: Callable[[], None]) -> None:
        """Создает элементы управления.

        Args:
            parent: Родительский контейнер.
            on_change_callback: Функция, вызываемая при изменении параметров.
        """
        super().__init__(parent, bg="#1E1E1E", bd=2, relief=tk.GROOVE)
        self.on_change_callback: Callable[[], None] = on_change_callback

        # Слайдер для изменения коэффициента k (лепестки)
        tk.Label(self, text="Параметр K (Лепестки):", fg="white", bg="#1E1E1E").pack(anchor=tk.W, padx=5, pady=2)
        self.k_slider = tk.Scale(
            self, from_=1.0, to=12.0, resolution=0.1, orient=tk.HORIZONTAL,
            bg="#2E2E2E", fg="white", highlightbackground="#1E1E1E",
            command=lambda _: self.on_change_callback()
        )
        self.k_slider.set(5.0)
        self.k_slider.pack(fill=tk.X, padx=5, pady=5)

        # Слайдер для изменения максимального радиуса (размера)
        tk.Label(self, text="Размер розы (Радиус):", fg="white", bg="#1E1E1E").pack(anchor=tk.W, padx=5, pady=2)
        self.size_slider = tk.Scale(
            self, from_=50, to=250, resolution=5, orient=tk.HORIZONTAL,
            bg="#2E2E2E", fg="white", highlightbackground="#1E1E1E",
            command=lambda _: self.on_change_callback()
        )
        self.size_slider.set(180)
        self.size_slider.pack(fill=tk.X, padx=5, pady=5)

    def get_values(self) -> tuple[float, float]:
        """Возвращает текущие значения установленные на слайдерах."""
        return float(self.k_slider.get()), float(self.size_slider.get())
