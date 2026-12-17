# SPDX-FileCopyrightText: 2026 NiceAsiv
# SPDX-License-Identifier: GPL-3.0-or-later
"""Landscape details matched to aerials and checked against the campus plan."""
from planting import *
def ribbon(b,material,points,z,width):
    for (x,y),(u,v) in zip(points,points[1:]):
        b.strip(material,(x,y),(u,v),z,width)
        b.pole(material,u,v,z-.036,width*.5,.035,n=16)
def path(points):
    # Sample a C1 cubic spline in the ground plane.
    ans=[]
    for k in range(len(points)-1):
        p,q,u,v=[points[max(0,min(len(points)-1,j))] for j in (k-1,k,k+1,k+2)]
        for j in range(6):
            t=j/6
            ans.append(tuple(b+(c-b)*t*t*(3-2*t)+(c-a)*.5*t*(1-t)**2+(b-d)*.5*t*t*(1-t) for a,b,c,d in zip(p,q,u,v)))
    return ans+[points[-1]]
def entrance(b):
    # South metro viaduct, paving islands, planted edges and paired avenues.
    b.box(pave,0,-765,.031,62.6,54,.124)
    for p,q in [((-58,-770),(82,-852)),((82,-852),(178,-885)),((178,-885),(292,-900))]:
        b.strip(pave,p,q,.088,18.5);b.strip(tarmac,p,q,.094,13.2)
        for shift in (-5,5):
            b.strip(paint,(p[0],p[1]+shift),(q[0],q[1]+shift),.099,.13)
    for p,q in [((-274,-706),(-37,-836)),((-37,-836),(152,-930)),((152,-930),(301,-943))]:
        b.strip(pave,p,q,.037,12.6);b.strip(tarmac,p,q,.051,8.35)
        for s in (-1,1):
            b.strip(paint,(p[0],p[1]+s*3.7),(q[0],q[1]+s*3.7),.056,.144)
        for t in grid(round(hypot(p[0]-q[0],p[1]-q[1])/6),1,.5):
            x=(1-t)*p[0]+t*q[0];y=(1-t)*p[1]+t*q[1]
            tree(x,y-8,.1,1.19,-1)
    for j in range(6):
        for i in range(46):
            x=7.7*i-188+r(-3,3);y=-851-.53*x-r(0,66)
            tree(x,y,.01,r(.95,1.4),-1)
    for s in [-1,1]:
        b.plane(pave,s*34,-747,.124,5.9,58)
        b.plane(plant,s*30.1,-763,.212,1.61,33)
        for t in grid(10,40,-760):
            tree(s*r(31.2,34),t,.176,r(.84,1.33),3)
        for y in grid(27,190,-647):
            tree(s*r(30,32),y,.21,r(.89,1.08),[3,4,6][int(y)%3])
        for y in [-756,-751]:
            b.box(ash,s*26,y,.17,4.6,.61,.82)
            for x in grid(6,4.15,26*s):b.pole(slate,x,y,.98,.069,1.12,n=6)
    b.plane(pave,60,-783,.13,50,31)
    b.plane(pave,143,-834,.115,125,13)
    for x in grid(42,202,147):
        y=-813-.31*(x-56)
        tree(x,y,.144,1.04,-1)
        tree(x,-839 if x>96 else -798,.144,.97,-1)
    for x in grid(9,35,59):
        tree(x,-768,.154,.82,7)
    for x in grid(47,218,122):
        y0=max(-890,-813-.54*x)
        tree(x,y0+.8,.06,1.18,-1)
        if x>41:tree(x,y0+10,.11,r(.86,1.28),-1)
    for x in grid(21,97,-84):
        tree(x,-789-.576*x,.09,r(.9,1.38),-1)
    for j in range(53):
        tree(r(-86,-38),r(-753,-733),.09,.97,-1)
    for x in grid(21,116,285):
        for y in grid(4,28,-844):
            tree(x,y,.11,r(.9,1.53),-1)
    # The photograph shows open grass around the monument and a narrow stone rim.
    for s in (-1,1):
        for t in grid(16,30,16.5):
            b.plane(tile,t*s,-751,.178,.034,29.9)
        for x in (26.55,29.52):
            b.plane(cap(grass),s*x,-730,.188,1.939,9.75)
    # Movement joints and pale axial stone strips.
    for x in grid(16,46):
        b.plane(tile,x,-630,.151,.041,184)
        if abs(x)>7:b.plane(pave2,x+.16,-630,.153,.184,184)
    for y in grid(58,175,-632):
        b.plane(tile,0,y,.151,45,.043)
    for s in [-1,1]:
        for i in range(2):
            v=s*(8.1+12*i)
            b.plane(tile,v,-628,.156,.59,187)
    for y in (-536,-550):
        for x in grid(24,42):b.plane(paint,x,y,.167,1,3.21)
