"""Clockwork gears turn in interlocking golden and bronze light patterns."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class Clockwork(Pattern):
    @classmethod
    def get_id(cls):
        return 183

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        for tick in range(110):
            t=tick*0.06
            for i in range(n):
                x=i/max(1,n-1)
                gear1=math.sin(x*19+t)
                gear2=math.sin(x*31-t*0.72+1.4)
                teeth=max(0.0,math.cos(gear1*4+gear2*2))**8
                set_pixel(strip,i,hsv(0.09+0.045*gear2,0.82,0.12+0.55*teeth+0.22*(gear1+1)/2))
            frame(strip,0.03)
