"""Crystalline branches spread outward in icy blue-white geometric growth."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class CrystalGrowth(Pattern):
    @classmethod
    def get_id(cls):
        return 166

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        crystal=[0.0]*n
        for tick in range(105):
            for _ in range(max(1,n//40)):
                p=random.randrange(n)
                crystal[p]=1.0
            nxt=crystal[:]
            for i in range(n):
                neighbors=crystal[(i-1)%n]+crystal[(i+1)%n]
                if neighbors and random.random()<0.13: nxt[i]=max(nxt[i],min(1.0,neighbors*0.56))
                nxt[i]*=0.994
            crystal=nxt
            for i,v in enumerate(crystal):
                sparkle=max(0.0,math.sin(i*1.7+tick*0.21))**18
                set_pixel(strip,i,add(hsv(0.55,0.45,0.05+v*0.8),(int(90*sparkle),int(130*sparkle),int(180*sparkle))))
            frame(strip,0.03)
