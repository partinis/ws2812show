"""A field of stars accelerates into streaks during a colorful hyperspace jump."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class HyperspaceStars(Pattern):
    @classmethod
    def get_id(cls):
        return 188

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        stars=[[random.random(),random.random(),random.random()] for _ in range(max(10,n//4))]
        for tick in range(110):
            pixels=[(0,0,2)]*n
            speed=0.01+0.002*(tick%45)
            for s in stars:
                s[0]+=speed*(0.6+s[1]*1.6)
                if s[0]>1: s[:]=[0,random.random(),random.random()]
                p=int(s[0]*(n-1)); tail=max(1,int(s[1]*5))
                for k in range(tail):
                    q=p-k
                    if 0<=q<n: pixels[q]=add(pixels[q],hsv(s[2]+0.55,0.25,max(0,1-k/tail)))
            for i,c in enumerate(pixels): set_pixel(strip,i,c)
            frame(strip,0.022)
