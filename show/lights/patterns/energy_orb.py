"""Glowing energy spheres glide along the strip with bright cores and soft halos."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class EnergyOrb(Pattern):
    @classmethod
    def get_id(cls):
        return 64

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(130):
            for i in range(n):
                glow = 0.008
                for j, speed in enumerate((0.72, -0.51, 0.34)):
                    center = (tick * speed + j * n / 3) % n
                    d = min(abs(i - center), n - abs(i - center))
                    glow += math.exp(-(d * d) / max(2.0, (n * 0.035) ** 2)) * (0.8 if j == 0 else 0.55)
                color = hsv(0.53 + 0.19 * math.sin(tick * 0.045 + i * 0.02), 0.78, min(1.0, glow))
                set_pixel(strip, i, color)
            frame(strip, 0.025)
