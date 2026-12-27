"""Short and long pulses send a repeating colorful Morse-inspired signal down the strip."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class ColorMorse(Pattern):
    @classmethod
    def get_id(cls):
        return 90

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        sequence = (1, 1, 1, 0, 1, 0, 1, 1, 1, 0, 0, 0, 1, 1, 1)
        for tick in range(135):
            step = (tick // 5) % len(sequence)
            on = sequence[step]
            hue = (step / len(sequence) + tick * 0.002) % 1.0
            brightness = 0.95 if on else 0.015
            for i in range(n):
                edge = 0.75 + 0.25 * math.sin(i * 0.08 + tick * 0.04)
                set_pixel(strip, i, hsv(hue + i * 0.001, 0.82, brightness * edge))
            frame(strip, 0.035)
