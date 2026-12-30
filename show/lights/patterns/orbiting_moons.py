"""Soft lunar phases circle a dark sky with silver-blue illumination."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class OrbitingMoons(Pattern):
    @classmethod
    def get_id(cls):
        return 202

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(110):
            for i in range(n):
                x=i/max(1,n-1)
                phase=tick*0.045+x*math.pi*2
                lit=max(0.0,math.cos(phase))**3
                halo=max(0.0,math.cos(phase-0.22))**8
                set_pixel(strip,i,add((0,0,8),hsv(0.58,0.18,lit*0.82+halo*0.18)))
            frame(strip,0.03)
