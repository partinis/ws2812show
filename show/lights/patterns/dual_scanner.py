"""Two mirrored scanner eyes glide back and forth with soft side glows."""
from .pattern import Pattern
from ._helpers import BLACK, hsv, scale, set_pixel, frame, get_strip_length

class DualScanner(Pattern):
    @classmethod
    def get_id(cls):
        return 51

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n:
            return
        width = max(2, n // 24)
        span = max(1, n - 1)
        for tick in range(160):
            phase = tick % (2 * span)
            head = phase if phase <= span else 2 * span - phase
            other = span - head
            for i in range(n):
                d1, d2 = abs(i - head), abs(i - other)
                v1 = max(0.0, 1 - d1 / width)
                v2 = max(0.0, 1 - d2 / width)
                c1 = scale(hsv(0.0), v1 ** 2)
                c2 = scale(hsv(0.55), v2 ** 2)
                set_pixel(strip, i, tuple(min(255, c1[k] + c2[k]) for k in range(3)))
            frame(strip, 0.02)
