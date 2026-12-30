"""Golden pollen specks drift and bob through a warm springtime glow."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class PollenDance(Pattern):
    @classmethod
    def get_id(cls):
        return 206

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        pollen=[[random.randrange(n),random.random()*6.28,random.uniform(0.02,0.08)] for _ in range(max(8,n//8))]
        for tick in range(110):
            pixels=[(2,2,0)]*n
            for p in pollen:
                p[1]+=p[2]
                p[0]=(p[0]+0.12*math.sin(p[1]))%n
                idx=int(p[0]); c=hsv(0.12+0.035*math.sin(p[1]),0.72,0.5+0.5*math.sin(p[1])**2)
                pixels[idx]=add(pixels[idx],c)
            for i,c in enumerate(pixels): set_pixel(strip,i,c)
            frame(strip,0.03)
