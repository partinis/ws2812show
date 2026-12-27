"""Crisp white and red emergency strobes in a repeating double-flash."""
from .pattern import Pattern
from ._helpers import BLACK, fill, set_pixel, frame, get_strip_length

class EmergencyFlash(Pattern):
    @classmethod
    def get_id(cls):
        return 39

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n:
            return
        half = max(1, n // 2)
        patterns = [(1, 0), (0, 0), (1, 0), (0, 0), (0, 1), (0, 0), (0, 1), (0, 0), (0, 0)]
        for tick in range(45):
            left_on, right_on = patterns[tick % len(patterns)]
            fill(strip, BLACK)
            for i in range(n):
                left = i < half
                if (left and left_on) or (not left and right_on):
                    set_pixel(strip, i, (255, 255, 238) if left else (255, 12, 0))
            frame(strip, 0.065)
