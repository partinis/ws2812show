"""Organic chemical reaction bands evolve like a living digital organism."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class ReactionDiffusion(Pattern):
    @classmethod
    def get_id(cls):
        return 148

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        u = [0.0] * n
        v = [0.0] * n
        for j in range(0, n, max(1, n // 9)):
            v[j] = 1.0
        for tick in range(95):
            nu, nv = u[:], v[:]
            for i in range(n):
                left, right = (i - 1) % n, (i + 1) % n
                lap_u = u[left] + u[right] - 2 * u[i]
                lap_v = v[left] + v[right] - 2 * v[i]
                uvv = u[i] * v[i] * v[i]
                nu[i] = max(0.0, min(1.0, u[i] + 0.16 * lap_u - uvv + 0.035 * (1-u[i])))
                nv[i] = max(0.0, min(1.0, v[i] + 0.08 * lap_v + uvv - 0.055 * v[i]))
            u, v = nu, nv
            for i in range(n): set_pixel(strip, i, hsv(0.48 + 0.22 * v[i], 0.9, 0.08 + 0.92 * v[i]))
            frame(strip, 0.018)
