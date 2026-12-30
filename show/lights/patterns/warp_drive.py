"""Star-like streaks stretch toward the viewer in a high-speed warp-drive effect."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class WarpDrive(Pattern):
    @classmethod
    def get_id(cls):
        return 187

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        streaks=[[random.uniform(0,n),random.uniform(0.7,2.8),random.random()] for _ in range(max(5,n//10))]
        for tick in range(110):
            pixels=[(0,0,3)]*n
            for s in streaks:
                p,speed,hue=s
                p+=speed
                if p>=n+8: p=-random.uniform(0,8); hue=random.random(); speed=random.uniform(0.7,2.8)
                s[:]=[p,speed,hue]
                for k in range(5):
                    q=int(p)-k
                    if 0<=q<n: pixels[q]=add(pixels[q],hsv(hue,0.7,max(0,1-k/5)))
            for i,c in enumerate(pixels): set_pixel(strip,i,c)
            frame(strip,0.02)
