"""Soft watercolor pigments diffuse and blend into beautiful pastel clouds."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class WatercolorBleed(Pattern):
    @classmethod
    def get_id(cls):
        return 171

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        colors=[0.91,0.08,0.48,0.56,0.72]
        field=[random.randrange(len(colors)) for _ in range(n)]
        for tick in range(105):
            for i in range(n):
                drift=math.sin(i*0.13+tick*0.05)
                idx=int((field[i]+0.12*drift+len(colors))%len(colors))
                amt=0.55+0.35*math.sin(tick*0.035+i*0.06)
                set_pixel(strip,i,hsv(colors[idx],0.38,amt))
            frame(strip,0.03)
            if tick%12==0:
                for i in range(n):
                    if random.random()<0.25: field[i]=random.randrange(len(colors))
