"""Модель данных и математическая логика расчета полярной розы."""

import math
from typing import List, Tuple


class PolarRoseModel:
    """Класс для вычисления геометрии полярной розы."""

    def __init__(self) -> None:
        """Инициализирует базовые параметры розы."""
        self.k: float = 5.0  # Количество лепестков / коэффициент частоты
        self.max_petals: float = 200.0  # Текущий масштаб / радиус розы
        self.points_count: int = 400  # Плотность точек для плавной отрисовки

    def set_parameters(self, k: float, size: float) -> None:
        """Обновляет параметры розы при изменении слайдеров.

        Args:
            k: Коэффициент формы (количество лепестков).
            size: Максимальный радиус (размер).
        """
        self.k = k
        self.max_petals = size

    def calculate_points(self, center_x: int, center_y: int, completion: float) -> List[Tuple[float, float]]:
        """Вычисляет декартовы координаты точек розы на основе текущего шага анимации.

        Args:
            center_x: Координата X центра экрана.
            center_y: Координата Y центра экрана.
            completion: Доля завершенности отрисовки от 0.0 до 1.0 (для анимации).

        Returns:
            Список кортежей с координатами (x, y) для отрисовки линий.
        """
        points: List[Tuple[float, float]] = []
        # Определяем, до какого угла рисовать в зависимости от прогресса анимации
        # Для целой розы обычно достаточно 2 * pi (или 4 * pi, если k дробное)
        max_angle = 2 * math.pi * completion
        step = max_angle / self.points_count

        for i in range(self.points_count + 1):
            theta = i * step
            # Формула полярной розы: r = a * sin(k * theta)
            r = self.max_petals * math.sin(self.k * theta)

            # Перевод из полярной системы в декартову с масштабированием и сдвигом в центр
            x = center_x + r * math.cos(theta)
            y = center_y - r * math.sin(theta)  # Минус, так как ось Y в tkinter направлена вниз
            points.append((x, y))

        return points
