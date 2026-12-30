"""A precision light scanner sweeps a narrow rainbow beam across a dark field."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class SpectrumScanner(Pattern):
    @classmethod
    def get_id(cls):
        return 180

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        span=max(1,n-1)
        for tick in range(115):
            phase=tick%(2*span); head=phase if phase<=span else 2*span-phase
            for i in range(n):
                d=abs(i-head)
                beam=max(0.0,1-d/max(2,n*0.12))**2
                set_pixel(strip,i,hsv(i/max(1,n)+tick*0.003,0.92,0.01+beam))
            frame(strip,0.02)
