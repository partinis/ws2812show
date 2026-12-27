"""A deep-red heartbeat pulses twice, pauses, and repeats."""
from .pattern import Pattern
import math
from ._helpers import hsv, set_pixel, frame, get_strip_length

class Heartbeat(Pattern):
    @classmethod
    def get_id(cls):
        return 50

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n:
            return
        period = 54
        for tick in range(150):
            phase = tick % period
            pulse1 = max(0.0, 1 - abs(phase - 7) / 5)
            pulse2 = max(0.0, 1 - abs(phase - 17) / 4)
            beat = max(pulse1, pulse2 * 0.78)
            for i in range(n):
                x = i / max(1, n - 1)
                glow = 0.12 + 0.88 * beat * (0.75 + 0.25 * math.sin(x * 3.14))
                set_pixel(strip, i, hsv(0.99, 0.98, glow))
            frame(strip, 0.03)
