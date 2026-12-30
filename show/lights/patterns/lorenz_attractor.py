"""A chaotic Lorenz attractor traces shifting electric trajectories in color."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class LorenzAttractor(Pattern):
    @classmethod
    def get_id(cls):
        return 155

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        x,y,z=0.1,0.0,0.0
        points=[]
        for _ in range(900):
            dx=10*(y-x); dy=x*(28-z)-y; dz=x*y-(8/3)*z
            x+=dx*0.004; y+=dy*0.004; z+=dz*0.004
            points.append((x,y,z))
        lo=min(p[0] for p in points); hi=max(p[0] for p in points)
        for tick in range(95):
            pixels=[(0,0,2)]*n
            start=(tick*7)%len(points)
            for k in range(min(140,len(points))):
                q=points[(start+k)%len(points)]
                idx=int((q[0]-lo)/max(1e-6,hi-lo)*(n-1))
                c=hsv(0.52+k/180,0.85,max(0.08,1-k/170))
                pixels[idx]=add(pixels[idx],c)
            for i,c in enumerate(pixels): set_pixel(strip,i,c)
            frame(strip,0.022)
