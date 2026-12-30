"""Angular shards of icy color slide and catch crisp white reflections."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class GlassShards(Pattern):
    @classmethod
    def get_id(cls):
        return 165

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        shards=[[random.randrange(n),random.randint(2,max(3,n//7)),random.random(),random.choice((-1,1))] for _ in range(max(4,n//12))]
        for tick in range(105):
            pixels=[(0,2,8)]*n
            for s in shards:
                p,w,hue,direction=s
                p=(p+direction*0.18)%n; s[0]=p
                start=int(p)
                for k in range(w):
                    q=(start+k)%n
                    c=hsv(hue+tick*0.001,0.5,0.35+0.45*abs(math.sin(tick*0.06+k*0.8)))
                    pixels[q]=add(pixels[q],c)
                pixels[start]=add(pixels[start],(110,140,175))
            for i,c in enumerate(pixels): set_pixel(strip,i,c)
            frame(strip,0.03)
