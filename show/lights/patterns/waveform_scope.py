"""A bright oscilloscope trace draws a moving waveform across a dark display."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class WaveformScope(Pattern):
    @classmethod
    def get_id(cls):
        return 103

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(100):
            t = tick * 0.11
            for i in range(n):
                x = i / max(1, n - 1)
                wave = 0.5 + 0.36 * math.sin(x * 12.5 - t) + 0.12 * math.sin(x * 27 + t * 1.7)
                trace = abs(wave - 0.5)
                set_pixel(strip, i, hsv(0.34 + 0.08 * math.sin(t + x * 3), 0.62, 0.035 + 0.965 * max(0.0, 1 - trace / 0.055)))
            frame(strip, 0.025)
