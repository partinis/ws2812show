"""A swarm of bright particles jitters in a mesmerizing microscopic dance."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class BrownianParticles(Pattern):
    @classmethod
    def get_id(cls):
        return 152

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        particles = [[random.randrange(n),random.random()] for _ in range(max(8,n//7))]
        for tick in range(100):
            pixels=[(0,0,2)]*n
            for p in particles:
                p[0]=(p[0]+random.choice((-2,-1,0,1,2)))%n
                p[1]=(p[1]+random.uniform(-0.035,0.035))%1
                idx=int(p[0]); c=hsv(p[1],0.85,0.95)
                pixels[idx]=add(pixels[idx],c)
            for i,c in enumerate(pixels): set_pixel(strip,i,c)
            frame(strip,0.025)
