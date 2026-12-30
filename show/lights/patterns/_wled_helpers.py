"""Small RGB and strip compatibility helpers used by WLED pattern adaptations."""
import colorsys
BLACK=(0,0,0)
def clamp(x): return max(0,min(255,int(x)))
def rgb(r,g,b): return (clamp(r),clamp(g),clamp(b))
def hsv(h,s=1.0,v=1.0):
    r,g,b=colorsys.hsv_to_rgb(h%1.0,max(0,min(1,s)),max(0,min(1,v)))
    return rgb(r*255,g*255,b*255)
def add(a,b): return rgb(a[0]+b[0],a[1]+b[1],a[2]+b[2])
def scale(c,v): return rgb(c[0]*v,c[1]*v,c[2]*v)
def read_color(state,name,default):
    try:
        c=getattr(state,name)
        if isinstance(c,(tuple,list)) and len(c)>=3: return rgb(c[0],c[1],c[2])
    except Exception: pass
    return default
def set_pixel(strip,i,c):
    n=len(strip)
    if not n: return
    i%=n; c=rgb(*c)
    try: strip[i]=c; return
    except Exception: pass
    fn=getattr(strip,'setPixelColor',None)
    if callable(fn): fn(i,(c[0]<<16)|(c[1]<<8)|c[2])
def show(strip):
    fn=getattr(strip,'show',None)
    if callable(fn): fn()
