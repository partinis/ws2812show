"""An evolving spotted pattern pulses in warm coral and cool aqua."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class TuringSpots(Pattern):
    @classmethod
    def get_id(cls):
        return 150

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        field = [random.random()*0.22 for _ in range(n)]
        for tick in range(100):
            nxt = field[:]
            for i in range(n):
                l, r = field[(i-1)%n], field[(i+1)%n]
                nxt[i] = max(0.0, min(1.0, field[i] + 0.13*(l+r-2*field[i]) + 0.12*field[i]*(1-field[i])*(field[i]-0.42)))
            field = nxt
            for i, v in enumerate(field): set_pixel(strip, i, blend(hsv(0.52,0.8,0.07), hsv(0.96,0.7,1), v**1.5))
            frame(strip,0.02)
