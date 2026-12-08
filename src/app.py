
import tkinter as tk
from src.models.animation_model import PolarRoseModel
from src.renderers.renderer import RoseRenderer
from src.widgets.controls import ControlPanel



class App:
    """Класс приложения, реализующий паттерн MVC (Model-View-Controller)."""

    def __init__(self) -> None:
        """Инициализирует окно, модель, рендерер и элементы управления."""
        self.root = tk.Tk()
        self.root.title("Анимация Полярной Розы")
        self.root.geometry("1000x700")
        self.root.configure(bg="#111111")

        # Размеры области рисования
        self.canvas_width = 750
        self.canvas_height = 700

        # Инициализация компонентов архитектуры
        self.canvas = tk.Canvas(self.root, width=self.canvas_width, height=self.canvas_height, bg="#0A0A0A", bd=0, highlightthickness=0)
        self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        self.model = PolarRoseModel()
        self.renderer = RoseRenderer(self.canvas)
        self.controls = ControlPanel(self.root, on_change_callback=self.handle_param_change)
        self.controls.pack(side=tk.RIGHT, fill=tk.Y, padx=10, pady=10)

        # Переменные состояния анимации
        self.animation_completion = 0.0  # Прогресс от 0.0 до 1.0
        self.animation_speed = 0.01      # Скорость приращения за кадр

        # Запуск фонового обновления параметров со слайдеров при старте
        self.handle_param_change()

    def handle_param_change(self) -> None:
        """Событие: вызывается при изменении ползунков слайдеров."""
        k, size = self.controls.get_values()
        self.model.set_parameters(k, size)
        # При изменении параметров сбрасываем анимацию в начало для эффектной перерисовки
        self.animation_completion = 0.0

    def update_animation(self) -> None:
        """Главный итерационный цикл анимации (вызывается многократно)."""
        # Увеличиваем прогресс анимации, пока роза не нарисуется полностью
        if self.animation_completion < 1.0:
            self.animation_completion += self.animation_speed
            if self.animation_completion > 1.0:
                self.animation_completion = 1.0

        # Очистка и отрисовка нового кадра
        self.renderer.clear()
        self.renderer.draw_background_grid(self.canvas_width, self.canvas_height)

        # Вычисление точек по текущему прогрессу анимации
        cx = self.canvas_width // 2
        cy = self.canvas_height // 2
        points = self.model.calculate_points(cx, cy, self.animation_completion)

        # Передача точек на отрисовку
        self.renderer.draw_rose(points)

        # Планируем следующий кадр через ~16 миллисекунд (целевые 60 FPS)
        self.root.after(16, self.update_animation)

    def run(self) -> None:
        """Запускает выполнение программы и цикл отрисовки."""
        # Запускаем цикл анимации непосредственно перед входом в главный цикл tkinter
        self.root.after(16, self.update_animation)
        self.root.mainloop()