def gardens(b):
    # Long linear park east of East Wutong Road. The water narrows above the small oval.
    lake=[(355,-31),(374,-53),(377,-85),(350,-126),(360,-164),(370,-196),(371,-226),(390,-273),(399,-331),(405,-367),(429,-427),(436,-467),(454,-507)]
    pts=path(lake)
    for j,((x,y),(c,d)) in enumerate(zip(pts,pts[1:])):
        width=13+13*sin(.17*j+.42)**2
        if j<4 or j>len(pts)-7:width*=min(1,(min(j+1,len(pts)-j))/6)
        for m,z,w in [(plant,.096,width+5),(ash,.112,width+.78),(water,.139,width)]:
            b.strip(m,(x,y),(c,d),z,w);b.pole(m,x,y,z-.028,w*.5,.026,n=16)
        if -245<y<-235 or -105<y<-94 or abs(y+344)<8:continue
        for s in [-1,1]:
            for k in range(2):
                a=x+s*r(16,25)
                if a<384 and y<-392 or a>407 and y<-242 and y>-392:continue
                tree(a,y+r(-4,4),.09,r(.83,1.36),-1)
    for y in [-98,-246]:
        x=368 if y>-120 else 381
        b.box(pave,x,y,.18,78,13,.87)
        b.box(tarmac,x,y,1.04,78,10.4,.12)
        for a in (-1,1):
            b.box(white,x,y+a*6,1.05,77.8,.38,.83)
            b.box(paint,x,y+a*4.7,1.17,77,.15,.036)
    ribbon(b,pave,path([(324,39),(330,-41),(318,-88),(327,-129),(320,-173),(344,-206),(334,-276),(343,-313),(381,-332),(337,-377)]),.145,3.55)
    ribbon(b,pave,path([(478,-752),(499,-671),(464,-552),(391,-518),(388,-442),(392,-347),(365,-304)]),.142,3.1)
    # Tree belts, paved service lanes and parking grids in the residential blocks.
    for x,y,w,d in [(210,149,157,222),(-227,157,133,226),(-170,-615,186,104)]:
        for i in grid(4,d,y):
            b.plane(pave,x,i,.106,w,2.67)
        for i in grid(4,w,x):
            b.plane(pave,i,y,.106,3.92,d)
    for x,y,w,d in [(110,-792,28,14),(260,-640,13,95),(275,-747,8,127),(-102,-678,42,31),(74,-646,11,142),(224,-438,14,157),(-216,-455,15,121),(159,-393,14,30),(153,-188,8,71),(70,79,68,8),(-74,76,75,8)]:
        b.plane(pave,x,y,.124,w*.275+3,d)
        for j in range(round(max(w,d)/4.1)):
            tree(x+r(-w*.45,w*.45),y+r(-d*.49,d*.49),.19,r(.78,1.09),-1)
    for x,y,w,d in [(265,-30,42,93),(229,-17,102,107),(-223,-27,124,96),(-339,-123,77,122),(327,-294,14,117),(332,179,24,145),(-313,131,11,297),(325,-654,11,148),(530,-608,26,127),(532,-737,61,63),(-80,-698,15,69)]:
        grove(x,y,w,d,int(w*d/53),1.34)
    for x in [-300,302,525,785,990]:
        for s in [-1,1]:
            for y in grid(78,1090,-226):tree(x+s*11+r(-1,1),y,.11,r(.89,1.37),-1)
    for y in (-250,-538,352):
        for x in grid(83,672,665):
            if x<470 and y==-538:continue
            tree(x,y+14,.16,r(.87,1.21),-1)
    for x in (805,998):
        b.plane(pave,x,-474,.024,15,522)
        b.plane(tarmac,x,-474,.036,11.58,522)
    # hardscape of the north stands and perimeter
    for a in range(2):
        t=1 if a else -1
        for j in grid(19,164):
            tree(392+j*.242+t*75,-663+j*.97-t*18,.11,r(.89,1.09),-1)
    for x in [368,407]:
        for y in grid(4,42,-550):
            tree(x+r(-7,7),y,.21,.9,-1)
def sitework():
    layer('15  风帆广场 / 水岸 / 景观补植')
    random.seed(3799);b=Batch()
    entrance(b);gardens(b)
    b.done("校园景观 · 水岸与南广场")
