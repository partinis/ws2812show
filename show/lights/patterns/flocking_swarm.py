"""A flock of colorful particles aligns and sweeps together like a murmuration."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class FlockingSwarm(Pattern):
    @classmethod
    def get_id(cls):
        return 151

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        count = max(5, min(24, n//4))
        boids = [[random.randrange(n), random.uniform(-1,1), random.random()] for _ in range(count)]
        for tick in range(100):
            for i in range(n): set_pixel(strip,i,(0,0,4))
            for b in boids:
                nearby = [o for o in boids if o is not b and min((o[0]-b[0])%n,(b[0]-o[0])%n) < max(3,n//9)]
                if nearby:
                    avg = sum(o[1] for o in nearby)/len(nearby)
                    b[1] = max(-1.6,min(1.6,b[1]*0.82+avg*0.18+random.uniform(-0.15,0.15)))
                b[0] = (b[0] + b[1] + 0.9) % n
                p = int(b[0])
                c = hsv(b[2]+tick*0.002,0.75,1)
                set_pixel(strip,p,c)
                set_pixel(strip,p-1,scale(c,0.18))
            frame(strip,0.025)
