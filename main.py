import math
from datetime import datetime

from kivy.app import App
from kivy.clock import Clock
from kivy.core.text import Label as CoreLabel
from kivy.graphics import Color, Ellipse, Line, Rectangle
from kivy.uix.widget import Widget


class AnalogClock(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self._textures = {}
        self.bind(pos=self.redraw, size=self.redraw)
        Clock.schedule_interval(self.redraw, 1 / 30)  # trotteuse fluide

    @staticmethod
    def point(cx, cy, r, frac):
        """Point sur un cercle ; frac = fraction de tour depuis 12h (sens horaire)."""
        a = math.pi / 2 - 2 * math.pi * frac
        return cx + r * math.cos(a), cy + r * math.sin(a)

    def number_texture(self, n, size):
        key = (n, size)
        if key not in self._textures:
            label = CoreLabel(text=str(n), font_size=size, bold=True)
            label.refresh()
            self._textures[key] = label.texture
        return self._textures[key]

    def redraw(self, *args):
        self.canvas.clear()
        cx, cy = self.center_x, self.center_y
        radius = min(self.width, self.height) * 0.45
        if radius <= 0:
            return

        now = datetime.now()
        sec = now.second + now.microsecond / 1e6
        minute = now.minute + sec / 60
        hour = (now.hour % 12) + minute / 60

        with self.canvas:
            # Cadran
            Color(0.1, 0.1, 0.12, 1)
            Ellipse(pos=(cx - radius, cy - radius), size=(radius * 2, radius * 2))
            Color(0.9, 0.9, 0.9, 1)
            Line(circle=(cx, cy, radius), width=3)

            # Graduations
            for i in range(60):
                frac = i / 60
                if i % 5 == 0:
                    p1 = self.point(cx, cy, radius * 0.88, frac)
                    width = 2.5
                else:
                    p1 = self.point(cx, cy, radius * 0.94, frac)
                    width = 1
                p2 = self.point(cx, cy, radius * 0.98, frac)
                Color(0.9, 0.9, 0.9, 1)
                Line(points=[*p1, *p2], width=width)

            # Chiffres
            font_size = max(12, int(radius * 0.14))
            for n in range(1, 13):
                x, y = self.point(cx, cy, radius * 0.75, n / 12)
                tex = self.number_texture(n, font_size)
                w, h = tex.size
                Color(1, 1, 1, 1)
                Rectangle(texture=tex, pos=(x - w / 2, y - h / 2), size=(w, h))

            # Aiguille des heures
            Color(0.95, 0.95, 0.95, 1)
            Line(points=[cx, cy, *self.point(cx, cy, radius * 0.5, hour / 12)],
                 width=5, cap="round")

            # Aiguille des minutes
            Color(0.8, 0.85, 1, 1)
            Line(points=[cx, cy, *self.point(cx, cy, radius * 0.75, minute / 60)],
                 width=3.5, cap="round")

            # Trotteuse (avec petit contrepoids)
            Color(1, 0.25, 0.25, 1)
            tail = self.point(cx, cy, radius * 0.15, sec / 60 + 0.5)
            tip = self.point(cx, cy, radius * 0.85, sec / 60)
            Line(points=[*tail, *tip], width=1.5, cap="round")

            # Centre
            Ellipse(pos=(cx - 7, cy - 7), size=(14, 14))


class ClockApp(App):
    title = "Horloge analogique"

    def build(self):
        return AnalogClock()


if __name__ == "__main__":
    ClockApp().run()
                 
