"""A brilliant rotating beacon sweeps a narrow beam around a dark circular field."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class BeaconSweep(Pattern):
    @classmethod
    def get_id(cls):
        return 91

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(135):
            head = (tick * 2.15) % n
            for i in range(n):
                d = (head - i) % n
                beam = max(0.0, 1.0 - d / max(2.0, n * 0.22)) ** 2
                glow = 0.015 + 0.42 * beam
                set_pixel(strip, i, hsv(0.02 + d / max(1, n) * 0.12, 0.82, glow))
            set_pixel(strip, int(head), (255, 245, 220))
            frame(strip, 0.025)
