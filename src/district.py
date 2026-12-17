# SPDX-FileCopyrightText: 2026 NiceAsiv
# SPDX-License-Identifier: GPL-3.0-or-later
"""Outlying residential context, village edges, tree belts, cropland and southern dormitories."""
from planting import *
def cluster(b,x,y,h,w,d,style,a=0):
    c,s=cos(a),sin(a)
    wall=[ash,pale,cream,white,museum,topstone][style%6]
    glass=[glasses[3],slate,glasses[1],back][style%4]
    def part(m,u,v,z,W,D,H):
        b.box(m,x+u*c-v*s,y+u*s+v*c,z,W,D,H,a)
    part(wall,0,0,0,w,d,h)
    part(ash,0,0,h,w+.91,d+.77,.92)
    for u in ([-.31,.23] if w>42 else [.07]):part(wall,u*w,0,h+1,w*.21,d*.66,3.55)
    n=round(h/3.4)
    for j in range(1,n):
        part(glass,0,0,h*j/n,w+.39,d+.39,1.73)
    for u in grid(max(4,round(w/4.2)),w*.98):
        part(wall,u,0,0,1.36,d+.81,h+.34)
    for v in grid(max(3,round(d/5.2)),d*.91):
        part(wall,0,v,0,w+.73,1.96,h+.21)
    for s1 in [-1,1]:
        part(wall,w*.41*s1,0,.2,w*.067,d+1.85,h+1.86)
        part(ash,w*.37*s1,0,2.35,1.74,d+2.11,h-1)
def _housing(x,y):
    return -1920<x<-1280 and -1150<y<-430 or -845<x<-356 and -1650<y<-1110
def district():
    layer("16  渭河沿岸 · 城市与田野")
    random.seed(23951)
    b=Batch()
    # Long, irregular cultivated plots. Two shelterbelts interrupt the field edges.
    crop=[mat("作物 · "+v,v,.89,texture=.143) for v in ("8D973B","97A563","65723B","7A8747","586E2C","6D8639","978356")]
    for x in grid(92,2930):
        for j in range(4):
            y=450+j*152
            b.plane(cap(choice(crop)),x,y,-.016,31.48,152,-.012)
            for k in range(4):b.plane(cap(choice(crop)),x+k*7.45-11,y,-.013,.55,151,-.012)
        for k in range(3):
            y=-1050-176*k
            b.plane(cap(choice(crop)),x,y,-.015,31.36,170)
    for x in grid(394,3242):
        y=916+127*sin(.003*x)
        b.plane(water,x,y,-.004,8.35,133)
        b.plane(tarmac,x,385,.011,8.33,20)
        for d in [-82,94]:
            tree(x+r(-3,3),y+d+r(-6,6),.02,r(1,1.82),-1)
        if -975<x<980:tree(x,402+r(-3,2),.06,1.23,-1)
    # Far skyline broken into neighbourhoods with different orientations.
    for j in range(19):
        a=tau*(j+r(-.14,.14))/19
        R=r(1720,2160)
        X=R*cos(a);Y=R*sin(a)
        if abs(X)<500 and Y>0:continue
        high=r(51,116);w=r(33,59);t=random.randrange(6)
        for i in range(3):
            for k in range(5):
                x=X+74*k*sin(a)+i*75*cos(a)
                y=Y-74*k*cos(a)+i*75*sin(a)
                if _housing(x,y):continue
                h=r(.82,1.08)*high
                cluster(b,x,y,h,w,r(16,25),t,.14*j)
        for i in range(19):
            x=X+r(-206,207)-175*cos(a)
            y=Y+r(-209,210)-174*sin(a)
            if _housing(x,y):continue
            H=r(11,31)
            b.box(choice([ash,pale,stone,back]),x,y,0,42,26,H)
            b.box(cap(museum),x,y,H,43,27,1.23)
            for h in grid(5,H*.85,H*.5):b.box(slate,x,y,h,42.81,26.81,1.06)
    # Both southern dormitory groups are built individually in south_extra.
    b.done("田野 · 天际线")
    for j in range(32):
        x=r(-930,940)
        if -310<x<338:continue
        grove(x,r(542,777),229,33,42,1.47)
    for i in range(16):
        x=r(-451,1084);y=-967-r(0,171)
        if _housing(x,y):continue
        grove(x,y,170,39,52,1.54)
    for i in range(10):
        grove(794+i*22,-645,26,344,59,1.26)
    # Geometric cues for the older low-rise development south of the elevated line.
    for i in range(76):
        x=r(-478,1093);y=r(-1582,-1190)
        if _housing(x,y):continue
        w=r(18,44);d=r(14,35);h=r(6,16)
        b.box(ash,x,y,0,w,d,h)
        b.box(cap(choice([slate,roof,back,museum])),x,y,h,w+1,d+1,.72)
        for z in grid(3,h*.74,h*.5):b.box(back,x,y,z,w+.48,d+.51,1.03)
    b.done('近郊')
