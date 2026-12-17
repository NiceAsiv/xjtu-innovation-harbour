# SPDX-FileCopyrightText: 2026 NiceAsiv
# SPDX-License-Identifier: GPL-3.0-or-later
from hall import *
from planting import tree,grove
from pedestrians import human as figure
def sedan(j):
    b=Batch()
    c=[stone,white,glasses[3],glasses[0],slate,ash][j%6]
    b.box(c,0,0,.26,4.31,1.81,.77)
    frustum(b,glasses[0],-.12,0,1,2.95,1.79,.62,1.96,1.41)
    b.box(c,-.12,0,1.57,2.12,1.47,.12)
    for u in [-1,1]:
        for v in [-1,1]:
            b.box(black,1.28*u,.8*v,.08,.59,.34,.59)
        b.box(bulb if NIGHT else white,2.17,u*.61,.64,.1,.35,.18)
        b.box(red,-2.17,u*.61,.64,.1,.35,.18)
    return b.mesh('轿车')
def accents():
    layer('14  校园细部 · 生活与景观')
    b=Batch()
    # Paved pedestrian paths in the courtyards and perimeter parks.
    for s in [-1,1]:
        for x in (201,225,286):
            b.plane(pave,s*x,-396,.12,3.43,272)
        for y in [-318,-399,-481]:
            b.plane(pave,s*237,y,.11,110,3.82)
        for x in [40,121,166]:
            for y in [-476,-319]:
                b.plane(pave,x*s,y,.13,2.9,29)
        for y in [-327,-463,-404,-387]:
            for t in grid(7,37):tree(120*s+t,y,.16,.69,3)
        for x in grid(6,101,224*s):
            for y in grid(4,115,-21):tree(x+r(-5,5),y+r(-6,6),.2,.94,-1)
        for k in range(4):
            pts=[]
            for j in range(48):
                a=tau*j/48
                pts.append((222*s+(51-5*k)*cos(a)+5*sin(3*a+k),-21+(53-k*9)*sin(a)+8*cos(2*a+k)))
            for p,q in zip(pts,pts[1:]+pts[:1]):
                b.strip(pave,p,q,.118+k*.003,2.51)
        b.plane(cap(pave),s*88,-196,.137,106,7.52)
        # Gardens and street furniture beside the transverse green belt
        for y in (-104,-130):
            for x in grid(11,91,82*s):
                tree(x,y,.11,.69,3)
        for x in grid(5,98,83*s):
            b.plane(pave,x,-123,.152,1.33,44)
        for u in range(38):
            x=s*r(162,280); y=r(-113,-87)
            if -106<y<-87:continue
            tree(x,y,.12,.76,-1)
        for y in grid(18,221,-398):
            tree(280*s,y,.12,.92,2)
            tree(213*s,y,.12,.96,4)
        for x in [158,216,264]:
            for y in grid(9,227,188):
                b.plane(pave,x*s,y,.128,4.41,26)
        for j in range(6):
            b.plane(pave,s*221,62+j*34,.129,135,3.61)
        for x in [-37,37]:
            for k in range(2):
                lampsign=red if k else seat
                y=-81+k*18
                b.box(ash,x,y,.22,5,.72,.42)
                b.box(lampsign,x,y,.61,5,.39,1.49)
                b.box(paint,x,y-.24,1.69,3.7,.08,.13)
    for ix in range(12):
        for iy in range(5):
            x=-443-ix*66;y=330-iy*123
            if x<-841 or y>162:
                grove(x,y,57,21,11,1.15)
            b.plane(pave,x,y,.021,4.1,111)
    # Consistent blocks of roadside canopy, belt planting and paths in the east
    for j in range(9):
        x=393+j*53
        b.strip(tarmac,(x,-174),(x+100,-609),.057,4.57)
        for y in grid(14,381,-380):
            tree(x+.23*(-174-y),y,.235,.79,-1)
    for j in range(7):
        y=-256-j*61
        b.strip(pave,(409,y),(833,y+100),.077,4.13)
        for t in grid(20,385,628):
            tree(t,y+.235*(t-403)+5,.217,1.03,-1)
    for x in grid(6,276,560):
        for y in grid(10,364,108):tree(x,y,.208,.86,-1)
    for y in [-773,-546]:
        for x in grid(13,114,385):
            tree(x,y,.23,.77,-1)
    for y in grid(23,194,-657):
        tree(317,y,.22,.98,-1)
    for j in range(5):
        for x in grid(119,1740):
            tree(x+r(-4,4),366+j*13+r(-3,3),.16,r(1.04,2.12),-1)
    for i in range(7):
        x=370+i*4
        for y in grid(34,314,25):
            tree(x+r(-4,4),y+r(-4,4),.12,.96,-1)
    # Pocket courts and seating at the reading centre
    for x,y in [(115,-231),(69,-229),(-96,-235),(-62,-229)]:
        b.box(cream,x,y,.22,19,5,.49)
        b.box(cap(plant),x,y,.71,18.6,4.61,.44)
        for u in grid(3,17,x):tree(u,y,1.1,.77,2)
    for x in [171,205,229]:
        for y in [-135,-236]:tree(x,y,.21,1.21,2)
    b.done('庭院小径与花池')
    # Scale cues. Keep traffic on the roads and out of the pedestrian axis.
    cars=[sedan(i) for i in range(6)]
    for x in [-300,300]:
        for j in range(24):
            direction=choice([-1,1])
            y=r(-565,316)
            repeat(choice(cars),x+direction*2.65,y,.14,direction*pi/2)
    for y in [-546,-247,-98,52]:
        for s in [-1,1]:
            for x in grid(7,236,158*s):
                if r(0,1)<.37:continue
                d=choice([-1,1])
                repeat(choice(cars),x+r(-7,7),y-2.31*d,.139,pi if d<0 else 0)
    people=[figure(i) for i in range(7)]
    for j in range(92):
        u=choice([-1,1])
        x=u*r(15,23);y=r(-729,-117)
        if -568<y<-536 or -260<y<-238:continue
        a=choice([.19,3.02])
        repeat(choice(people),x,y,.138,a)
        if r(0,1)<.43:repeat(choice(people),x+.84,y+.24,.138,a)
    for j in range(13 if not RAIN else 6):
        x=choice([-1,1])*r(13,36);y=r(-68,-24)
        a=r(-pi,pi)
        ob=repeat(choice(people),x,y,.223,a)
        if r(0,1)<.61:repeat(choice(people),x+.71,y+.32,.223,a)
    if b.v:b.done('校园生活 · 休憩步道')
