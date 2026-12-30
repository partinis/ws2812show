"""Colorful percussion-like bars strike in alternating patterns and rapid rolls."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class RhythmSticks(Pattern):
    @classmethod
    def get_id(cls):
        return 196

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(110):
            hit=(tick%16 in (0,3,7,8,11,15))
            for i in range(n):
                segment=i//max(1,n//6)
                accent=hit and ((segment+tick//4)%3==0)
                level=1.0 if accent else 0.07+0.12*(0.5+0.5*math.sin(tick*0.16+i*0.3))
                set_pixel(strip,i,hsv((segment/6+tick*0.002)%1,0.9,level))
            frame(strip,0.025)
