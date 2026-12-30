"""Golden fountains spray sparkling particles upward from several launch points."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class FireworkFountain(Pattern):
    @classmethod
    def get_id(cls):
        return 201

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        sparks=[]
        for tick in range(110):
            pixels=[(0,0,0)]*n
            if tick%5==0:
                for _ in range(max(2,n//18)):
                    sparks.append([random.randrange(n),random.uniform(0.5,2.2),random.randint(4,11)])
            alive=[]
            for s in sparks:
                p,v,life=s
                for k in range(life):
                    q=int(p-k*v*0.35)
                    if 0<=q<n: pixels[q]=add(pixels[q],hsv(0.08-k*0.004,0.55,max(0,1-k/life)))
                s[0]+=random.choice((-1,1))*random.uniform(0.2,1.1); s[1]*=0.92; s[2]-=1
                if s[2]>0 and 0<=s[0]<n: alive.append(s)
            sparks=alive
            for i,c in enumerate(pixels): set_pixel(strip,i,c)
            frame(strip,0.025)
