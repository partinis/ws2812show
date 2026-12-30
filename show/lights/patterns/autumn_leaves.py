"""Amber, scarlet and golden leaves tumble gently along a warm autumn breeze."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class AutumnLeaves(Pattern):
    @classmethod
    def get_id(cls):
        return 131

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        leaves = [[random.uniform(-4, n), random.uniform(0.2, 0.8), random.random() * 6.28] for _ in range(max(8, n // 14))]
        for tick in range(100):
            pix = [(9, 2, 0)] * n
            for leaf in leaves:
                leaf[0] += leaf[1] + 0.2 * math.sin(leaf[2])
                leaf[2] += 0.22
                if leaf[0] > n + 1: leaf[0] = -random.uniform(1, n * 0.3)
                p = int(leaf[0])
                if 0 <= p < n:
                    pix[p] = add(pix[p], hsv(0.035 + 0.075 * abs(math.sin(leaf[2])), 0.92, 0.9))
            for i, c in enumerate(pix): set_pixel(strip, i, c)
            frame(strip, 0.04)
