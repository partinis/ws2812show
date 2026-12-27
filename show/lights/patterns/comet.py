"""A bright comet with a long, smoothly fading rainbow tail."""
from .pattern import Pattern
from ._helpers import BLACK, hsv, scale, set_pixel, frame, get_strip_length

class Comet(Pattern):
    @classmethod
    def get_id(cls):
        return 31

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n:
            return
        tail = max(12, n // 7)
        for tick in range(n + 100):
            head = tick % (n + tail) - tail
            for i in range(n):
                d = head - i
                if 0 <= d < tail:
                    c = scale(hsv(0.55 + tick * 0.006 - d * 0.004), (1 - d / tail) ** 1.8)
                else:
                    c = BLACK
                set_pixel(strip, i, c)
            frame(strip, 0.018)
