"""Bright cosmic particles streak through a deep-space field, leaving fading ion trails."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class CosmicRay(Pattern):
    @classmethod
    def get_id(cls):
        return 58

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        pixels = [BLACK] * n
        rays = []
        for tick in range(125):
            pixels = [scale(c, 0.72) for c in pixels]
            if random.random() < 0.42:
                rays.append([random.uniform(-8, 0), random.choice((-1, 1)) * random.uniform(1.4, 3.2), random.uniform(0.65, 1.0), random.random()])
            alive = []
            for ray in rays:
                pos, vel, power, hue = ray
                head = int(pos)
                for k in range(6):
                    p = head - int(math.copysign(k, vel))
                    if 0 <= p < n:
                        pixels[p] = add(pixels[p], hsv(hue, 0.45, power * (1 - k / 6)))
                ray[0] += vel
                if -8 <= ray[0] <= n + 8:
                    alive.append(ray)
            rays = alive
            for i, c in enumerate(pixels): set_pixel(strip, i, c)
            frame(strip, 0.025)
