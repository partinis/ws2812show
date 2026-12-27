"""Festive red, white and evergreen diagonal bands scroll continuously."""
from .pattern import Pattern
from ._helpers import set_pixel, frame, get_strip_length

class CandyCane(Pattern):
    @classmethod
    def get_id(cls):
        return 49

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n:
            return
        colors = [(235, 8, 24), (255, 255, 245), (0, 110, 45), (255, 255, 245)]
        band = max(4, n // 16)
        for tick in range(150):
            for i in range(n):
                idx = ((i + tick * 2) // band) % len(colors)
                set_pixel(strip, i, colors[idx])
            frame(strip, 0.028)
