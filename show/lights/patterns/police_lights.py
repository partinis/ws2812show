"""Bold red/blue patrol flashes with alternating sides and dark gaps."""
from .pattern import Pattern
from ._helpers import BLACK, fill, set_pixel, frame, get_strip_length

class PoliceLights(Pattern):
    @classmethod
    def get_id(cls):
        return 38

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n:
            return
        split = n // 2
        sequence = [(255, 0, 0), (0, 0, 255), BLACK, (255, 0, 0), (0, 0, 255), BLACK]
        for tick in range(42):
            c = sequence[tick % len(sequence)]
            other = sequence[(tick + 2) % len(sequence)]
            fill(strip, BLACK)
            for i in range(split):
                set_pixel(strip, i, c)
            for i in range(split, n):
                set_pixel(strip, i, other)
            frame(strip, 0.075)
