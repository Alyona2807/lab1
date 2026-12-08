"""Класс отрисовщика графических элементов на Canvas."""

import tkinter as tk
from typing import List, Tuple


class RoseRenderer:
    """Управляет отрисовкой математической модели на холсте."""

    def __init__(self, canvas: tk.Canvas) -> None:
        """Инициализирует отрисовщик.

        Args:
            canvas: Виджет холста tkinter, где будет происходить рисование.
        """
        self.canvas: tk.Canvas = canvas

    def clear(self) -> None:
        """Очищает холст перед каждым новым кадром."""
        self.canvas.delete("all")

    def draw_rose(self, points: List[Tuple[float, float]]) -> None:
        """Отрисовывает линии полярной розы по переданным координатам.

        Args:
            points: Список последовательных координат (x, y).
        """
        if len(points) < 2:
            return

        # Преобразуем список кортежей в плоский список координат [x1, y1, x2, y2, ...]
        flat_points: List[float] = []
        for x, y in points:
            flat_points.extend([x, y])

        # Рисуем плавную сглаженную линию розы яркого неонового цвета
        self.canvas.create_line(
            flat_points,
            fill="#00FFCC",
            width=2,
            smooth=True,
            tags="rose"
        )

    def draw_background_grid(self, width: int, height: int) -> None:
        """Рисует красивую фоновую координатную сетку для интерактивности."""
        cx, cy = width // 2, height // 2
        # Оси координат
        self.canvas.create_line(0, cy, width, cy, fill="#2C3E50", width=1)
        self.canvas.create_line(cx, 0, cx, height, fill="#2C3E50", width=1)
        # Концентрические окружности для ориентира полярной сетки (шаг 50 пикселей)
        for r in range(50, 300, 50):
            self.canvas.create_oval(cx - r, cy - r, cx + r, cy + r, outline="#1A252F", width=1)


