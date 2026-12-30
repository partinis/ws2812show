"""Procedural WLED-inspired Python effect renderer.

This is an original 1D adaptation layer; it does not embed WLED's C++ source.
"""
import math, random, time
from ._wled_helpers import *


def _get_attr(obj, names, default=None):
    for name in names:
        try:
            value = getattr(obj, name)
            if value is not None: return value
        except Exception: pass
    return default


def _audio_level(state, t, rng):
    """Use optional controller audio fields, otherwise generate an animated fallback."""
    v = _get_attr(state, ('audio_level','volume','sound_level','audioVolume'), None)
    try:
        if v is not None: return max(0.0, min(1.0, float(v) / (255.0 if float(v) > 1 else 1.0)))
    except Exception: pass
    bins = _get_attr(state, ('fft','fft_bins','frequency_bins','audio_bins'), None)
    if bins is not None:
        try:
            vals = [max(0.0, float(x)) for x in bins]
            return max(0.0, min(1.0, (sum(vals) / max(1,len(vals))) / (255.0 if max(vals or [0]) > 1 else 1.0)))
        except Exception: pass
    return 0.28 + 0.32 * (0.5 + 0.5*math.sin(t*0.19)) + rng.random()*0.22


def _mix(a,b,u):
    u=max(0.0,min(1.0,u)); return rgb(*(a[i]+(b[i]-a[i])*u for i in range(3)))


def _paint(strip, pixels):
    for i,c in enumerate(pixels): set_pixel(strip,i,c)
    show(strip)


