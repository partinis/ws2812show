"""Quantum probability waves flicker through a tunnel of shifting blue-violet light."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class QuantumTunnel(Pattern):
    @classmethod
    def get_id(cls):
        return 190

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(110):
            t=tick*0.055
            for i in range(n):
                x=i/max(1,n-1)
                prob=(math.sin(x*29+t*1.4)**2)*(math.cos(x*11-t*0.8)**2)
                envelope=0.3+0.7*math.sin(math.pi*x)
                set_pixel(strip,i,hsv(0.62+0.12*math.sin(t+x*4),0.9,0.04+0.96*prob*envelope))
            frame(strip,0.024)
