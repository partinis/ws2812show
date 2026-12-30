"""A reactor-like flash builds to brilliant white before cooling into radioactive green."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class NuclearPulse(Pattern):
    @classmethod
    def get_id(cls):
        return 186

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(110):
            phase=tick%60
            power=min(1,phase/18) if phase<18 else max(0,1-(phase-18)/42)
            for i in range(n):
                x=i/max(1,n-1)
                flicker=0.86+0.14*math.sin(i*1.7+tick*0.4)
                hue=0.27-0.08*power
                set_pixel(strip,i,hsv(hue,0.92,min(1,power*flicker)))
            frame(strip,0.03)
