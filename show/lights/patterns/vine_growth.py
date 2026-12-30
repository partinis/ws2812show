"""Emerald vines appear to grow and branch in a slowly unfolding botanical display."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class VineGrowth(Pattern):
    @classmethod
    def get_id(cls):
        return 207

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        vine=[0.0]*n
        for tick in range(110):
            if tick%3==0:
                p=random.randrange(n); vine[p]=1.0
            nxt=vine[:]
            for i in range(n):
                if vine[i]>0.15:
                    for q in ((i-1)%n,(i+1)%n):
                        if random.random()<0.09: nxt[q]=max(nxt[q],vine[i]*0.86)
                nxt[i]*=0.992
            vine=nxt
            for i,v in enumerate(vine):
                leaf=max(0.0,math.sin(i*0.7+tick*0.1))**12
                set_pixel(strip,i,add(hsv(0.28+0.08*math.sin(i*0.08),0.9,0.04+v*0.9),(int(25*leaf),int(80*leaf),int(8*leaf))))
            frame(strip,0.03)
