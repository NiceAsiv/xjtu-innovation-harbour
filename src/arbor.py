# SPDX-FileCopyrightText: 2026 NiceAsiv
# SPDX-License-Identifier: GPL-3.0-or-later
"""Stratified street trees with tapered scaffolds, twig fans and winter tracery."""
from materials import *
from functools import lru_cache
chalk=mat('涂白树干','C8C0A8',.79,texture=3.44,bump=.012)
bark=mat('侧枝 · 深色树皮','44362B',.84,texture=5.2)
autumn=[mat('叶 · 秋色'+v,v,.76) for v in ('716926','9D852D','AF9C42','C3A044')]
needle=[mat('针叶 · '+v,v,.8) for v in ('214536','284937','365236','3B5B37')]
def twig(b,m,p,q,d,e,k=5):
    z=(q-p).normalized()
    u=z.cross(Vector((0,1,0)) if abs(z.y)<.87 else Vector((1,0,0))).normalized()
    v=z.cross(u)
    b.geom(m,[tuple(c+radius*(u*cos(i*tau/k)+v*sin(i*tau/k))) for c,radius in [(p,d),(q,e)] for i in range(k)],[(i,(i+1)%k,(i+1)%k+k,i+k) for i in range(k)])
def V(a,r,h):
    return Vector((r*cos(a),r*sin(a),h))
@lru_cache(None)
def broadleaf(i):
    rnd=random.Random(822271+i)
    j=rnd.uniform
    b=Batch()
    winter=(SNOW and i not in [2,4,8]) or i==21
    h=j(7.1,9.62)
    lean=j(0,6.28)
    W=j(2.14,3.56)
    if i==20:h=10.2;W=2.15
    m=[leaves[q%len(leaves)] for q in ((1,3,2,4),(0,1,7,3),(4,0,3,1),(7,4,2,1),(4,0,7,1))[i%5]]
    if i==20 and GOLD:m=autumn
    def base(z):return V(lean,.22*(z/h)**1.4,z)
    for z,t in zip([0,.29,1.23,2.6,.54*h,.73*h],[.29,1.23,2.6,.54*h,.73*h,h]):
        twig(b,chalk if z<1.23 else trunk,base(z),base(t),(.174 if z==0 else .121)*(1.023-z/h),.121*(1.023-t/h),9)
    for limb in range(14):
        phase=limb*2.399+j(-.22,.22)+lean
        g=(limb+.4)/14
        p=base(1.93+g*h*.64)
        w=W*(.84+.28*sin(g*4.42)-.45*g**4)*j(.77,1.18)
        q=p+V(phase+j(-.19,.24),w*.39,j(.64,.99))
        tip=V(phase,w,(.475+.477*g)*h+j(-.48,.23))
        twig(b,trunk,p,q,.076*(1-g*.62),.038,7)
        twig(b,trunk,q,tip,.041,.015,6)
        for side in range(10):
            a=phase+side*2.399
            r0=q.lerp(tip,((side+.06)/10)**.62)
            s1=r0+V(a,j(.22,.81),j(-.16,.92))
            s2=s1+V(a+j(-.68,.68),j(.23,.58),j(.13,.8))
            twig(b,bark,r0,s1,.025,.012)
            twig(b,bark,s1,s2,.012,.005,4)
            for t in range(6):
                ph=a+t*2.4
                anchor=s1.lerp(s2,(t+.5)/6)
                end=anchor+V(ph,j(.16,.55),j(-.11,.54))
                twig(b,snow if SNOW and j(0,1)<.36 else trunk,anchor,end,.009,.003,3)
                if winter:
                    for l in [-1,1]:
                        start=anchor.lerp(end,.63)
                        twig(b,bark,start,start+V(ph+l*.85,j(.1,.34),j(.08,.35)),.0045,.0017,3)
                    continue
                tint=rnd.choice(m)
                white_snow=SNOW and end.z>anchor.z and j(0,1)<.69
                for leaf in range(22):
                    c=end+V(j(0,tau),.394*j(.06,1)**.53,j(-.26,.26))
                    angle=ph+leaf*2.399
                    l=j(.063,.16)*(1.27 if i in [4,1] else 1)
                    pitch=j(-.97,.71)
                    axis=V(angle,l*cos(pitch),l*sin(pitch))
                    cross=V(angle+pi/2,l*j(.31,.62),j(-.11,.12)*l)
                    u=c-axis;v=c+axis
                    a1=c+axis*.12
                    toe=c-axis*.48
                    material=snow if white_snow and c.z>end.z-.055 else tint if leaf%5 else rnd.choice(m)
                    b.poly(material,[tuple(k) for k in [u,toe-cross*.79,a1-cross,v,a1+cross,toe+cross*.79]])
    return b.mesh(('冬枝' if winter else '乔木 · 悬铃木')+' · '+str(i))