def run_effect(strip, state, name, family, source_id, flags):
    n=len(strip)
    if n<=0: return
    rng=random.Random()
    c1=read_color(state,'color1',(255,40,15))
    c2=read_color(state,'color2',(0,0,0))
    c3=read_color(state,'color3',(20,80,255))
    frames=_get_attr(state,('wled_frames','pattern_frames'),96)
    try: frames=int(frames)
    except Exception: frames=96
    if frames < 0: frames=96
    if frames == 0: frames=10**9
    delay=_get_attr(state,('wled_delay','pattern_delay'),0.025)
    try: delay=max(0.0,min(0.25,float(delay)))
    except Exception: delay=0.025
    # Let very small controller delays stay responsive but never sleep in zero-delay tests.
    start=rng.random()*100.0
    phase=rng.random()*math.tau
    hue=rng.random()
    speed=rng.uniform(0.45,1.8)
    width=max(1,int(_get_attr(state,('length','wled_width'),max(2,n//16)) or 2))
    width=min(max(1,width),max(1,n))
    bg=c2
    pixels=[bg for _ in range(n)]
    heat=[0.0]*n
    life=[0]*n
    trail=[0.0]*n
    stars=[{'p':rng.randrange(n),'v':rng.choice((-1,1))*rng.uniform(.2,1.4),'h':rng.random(),'tail':rng.randint(2,max(3,min(18,n//5+2)))} for _ in range(max(3,min(14,n//9+1)))]
    balls=[{'p':rng.random()*max(1,n-1),'v':rng.uniform(-1.5,1.5),'h':rng.random()} for _ in range(max(2,min(8,n//18+2)))]
    centers=[]
    ants=[rng.randrange(n) for _ in range(2)]
    autom=[rng.random()<.35 for _ in range(n)]
    # Use name hash only as a stable visual variation; random seed remains fresh each run.
    variant=(sum(ord(ch) for ch in name)%97)/97.0
    for f in range(frames):
        t=start+f*0.075*speed
        if family in ('solid',):
            pix=[c1]*n
        elif family in ('pulse','transition'):
            wave=(0.5+0.5*math.sin(t*(0.6+variant)+phase))
            if family=='transition': wave=(f%max(30,frames//3))/max(30,frames//3)
            pix=[_mix(c2,c1,wave**1.5)]*n
            if 'rainbow' in name.lower(): pix=[hsv(hue+t*.03,1,wave) for _ in range(n)]
        elif family in ('wipe',):
            progress=(f%max(2,frames//3))/max(1,frames//3-1)
            if 'sweep' in name.lower(): progress=0.5-0.5*math.cos(progress*math.tau)
            cut=int(progress*n)
            rndcolors=[hsv(hue+i*.037+variant,0.9,1) for i in range(n)]
            pix=[(rndcolors[i] if 'random' in name.lower() or 'rnd' in name.lower() else c1) if i<cut else c2 for i in range(n)]
            if 'dissolve' in name.lower():
                order=list(range(n)); rng.shuffle(order); lit=set(order[:int(progress*n)])
                pix=[c1 if i in lit else c2 for i in range(n)]
        elif family in ('chase','comet'):
            pix=[bg]*n
            count=max(1,min(9,3+int(variant*5)))
            tail=max(3,min(n//2+1,width*4))
            for k in range(count):
                head=(f*speed*(1.0+0.19*k)+k*n/count+phase*3)%n
                if 'scanner' in name.lower() or name.lower() in ('android','ic u'):
                    p=(0.5-0.5*math.cos((f*speed*.05+k*.4)*math.tau))*(n-1)
                    head=p
                for d in range(tail):
                    p=int(head-d)
                    if 0<=p<n:
                        col=hsv(hue+k*.13+variant*.2+t*.008,0.85,max(0.0,1-d/tail)**1.7)
                        pix[p]=add(pix[p],col)
            if 'dual' in name.lower():
                for i in range(n): pix[i]=add(pix[i],scale(pix[n-1-i],.75))
        elif family in ('rainbow','stream'):
            pix=[]
            for i in range(n):
                if family=='stream': h=(math.floor((i+f*speed)/max(1,width))*.071+hue+t*.009)%1
                else: h=(hue+i/max(1,n)* (2.0 if 'rainbow' in name.lower() else .72)+t*.008+variant*.1)%1
                v=.65+.35*(.5+.5*math.sin(i*.12-t))
                pix.append(hsv(h,.94,v))
        elif family in ('sparkle','random'):
            decay=.82 if family=='sparkle' else .58
            pixels=[scale(c,decay) for c in pixels]
            for _ in range(max(1,n//(7 if family=='sparkle' else 3))):
                p=rng.randrange(n); col=hsv(rng.random() if 'color' in name.lower() else hue+variant, rng.uniform(.45,1),rng.uniform(.45,1))
                pixels[p]=col
            if 'dark' in name.lower():
                for _ in range(max(1,n//12)): pixels[rng.randrange(n)]=BLACK
            pix=pixels[:]
        elif family in ('noise','clouds','vortex','plasma','matrix','blobs','attractor','stars','shadow'):
            pix=[]
            for i in range(n):
                x=i/max(1,n-1)
                if family=='plasma' or family=='matrix':
                    q=(math.sin(x*11+t)+math.sin(x*23-t*1.3)+math.cos(x*7+t*.7))/3
                elif family=='vortex': q=math.sin(x*15-t*1.6+2*math.sin(x*4+t))
                elif family=='attractor':
                    q=math.exp(-abs(x-(.5+.36*math.sin(t*.27)))*10)*2-0.5
                elif family=='stars': q=(rng.random() if rng.random()<.025 else -0.5)
                elif family=='shadow': q=math.sin(x*4*math.pi+t*1.2)*math.sin(t*.43+x*8)
                else: q=(math.sin(x*5+t*.7)+math.sin(x*13-t*1.1)+math.sin(x*29+t*.43))/3
                v=max(0.0,min(1.0,.10+.90*(q+1)/2))
                if family=='stars': v=max(0.0,min(1.0,q+.45))
                pix.append(hsv(hue+q*.17+variant*.13+t*.003,.75+.2*math.sin(x*7+t),v))
        elif family in ('fire','lava','candle'):
            # one-dimensional heat diffusion with locally randomized sparks
            for i in range(n): heat[i]=max(0.0,heat[i]-rng.uniform(.015,.09))
            for i in range(n-1,0,-1): heat[i]=(heat[i-1]*.70+heat[i]*.30)
            for _ in range(max(1,n//35+1)):
                p=rng.randrange(max(1,n//3)) if family=='fire' else rng.randrange(n)
                heat[p]=min(1.0,heat[p]+rng.uniform(.25,1.0))
            pix=[]
            for i,v in enumerate(heat):
                if family=='candle': v=max(0,min(1,.55+v*.45+rng.uniform(-.08,.08)))
                h=(.015+.09*v) if family!='lava' else (.005+.055*v)
                pix.append(hsv(h,1,min(1,v*(1.4 if family!='candle' else 1.0))))
        elif family in ('fireworks','lightning'):
            pixels=[scale(c,.68) for c in pixels]
            if rng.random() < (.22 if family=='fireworks' else .12):
                center=rng.randrange(n); rad=rng.randint(2,max(3,n//6)); col=hsv(rng.random(),.85,1)
                for i in range(max(0,center-rad),min(n,center+rad+1)):
                    d=abs(i-center)/rad
                    pixels[i]=add(pixels[i],scale(col,max(0,1-d)**1.4))
            if family=='lightning' and rng.random()<.08:
                pix=[(min(255,c[0]+120),min(255,c[1]+145),min(255,c[2]+180)) for c in pixels]
            else: pix=pixels[:]
        elif family in ('water','rain'):
            if not centers or rng.random()<.04: centers.append([rng.randrange(n),0,rng.random()])
            nextc=[]
            for c in centers:
                c[1]+=rng.uniform(.5,1.4)
                if c[1]<n*1.5: nextc.append(c)
            centers=nextc[:12]
            pix=[]
            for i in range(n):
                q=0
                for p,age,h in centers: q+=max(0,1-abs(abs(i-p)-age)/3.2)
                v=min(1,.07+q*.7+.08*math.sin(i*.15-t))
                pix.append(hsv(.52+hue*.2+q*.025,.72,v))
        elif family in ('balls','spring'):
            pix=[bg]*n
            for b in balls:
                b['v']+=.13*math.sin(t*.11+variant*3); b['p']+=b['v']
                if b['p']<0: b['p']=0; b['v']=abs(b['v'])*.92
                if b['p']>n-1: b['p']=n-1; b['v']=-abs(b['v'])*.92
                p=int(round(b['p'])); col=hsv(b['h']+t*.003,.9,1)
                pix[p]=add(pix[p],col)
                if p>0: pix[p-1]=add(pix[p-1],scale(col,.22))
                if p+1<n: pix[p+1]=add(pix[p+1],scale(col,.22))
        elif family in ('audio',):
            level=_audio_level(state,t,rng)
            pix=[]
            for i in range(n):
                x=i/max(1,n-1); w=(.5+.5*math.sin(x*math.pi*max(1,2+int(variant*8))+t*.7))
                v=max(0,min(1,level*(.3+.7*w)))
                if 'center' in name.lower() or 'grav' in name.lower(): v*=max(0,1-abs(x-.5)*1.7)
                pix.append(hsv(hue+x*.45+t*.006,.92,v))
        elif family in ('spots','twoareas','tartan'):
            pix=[]
            step=max(2,width)
            for i in range(n):
                on=((i+int(t*2))%step)<max(1,step//3)
                if family=='twoareas': on=((i<n//2) != (int(t*2)%2==0))
                if family=='tartan': on=(int(i/step+math.sin(t)*2)%3==0)
                pix.append(c1 if on else c2)
        elif family in ('sunrise','wheel'):
            pix=[]
            for i in range(n):
                x=i/max(1,n-1)
                if family=='wheel': h=(x+t*.015+math.sin(x*math.tau+t)*.04)%1; v=.2+.8*(.5+.5*math.sin(x*math.tau*5-t))
                else: h=.02+.13*x; v=max(.05,min(1,(f/max(1,frames-1))*.9+.08))
                pix.append(hsv(h,.88,v))
        elif family in ('life','ants'):
            if family=='ants':
                if f==0: autom=[rng.random()<.38 for _ in range(n)]
                for aidx,p in enumerate(ants):
                    turn=1 if autom[p] else -1
                    ants[aidx]=(p+turn)%n; autom[p]=not autom[p]
            else:
                autom=[(autom[(i-1)%n] ^ autom[(i+1)%n]) if rng.random()<.98 else autom[i] for i in range(n)]
            pix=[hsv(hue+.08, .85, 1 if autom[i] else 0) for i in range(n)]
        elif family in ('pacman','eyes','dance','tv','image','copy','morse','traffic','hourglass','tetrix','shimmer','blobs','volcano','particle'):
            pix=[bg]*n
            if family=='pacman':
                p=int((f*speed)%n); pix[p]=hsv(.14,.9,1)
                for g in range(1,4):
                    q=(n-1-int((f*speed*(.6+g*.1)+g*n/5)%n))%n; pix[q]=hsv(.92+g*.04,.8,1)
                for i in range(n):
                    if i%max(3,n//12 or 3)==0 and pix[i]==bg: pix[i]=(180,130,35)
            elif family=='traffic':
                col=[(255,0,0),(255,100,0),(0,255,0)][(f//max(1,frames//6))%3]; pix=[BLACK]*n
                for i in range(n):
                    if abs(i-n//2)<max(1,n//8): pix[i]=col
            elif family=='morse':
                pattern=(1,1,1,0,1,0,1,1,1,0,0,0,1,1,1)
                on=pattern[(f//4)%len(pattern)]; pix=[hsv(hue,.9,1 if on else .01)]*n
            elif family=='eyes':
                center=rng.randrange(n); pix=[BLACK]*n
                for p in (center, min(n-1,center+max(2,n//9))): pix[p]=c1
            elif family=='dance':
                for i in range(n):
                    v=.12+.88*max(0,math.sin(t*1.7+i*.16))**5; pix[i]=hsv(hue+i*.012,.8,v)
            elif family=='tv':
                if f%7==0: hue=rng.random()
                pix=[hsv(hue+rng.uniform(-.04,.04),.75,rng.uniform(.1,.8)) for _ in range(n)]
            elif family=='image':
                frames_data=_get_attr(state,('image_frames','wled_image_frames'),None)
                if frames_data:
                    try: pix=[rgb(*frames_data[f%len(frames_data)][i%len(frames_data[f%len(frames_data)])]) for i in range(n)]
                    except Exception: pix=[hsv(hue+i/max(1,n)*.8,1,.65) for i in range(n)]
                else: pix=[hsv(hue+i/max(1,n)*.8+t*.01,1,.65) for i in range(n)]
            elif family=='copy':
                # Single-strip echo/projection substitute for WLED's multi-segment operation.
                pix=[pixels[(i-max(1,n//12))%n] for i in range(n)]
            elif family=='hourglass':
                pix=[hsv(.1,.8,1) if int((i+f*.8)%max(2,n))<max(1,int((f%max(1,frames//2))/(max(1,frames//2))*n)) else BLACK for i in range(n)]
            elif family=='shimmer':
                for i in range(n):
                    band=(i-int(f*speed))%max(2,width*3); v=.95 if band<width else (.08 if band<width*2 else .01); pix[i]=hsv(hue+i*.009,.75,v)
            elif family in ('blobs','volcano','particle'):
                for k in range(max(2,n//15)):
                    p=int((rng.random()*n+f*(.2+k*.03))%n); pix[p]=add(pix[p],hsv(hue+k*.09,.85,1))
            elif family=='tetrix':
                for i in range(n):
                    row=(i+f//3)%max(1,n); pix[i]=hsv((row*.07+variant)%1,.9,.8 if row%max(2,width)==0 else .03)
        else: # general wave-like fallback
            pix=[]
            for i in range(n):
                x=i/max(1,n-1); q=math.sin(x*math.tau*(1+int(variant*7))+t)+.5*math.sin(x*19-t*1.2)
                pix.append(hsv(hue+q*.12+t*.005,.88,.12+.88*(q+1)/3))

        # Optional name-specific finishers and a safe output clamp.
        if 'rainbow' in name.lower() and family not in ('rainbow',):
            pix=[hsv(hue+i/max(1,n)+t*.01,.9,max(.08,max(c)/255)) for i,c in enumerate(pix)]
        _paint(strip,pix)
        if delay: time.sleep(delay)
