"""A thermal-camera sweep reveals hot spots in a vivid false-color palette."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class InfraredScan(Pattern):
    @classmethod
    def get_id(cls):
        return 178

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        heat=[random.random()*0.3 for _ in range(n)]
        for tick in range(105):
            for i in range(n): heat[i]=max(0,min(1,heat[i]*0.94+random.uniform(-0.025,0.035)))
            if tick%4==0:
                p=random.randrange(n)
                for k in range(-max(1,n//12),max(1,n//12)+1): heat[(p+k)%n]=min(1,heat[(p+k)%n]+0.18)
            for i,v in enumerate(heat): set_pixel(strip,i,hsv(0.68-0.68*v,0.98,0.12+0.88*v))
            frame(strip,0.03)
