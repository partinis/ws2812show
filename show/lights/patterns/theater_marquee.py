"""Classic theater marquee bulbs chase around the strip in rich colors."""
from .pattern import Pattern
from ._helpers import BLACK, hsv, set_pixel, frame, get_strip_length

class TheaterMarquee(Pattern):
    @classmethod
    def get_id(cls):
        return 40

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n:
            return
        spacing = max(3, n // 18)
        for tick in range(150):
            for i in range(n):
                phase = (i + tick * 2) % spacing
                if phase == 0:
                    c = hsv((i / max(1, n) + tick * 0.008) % 1, 0.85, 1.0)
                elif phase == 1:
                    c = hsv((i / max(1, n) + tick * 0.008) % 1, 0.9, 0.16)
                else:
                    c = (2, 1, 5)
                set_pixel(strip, i, c)
            frame(strip, 0.025)
