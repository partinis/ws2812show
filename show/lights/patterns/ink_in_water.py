"""Colorful ink clouds blossom, curl and dissolve in a dark liquid environment."""
from .pattern import Pattern
import math
import random
from ._helpers import BLACK, hsv, rgb, scale, add, blend, set_pixel, fill, frame, get_strip_length


class InkInWater(Pattern):
    @classmethod
    def get_id(cls):
        return 172

    @classmethod
    def update(cls, strip, state):
        n = get_strip_length(strip)
        if not n: return
        blobs=[[random.randrange(n),random.random(),random.uniform(2,max(3,n*0.1))] for _ in range(5)]
        for tick in range(105):
            for i in range(n):
                energy=0.0; hue_acc=0.0
                for p,h,radius in blobs:
                    d=min(abs(i-p),n-abs(i-p))
                    a=math.exp(-(d*d)/(2*radius*radius))
                    energy+=a; hue_acc+=a*h
                hue=(hue_acc/max(0.0001,energy))%1
                set_pixel(strip,i,hsv(hue,0.88,min(1,energy*0.9)))
            frame(strip,0.03)
            for b in blobs:
                b[0]=(b[0]+random.uniform(-0.35,0.35))%n
                b[2]=max(1.5,b[2]*1.003)
            if tick%22==0: blobs[random.randrange(len(blobs))]=[random.randrange(n),random.random(),random.uniform(2,max(3,n*0.05))]
