"""A dark stormy sky erupts in irregular white-blue lightning flashes."""
from .pattern import Pattern
import random
from ._helpers import BLACK, scale, set_pixel, frame, get_strip_length

class LightningStorm(Pattern):
    @classmethod
    def get_id(cls):
        return 53

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n:
            return
        for tick in range(130):
            base = [scale((8, 14, 42), 1.0) for _ in range(n)]
            flash = random.random() < 0.16
            if flash:
                start = random.randrange(n)
                width = random.randint(2, max(3, n // 9))
                intensity = random.uniform(0.55, 1.0)
                for i in range(max(0, start - width), min(n, start + width + 1)):
                    falloff = 1 - abs(i - start) / (width + 1)
                    base[i] = (int(180 * intensity * falloff), int(210 * intensity * falloff), 255)
                if random.random() < 0.65:
                    branch = max(0, min(n - 1, start + random.randint(-width * 2, width * 2)))
                    base[branch] = (210, 230, 255)
            for i, c in enumerate(base):
                set_pixel(strip, i, c)
            frame(strip, random.choice((0.025, 0.035, 0.055)))
