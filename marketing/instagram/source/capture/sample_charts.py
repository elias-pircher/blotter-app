# Synthetic candlestick screenshots for sample trades (illustrative data only).
import random, math, sys
from PIL import Image, ImageDraw
out = sys.argv[1]
BG=(9,22,38); GRID=(20,40,60); UP=(67,216,150); DN=(255,115,119); TXT=(120,150,175)
def chart(name, seed, trend, w=1600, h=900, n=110, zone=None):
    rnd=random.Random(seed); im=Image.new('RGB',(w,h),BG); d=ImageDraw.Draw(im)
    for x in range(0,w,160): d.line([(x,0),(x,h)],fill=GRID,width=1)
    for y in range(0,h,120): d.line([(0,y),(w,y)],fill=GRID,width=1)
    p=100.0; bars=[]
    for i in range(n):
        drift = trend(i/n)
        o=p; c=o+drift+rnd.gauss(0,0.9); hi=max(o,c)+abs(rnd.gauss(0,0.6)); lo=min(o,c)-abs(rnd.gauss(0,0.6)); bars.append((o,hi,lo,c)); p=c
    lo_all=min(b[2] for b in bars); hi_all=max(b[1] for b in bars); pad=(hi_all-lo_all)*0.12
    Y=lambda v: h-40-(v-(lo_all-pad))/((hi_all+pad)-(lo_all-pad))*(h-80)
    cw=(w-140)/n
    if zone:
        i0,entry,stop,target=zone(bars)
        x0=70+i0*cw; x1=w-70
        d.rectangle([x0,Y(max(entry,target)),x1,Y(min(entry,target))],fill=(16,58,52))
        d.rectangle([x0,Y(max(entry,stop)),x1,Y(min(entry,stop))],fill=(58,28,38))
    for i,(o,hi,lo,c) in enumerate(bars):
        x=70+i*cw+cw/2; col=UP if c>=o else DN
        d.line([(x,Y(hi)),(x,Y(lo))],fill=col,width=2)
        d.rectangle([x-cw*0.32,Y(max(o,c)),x+cw*0.32,Y(min(o,c))+1],fill=col)
    im.save(f'{out}/{name}.jpg',quality=88)
    t=im.resize((320,180)); t.save(f'{out}/{name}-thumb.jpg',quality=70)
def zone_long(bars):
    i=int(len(bars)*0.72); e=bars[i][3]; s=min(b[2] for b in bars[i-6:i+1])-0.4; return i,e,s,e+2*(e-s)
def zone_short(bars):
    i=int(len(bars)*0.55); e=bars[i][3]; s=max(b[1] for b in bars[i-6:i+1])+0.4; return i,e,s,e-2*(s-e)
chart('nq-long', 3, lambda f: 0.35 if f>0.3 else -0.2, zone=zone_long)
chart('dax-short', 7, lambda f: 0.25 if f<0.5 else -0.55, zone=zone_short)
chart('eu-retest', 11, lambda f: 0.18, zone=zone_long)
chart('es-breakout', 19, lambda f: 0.05 if f<0.6 else 0.45, zone=zone_long)
chart('gold-sl', 23, lambda f: -0.1 if f<0.7 else -0.4, zone=zone_long)
