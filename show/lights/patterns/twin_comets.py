"""Two contrasting comets sweep past one another from opposite ends."""
from .pattern import Pattern
from ._helpers import BLACK, hsv, scale, set_pixel, frame, get_strip_length

class TwinComets(Pattern):
    @classmethod
    def get_id(cls):
        return 32

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n:
            return
        tail = max(8, n // 12)
        for tick in range(n + 80):
            a = tick % (n + tail) - tail
            b = n - 1 - a
            colors = [BLACK for _ in range(n)]
            for head, hue in ((a, 0.02), (b, 0.55)):
                for d in range(tail):
                    p = head - d if head <= n // 2 else head + d
                    if 0 <= p < n:
                        colors[p] = scale(hsv(hue), (1 - d / tail) ** 1.7)
            for i, c in enumerate(colors):
                set_pixel(strip, i, c)
            frame(strip, 0.02)
