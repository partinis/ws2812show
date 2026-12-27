"""Neon circuit traces illuminate in branching segments with traveling electrical pulses."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class NeonCircuit(Pattern):
    @classmethod
    def get_id(cls):
        return 95

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        segments = max(6, n // 5)
        for tick in range(130):
            for i in range(n):
                seg = i * segments // n
                local = (i * segments / n) % 1.0
                base = 0.025 + (0.07 if seg % 3 == 0 else 0.015)
                pulse_pos = (tick * (0.7 + (seg % 3) * 0.18) + seg * 2.7) % max(1, n)
                d = min(abs(i - pulse_pos), n - abs(i - pulse_pos))
                pulse = max(0.0, 1 - d / max(1.5, n * 0.045)) ** 3
                node = 0.35 if local < 0.08 and seg % 2 == 0 else 0.0
                set_pixel(strip, i, hsv(0.48 + (seg % 4) * 0.12, 0.8, min(1.0, base + pulse + node)))
            frame(strip, 0.03)
