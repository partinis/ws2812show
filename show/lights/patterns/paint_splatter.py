"""Explosive paint splashes scatter saturated color droplets across the strip."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class PaintSplatter(Pattern):
    @classmethod
    def get_id(cls):
        return 173

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        stains=[0.0]*n; hues=[0.0]*n
        for tick in range(105):
            stains=[v*0.94 for v in stains]
            for _ in range(random.randint(1,max(2,n//25))):
                p=random.randrange(n); hue=random.random(); radius=random.randint(0,max(1,n//18))
                for k in range(-radius,radius+1):
                    q=(p+k)%n
                    if stains[q]<0.65: hues[q]=hue
                    stains[q]=max(stains[q],1-abs(k)/(radius+1))
            for i,v in enumerate(stains): set_pixel(strip,i,hsv(hues[i],0.92,v))
            frame(strip,0.03)