@lru_cache(None)
def cedar(i):
    rng=random.Random(1900+i)
    j=rng.uniform
    b=Batch()
    h=j(6.34,8.15)
    b.pole(trunk,0,0,0,.124,h,.013,10)
    for k in range(74):
        t=(k+.15)/74
        a=k*2.399+j(-.12,.15)
        p=Vector((0,0,h*(.195+.797*t)))
        q=p+V(a,j(1.78,2.72)*(1.06-t)**.78,j(-.52,.18)*(1-t))
        twig(b,trunk,p,q,.033,.008)
        for u in range(16):
            v=p.lerp(q,.18+.80*u/16)
            f=a+(-1)**u*.996
            end=v+V(f,j(.32,.64)*(1.18-t),j(-.17,.32))
            twig(b,bark,v,end,.012,.006,3)
            for m in range(9):
                c=v.lerp(end,(m+1)/10)
                t1=f+j(-1.15,1.15)
                u1=V(t1,j(.12,.27),j(-.12,.17))
                u2=V(t1+pi/2,j(.044,.121),0)
                b.poly(snow if SNOW and m>3 else rng.choice(needle),[tuple(d) for d in [c-u1*.26,c-u2,c+u1,c+u2]])
    return b.mesh('雪松 · '+str(i))
def street_detail():
    layer('22  林下 · 支撑与行道树')
    b=Batch()
    R=random.Random(750325)
    j=R.uniform
    for side in [-1,1]:
        for center,width in [(-205,57),(-283,46),(-338,49),(-432,31),(-482,47),(-516,22)]:
            for idx,y in enumerate(grid(round(width/11),width,center)):
                x=12.72*side
                b.box(ash,x,y,.126,1.84,1.84,.12)
                b.box(cap(plant),x,y,.245,1.63,1.63,.049)
                for k in range(3):
                    a=k*tau/3+.74
                    b.line(slate,(x+1.12*cos(a),y+1.12*sin(a),.223),(x+.125*cos(a),y+.125*sin(a),2.35),.046)
                b.pole(bronze,x,y,2.23,.175,.095,n=11)
                v=j(.85,1.1)
                repeat(broadleaf(21 if SNOW else [0,3,7,9][idx%4]),x,y,.295,j(0,tau),(v*.88,v*.88,v))
        for x,y in [(30,-76),(53,-61),(145,-42),(141,14),(116,-90),(106,-80),(151,-62),(169,-54),(165,-20),(178,-38),(200,-44),(195,-64),(180,-57),(176,-99),(114,56),(151,78),(92,66),(86,62),(59,66),(74,62)]:
            p=j(.76,1.2)
            repeat(cedar(int(x)%3),x*side,y,.12,j(0,6.28),(p,p,p))
        for y in grid(16,151,-624):
            for x in [37.4,38.9]:
                p=j(.69,1.42)
                repeat(cedar(int(abs(y))%3),x*side,y,.13,j(0,tau),(p,p,p))
    for y in grid(11,95,-178):
        p=j(.92,1.13)
        # Six planes and hedge openings aligned to the west gallery doors.
        if min(abs(y+158.6),abs(y+232))>5.3 and not -152<y<-125:repeat(broadleaf(20),-291.2,y,.24,j(0,tau),(p,p,p))
    b.done('中轴 · 树围与三脚支撑')
