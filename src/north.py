# SPDX-FileCopyrightText: 2026 NiceAsiv
# SPDX-License-Identifier: GPL-3.0-or-later
"""Hongli Building and the playing fields between Hongli and Hanying.
The south walk, masonry bays and court colours follow the December reference
photographs. Boundary and running-loop coordinates follow the local OSM survey.
"""
from college import *
from planting import tree
from hall import _stone_panel

stone=_stone_panel('泓理楼 · 首层拱廊与压顶','DBCCBE','E7D9C8','A69683')
cream=_stone_panel('泓理楼 · 楼梯间干挂板','CDBDAA','C4B6A8','8D8173')


def face(b, m, x, y, z, width, height):
    u=width*.5
    b.poly(m, [(x-u,y,z),(x+u,y,z),(x+u,y,z+height),(x-u,y,z+height)])


def lights(b,x,y,z,w,h,divided=False):
    # The window rebates sit behind paired stone mullions and project above the sill.
    b.box(dark,x,y,z,w,.14,h)
    face(b,pane(.78),x,y-.075,z+.079,w-.13,h-.145)
    for frac in ((.29,.72) if divided else (.72,)):
        face(b,slate,x,y-.085,z+h*frac,w,.07)
    if divided:
        for dx in (-.265,.265):
            face(b,slate,x+dx*w,y-.09,z,.059,h)


def arcade(b,x,y,w):
    """Real walk-through openings under a segmental arch, 6.25 m storey."""
    spring=4.04; half=(w-1.38)*.5
    b.box(cream,x,y,5.06,w,1.32,1.25)
    b.box(stone,x,y-.30,5.97,w,1.25,.23)
    b.box(cap(ivory),x,y-.53,6.20,w,1.17,.16)
    b.box(stone,x-w*.5,y,.11,1.38,1.27,5.55)
    b.box(ash,x-w*.5,y,.11,1.51,1.42,.40)
    b.box(ivory,x-w*.5,y,3.84,1.50,1.39,.27)
    b.box(stone,x-w*.5,y-.62,.54,1.22,.13,3.22)
    def profile(t,dz=0):
        return x+t*half,spring+.72*(1.-t*t)+dz
    for j in range(10):
        a,z=profile(j*.2-1);c,h=profile((j+1)*.2-1)
        for yy in (y-.66,y+.66):
            b.poly(stone,[(a,yy,z),(c,yy,h),(c,yy,5.07),(a,yy,5.07)])
        b.poly(cream,[(a,y-.66,z),(a,y+.66,z),(c,y+.66,h),(c,y-.66,h)])
        b.line(ivory,(a,y-.706,z+.10),(c,y-.706,h+.10),.16,.12)
        b.line(ash,(a,y-.674,z+.25),(c,y-.674,h+.25),.025)
    b.box(ivory,x,y-.74,4.68,.36,.19,.62)
    for i in (-1,1): lights(b,x+i*w*.217,y+2.9,.34,w*.418,4.08,True)
    b.box(light if NIGHT or GOLD else ivory,x,y+1.58,5.72,1.48,.3,.072)


def side_bay():
    """One double bay. Paired brick slots, inset apron panels and attic windows."""
    b=Batch()
    arcade(b,0,0,8)
    b.box(brick,0,.21,6.33,8,.57,19.8)
    for x in (-2.0,2.0):
        b.box(brick2,x-1.55,-.146,6.37,.85,.20,19.77)
        b.box(brick2,x+1.56,-.138,6.37,.83,.19,19.77)
        b.box(brick,x,-.18,6.37,.23,.22,19.55)
        for j in range(5):
            z=6.4+j*3.9
            for s in (-1,1):
                lights(b,x+s*.619,-.13,z,1.002,2.86 if j<4 else 3.12)
                if j<3:
                    b.box(stone,x+s*.62,-.20,z+2.76,1.09,.25,1.12)
                    face(b,ash,x+s*.62,-.333,z+2.90,.91,.84)
                    face(b,cream,x+s*.62,-.337,z+2.95,.83,.74)
            if j<4:b.box(stone,x,-.35,z,.185,.36,3.91)
            if j==3:
                for z0,v,d in ((2.78,.19,.39),(3.59,.26,.58)):
                    b.box(cap(ivory),x,-.33,z+z0,2.64,d,v)
        # Flat limestone band surrounding the one-storey attic.
        b.box(stone,x,-.082,26.0,4,.56,5.52)
        for t in (-1,1):
            b.box(ivory,x+t*1.47,-.452,26.40,.125,.23,3.14)
            b.box(cream,x+t*1.33,-.427,26.40,.144,.19,3.10)
        lights(b,x,-.425,26.52,2.39,2.81,True)
        b.box(cream,x,-.466,29.35,2.91,.255,.147)
        b.box(ivory,x,-.525,29.50,3.06,.28,.107)
    for z,t,d,m in [(25.65,.22,.88,cream),(25.9,.40,1.18,stone),(26.3,.13,1.28,ivory),
                    (29.95,.105,.82,ivory),(30.23,.14,1.03,ash),(31.21,.4,1.24,cap(ivory))]:
        b.box(m,0,-.26,z,8,d,t)
    if GOLD or NIGHT:b.box(light,0,-.82,25.78,7.96,.048,.064)
    return b.mesh('泓理楼 · 双窗红砖拱廊')


def tower(b,x,y):
    """Corner stair pavilion, with an open limestone crown on all four sides."""
    b.box(brick,x,y,.19,12.42,13.4,31.82)
    b.box(stone,x,y,.18,12.83,13.68,8.73)
    b.box(cap(topstone),x,y,31.9,12.8,13.8,.16)
    for k in range(4):
        a=k*pi/2
        C=round(cos(a));S=round(sin(a))
        width,depth=(12.42,13.4) if not k%2 else (13.4,12.42)
        q=Batch()
        for dx in (-3.89,0,3.89):
            lights(q,dx,-.23,.71,2.2 if dx else 3.06,3.24,True)
            if not dx:
                disc(q,glasses[0],0,-.22,6.5,.001,1.38,n=28,vertical=True)
                disc(q,ash,0,-.24,6.5,1.38,1.52,n=28,vertical=True)
                q.box(slate,0,-.25,6.45,2.79,.065,.1)
                q.box(slate,0,-.25,5.10,.125,.07,2.76)
            else:lights(q,dx,-.23,5.14,1.19,2.85)
            for j in range(6):
                z=9.05+j*3.64
                lights(q,dx,-.1,z,1.9 if dx else 3.15,2.8,True)
                if j==5:q.box(cream,dx,-.21,z-.18,2.27 if dx else 3.56,.32,.22)
        for dx in (-1.24,1.24):
            q.box(stone,dx,-.26,8.86,.29,.48,22.57)
            q.box(cream,dx,-.46,8.86,.11,.21,22.64)
        # Roof loggia.
        q.box(cream,0,-.24,31.1,width+.65,.73,1.35)
        q.box(ivory,0,-.35,32.31,width+1.05,.94,.28)
        for dx in (-1.84,-.72,.72,1.84):
            q.box(stone,dx,-.11,32.45,.54,1.29,3.83)
        for dx in (-1,1):
            q.box(stone,dx*(width*.5-.76),-.06,32.47,1.43,1.46,3.76)
        q.box(stone,0,-.17,36.19,width+.48,1.53,.37)
        q.box(cap(ivory),0,-.21,36.55,width+.79,1.78,.18)
        if x<0 and y<250 and k in (0,3):
            # Red building number on the fascia below the crown.
            q.box(sign,.218,-.657,31.204,.123,.091,1.025)
            q.box(sign,.014,-.653,31.45,.825,.089,.123)
            q.line(sign,(-.321,-.66,31.56),(.157,-.66,32.19),.126,.109)
        q.done("泓理楼 · 角塔", (x+S*depth*.5,y-C*depth*.5,0),a)
    if x<0 and y<250:
        for yy in (-5.91,5.91):b.box(cream,x,y+yy,35.69,11.8,.33,.53)
        for xx in (-5.79,5.79):b.box(cream,x+xx,y,35.69,.29,11.47,.55)
        b.box(cap(topstone),x,y,35.67,11.91,11.96,.092)
        for v in grid(5,11.88):
            b.box(ash,x+v,y,35.773,.052,11.87,.042)
            b.box(ash,x,y+v,35.819,11.85,.06,.045)
        return
    b.box(cream,x,y,31.94,5.42,5.33,5.4)
    b.box(cap(ivory),x,y,37.3,6.36,6.5,.37)


def central(b):
    # Pale central wing with a dark projecting red brick panel.
    b.box(cream,0,233,6.11,58,25,31.33)
    b.box(stone,0,236,.19,58,23,6.08)
    b.box(cap(topstone),0,233,37.44,58.51,25.51,.18)
    repeat(pitched(58.,25.,37.61,4.15),0,233)
    for x in grid(7,56):
        arcade(b,x,220.81,8)
    b.box(stone,28,220.81,.13,1.38,1.27,5.65)
    b.box(stone,0,220.49,6.29,58.2,.6,31.2)
    for i,x in enumerate(grid(19,55.9)):
        if abs(x)>12.8:
            for k in range(6):
                z=6.43+k*3.91
                lights(b,x,220.07,z,1.56,2.83)
                b.box(ivory,x+.94,219.998,z-.176,.18,.39,3.76)
                b.box(ash,x,220.02,z-.15,1.77,.31,.14)
        lights(b,x,220.07,30.65,1.14,3.03)
        lights(b,x,220.07,35.19,1.07,1.13)
        for u in (-1,1):
            b.box(cream,x+u*1.17,220,30.39,.25,.43,3.92)
    for z,d,h1,m in [(29.89,.99,.45,stone),(30.27,1.21,.18,ivory),(34.36,1.25,.27,stone),
                     (34.62,1.15,.1,ash),(36.85,1.14,.29,stone),(37.13,1.46,.38,ivory)]:
        b.box(m,0,220.21,z,58.53,d,h1)
    for s in (-1,1):
        b.box(stone,s*28,220,6.26,2.4,1.33,31.27)
        b.box(cream,s*27.15,219.29,6.26,.40,.23,31.18)
    b.box(brick,0,218.98,6.16,24.52,3.25,24.88)
    for z,h1,depth,m in [(30.25,.4,1,brick2),(30.67,.51,1.2,brick),(31.19,.13,1.4,cap(stone))]:
        b.box(m,0,217.39,z,24.89,depth,h1)
    for i,x in enumerate(grid(9,22.45)):
        b.box(brick2,x-1.225,217.35,6.34,.40,.41,23.92)
        for j in range(6):
            z=6.34+j*3.97
            lights(b,x,217.22,z+.13,1.91,2.96,True)
            b.box(stone,x,217.17,z+3.05,1.89,.30,.91)
            face(b,cream,x,217.01,z+3.16,1.67,.65)
    b.box(brick2,11.19,217.35,6.34,.40,.41,23.92)
    for s in (-1,1):
        b.box(brick2,s*11.98,217.21,5.83,.98,.93,24.81)
    # Layered portal with recessed glazing and a gold bilingual cartouche.
    b.box(cream,0,218.31,1.0,13.41,2.35,8.99)
    b.box(glasses[0],0,216.92,.56,8.8,.58,7.01)
    for x in grid(6,8.11):
        lights(b,x,216.46,.96,1.30,4.42)
        b.box(bronze,x+.643,216.35,.81,.099,.11,5.41)
    for z in [4.55,5.21,7.29]:
        b.box(slate,0,216.32,z,8.58,.21,.21)
    b.box(stone,0,215.33,7.38,14.2,4.7,4.69)
    b.box(cream,0,213.0,8.22,10.39,.54,3.38)
    for k in range(3):
        b.box(ivory,0,213.06,7.44+k*.24,12,.92,.13)
    b.box(cap(ivory),0,215.16,12.07,14.8,5.11,.37)
    b.box(light if NIGHT or GOLD else ash,0,213.33,7.28,8.8,.39,.19)
    for s in (-1,1):
        for j,x in enumerate((4.51,5.19,5.96,6.67)):
            b.box(stone,x*s,215.32+j*.16,.82,.78,5.37,7.55 if j<2 else 11.78)
            b.box(ivory,x*s,212.69+j*.16,.88,.37,.19,7.54 if j<2 else 11.83)
        b.box(cream,6.21*s,215.08,.34,3.7,5.46,1.08)
    for j in range(5):b.box(cap(stone),0,215.3-j*.515,.094,15.47+j*.68,5.23,.84-.162*j)
    # Recessed black expansion joints to either side.
    for s in (-1,1):
        b.box(glasses[1],s*33.39,232.4,.22,8.9,17.15,31.2)
        for v in grid(6,8.67,33.39*s):b.box(slate,v,223.72,.33,.124,.27,31)
        for j in range(8):b.box(ash,s*33.39,223.75,3.88*(j+1),8.87,.24,.22)
    for j in (-1,1):
        e=Batch()
        for u in grid(8,24):
            for k in range(8):
                lights(e,u,-.11,1.07+4.41*k,1.65,2.94,True)
        e.done("泓理楼 · 端墙",(j*29,233,0),j*pi/2)
    repeat(facade_strip(58.,37.45,9,'white'),0,245.54,0,pi)


def _west_terrace(b):
    """The south-west roof at 01:59–02:03. Keep the stair garden and services clear."""
    base=31.34
    b.box(turf,-81.8,232,base,85.9,16.41,.105)
    b.box(cap(pave),-81.8,239.27,31.45,85.96,1.63,.065)
    b.box(cap(pave),-81.8,225.12,31.45,85.96,1.72,.065)
    for x in (-121.8,-94.29,-70.8,-53.52):
        b.box(cap(pave),x,232,31.455,1.54,12.2,.07)
    # A circular lawn edged by a paved annulus and a low retaining wall.
    x,y=-81.03,232.12
    disc(b,cap(pave),x,y,31.535,5.36,6.72,n=56)
    for i in range(56):
        a=tau*(i+.5)/56
        b.box(cream,x+5.32*cos(a),y+5.32*sin(a),31.445,.603,.24,.53,a+pi/2)
    disc(b,turf,x,y,31.88,.001,5.3,n=56)
    disc(b,cap(stone),x,y,31.98,5.18,5.47,n=56)
    for xx in (-116,-99,-91,-72,-53,-44):
        for yy in (226.84,237.56):
            b.box(cap(plant),xx,yy,31.45,4.86,1.31,.58)
    # Glass pavilion, deep porch and thin silver standing-seam skylight.
    x=-106.5;y=232.69
    b.box(cap(bronze),x,y,31.47,18.39,10.42,.27)
    b.box(glasses[0],x-1.78,y,31.73,14.38,9.41,4.32)
    b.box(glasses[1],x+6.96,y+2.64,31.73,3.05,4.12,4.32)
    for s in (-1,1):
        for dx in grid(11,14.33,x-1.78):
            b.box(dark,dx,y+s*4.727,31.74,.092,.162,4.32)
        for t in (-1,1):
            b.box(bronze,x+8.69*s,y+t*4.89,31.73,.21,.21,4.38)
    b.box(bronze,x,y,36.03,19.88,11.74,.23)
    b.box(cap(ash),x,y,36.26,19.92,11.79,.09)
    b.box(slate,x,y,36.35,17.78,10.21,.41)
    b.box(cap(topstone),x,y,36.76,17.97,10.33,.107)
    for dx in grid(11,17.86,x):b.box(cap(ash),dx,y,36.87,.046,10.32,.036)
    for j in grid(6,10.19,y):b.box(cap(ash),x,j,36.91,17.96,.039,.034)
    for i in range(3):b.box(cap(bronze),x+9.31+i*.32,y-2.54,31.467,.32,4.64,.232-i*.071)
    # Light-coloured service house with outside stair access.
    b.box(cream,-58.82,232.28,31.48,8.66,7.39,4.32)
    b.box(cap(stone),-58.82,232.28,35.8,9.17,7.73,.38)
    b.box(slate,-58.82,228.53,32.17,3.89,.14,1.59)
    for i in range(7):b.box(ash,-58.82,228.38,32.25+i*.213,3.88,.166,.086)
    for i in range(22):b.box(cap(ash),-64.11,229.28+i*.29,31.48+.207*i,1.21,.31,.21)
    for xx in (-64.66,-63.56):
        b.line(slate,(xx,229.27,32.59),(xx,235.4,37.0),.071)
        for j in range(8):b.pole(slate,xx,229.28+.87*j,31.65+.621*j,.031,1.02,n=6)
    for x,y in ((-119.12,232.8),(-95.71,232.5),(-68,233.1),(-47.14,228.1)):
        for i in range(3):
            yy=y+(i-1)*2.09
            b.box(cream,x,yy,31.49,2.02,1.91,1.63)
            b.box(cap(stone),x,yy,33.12,2.081,1.956,.128)
            for u in (-.46,.46):
                b.pole(slate,x+u,yy,33.248,.39,.081,n=12)
                b.pole(cap(ash),x+u,yy,33.329,.26,.061,n=10)
            b.pole(white,x-1.67,yy,31.44,.178,2.84,n=10)
            b.pole(cap(white),x-1.67,yy,34.28,.265,.088,n=10)
            b.line(white,(x-1.67,yy,32.14),(x-.82,yy,32.14),.225)
        b.box(ash,x+1.37,y,31.55,.55,6.82,.38)
    for x in grid(39,84.98,-81.8):
        b.pole(slate,x,222.49,31.32,.033,.86,n=6)
    b.box(slate,-81.8,222.49,32.16,85.74,.071,.078)


def hongli():
    layer('04  泓理楼 · Hongli')
    b=Batch()
    central(b)
    bays=[side_bay() for _ in range(7)]
    for s in (-1,1):
        # Three courtyards: inner slopes, flat garden roofs and four corner towers.
        x=81.8*s
        b.box(brick,x,231.86,6.2,88,19.95,24.93)
        b.box(cream,x,233.43,.15,88,16.82,6.09)
        b.box(cap(topstone),x,231.89,31.1,88.35,20.16,.21)
        for dx in grid(11,88,x):repeat(choice(bays),dx,221.51)
        b.box(stone,x+44,221.51,.11,1.38,1.27,5.09)
        repeat(facade_strip(88.,31.3,7,'red'),x,241.84,0,pi)
        for t in (-1,1):
            repeat(facade_strip(19.91,31.31,7,'red'),x+t*44,231.86,0,t*pi/2)
            b.box(cap(stone),x+43.8*t,231.86,31.31,.53,19.9,.37)
            b.box(cap(stone),x,231.86+9.79*t,31.31,88,.48,.37)
        if s<0:
            _west_terrace(b)
            for dx in (-123.65,-91.06,-88.9,-73.71,-56.71):
                for yy in (227.11,237.68):tree(dx,yy,31.47,.32,-1)
        for dx in (grid(5,83,x) if s>0 else ()):
            b.box(turf,dx,232.22,31.34,12.98,11.55,.11)
            for t in (-1,1):
                b.box(cap(plant),dx,231.96+5.55*t,31.46,12.37,.87,.76)
                tree(dx+3.92*t,229,31.47,.32,-1)
        for dx in ((x-24,x+24) if s>0 else ()):
            b.box(glasses[1],dx,233.4,31.32,11,9,2.89)
            for q in grid(7,11,dx):b.box(slate,q,228.84,31.35,.11,.19,2.86)
            b.box(cap(slate),dx,233.4,34.2,11.63,9.66,.28)
        for yc in (225.27,310.24):tower(b,s*131.97,yc)
        block(s*132,268.2,72.24,13.2,29.51,7,False,pi/2)
        block(x,309.88,88,15.58,30.43,7)
        block(s*40,266.98,70.21,23.5,33.42,8,True,pi/2,rise=4.05)
        b.box(turf,87*s,272,.14,69.6,58.4,.11)
        b.plane(pave,87*s,272,.28,3.79,58.4)
        b.plane(pave,88*s,270,.29,71,3.14)
        for v in (-1,1):
            for t in grid(6,50,272):
                tree(s*86+27*v,t,.25,.85,-1)
            b.box(cap(plant),s*86+13*v,250,.25,20,3.25,.65)
            b.box(cap(plant),s*86+13*v,295,.25,20,3.25,.65)
    block(0,305.5,59,26.7,34.37,8,True)
    b.box(turf,0,269,.12,55.08,46.28,.08)
    b.plane(pave,0,269,.237,51.6,3.41)
    b.plane(pave,0,269,.245,4.2,46.89)
    b.done("泓理楼 · 拱廊及三庭院")

def track_loop(b,rubber):
    # Two-cut corner rounding preserves the characteristic short sides and chamfers.
    pts=[(-91.33,185.55),(-102.19,183.46),(-113.5,172.08),(-116.75,158.1),(-113.85,127.69),
         (-107.52,113.7),(-72.69,81.04),(-65.05,74.55),(-.92,73.27),(54.81,72.16),
         (66.98,76.97),(109.75,119.5),(113.02,127.09),(113.57,167.54),(109.18,176.22),
         (96.41,186.42),(-1.73,185.96)]
    for n in range(3):
        pts=[(x*(1-t)+u*t,y*(1-t)+v*t) for (x,y),(u,v) in zip(pts,pts[1:]+pts[:1]) for t in (.16,.84)]
    def normal(i):
        a=Vector(pts[i-1]);c=Vector(pts[(i+1)%len(pts)]);t=(c-a).normalized()
        return (-t.y,t.x)
    normals=[normal(i) for i in range(len(pts))]
    def band(start,end,z,m):
        verts=[(x+d*nx,y+d*ny,z) for (x,y),(nx,ny) in zip(pts,normals) for d in (start,end)]
        n=len(verts)
        b.geom(m,verts,[(i,(i+2)%n,(i+3)%n,i+1) for i in range(0,n,2)])
    band(-2.43,2.43,.229,cap(ash))
    band(-2.24,2.24,.24,rubber)
    for t in (-2.16,0,2.16):band(t-.035,t+.035,.246,cap(paint))
    b.strip(rubber,(-1.8,196),(-.9,60),.251,3.69)
    for s in (-1,1):b.strip(cap(paint),(-1.8+s*1.79,196),(-.9+s*1.79,60),.255,.067)


def fence(b,A,B,color,h=4.09):
    x,y=A;u,v=B;D=hypot(u-x,v-y)
    a=atan2(v-y,u-x);N=round(D/3.1)
    for i in range(N+1):
        t=i/N
        b.pole(color,x+(u-x)*t,y+(v-y)*t,.19,.069,h,n=6)
    for z in (.29,h*.53,h+.126):b.box(color,(x+u)/2,(y+v)/2,z,D,.069,.073,a)
    # Repeated narrow ribbons keep the fence transparent and avoid a dense alpha shader.
    nx,ny=.009*cos(a),.009*sin(a)
    for t in grid(round(D/.162),1,.5):
        X=x+(u-x)*t;Y=y+(v-y)*t
        b.poly(color,[(X-nx,Y-ny,.24),(X+nx,Y+ny,.24),(X+nx,Y+ny,h+.125),(X-nx,Y-ny,h+.125)])
    for z in grid(max(2,int(h/.24)),h,h*.5+.2):
        b.poly(color,[(x,y,z),(u,v,z),(u,v,z+.019),(x,y,z+.019)])


def court_markings(b,x,y,hoops,rust,coating,green):
    W=15 if hoops else 10.97
    D=28 if hoops else 23.77
    b.plane(cap(rust),x,y,.36,18.64,31.82)
    b.plane(cap(coating),x,y,.37,16.62 if hoops else 14.08,29.56)
    def line(X,Y,w,d,z=.388):b.plane(cap(paint),x+X,y+Y,z,w,d)
    for t in (-1,1):
        line(t*W/2,0,.087,D)
        line(0,t*D/2,W,.087,.389)
        if hoops:
            b.plane(cap(rust),x,y+t*11.10,.375,4.9,5.8)
            for s in (-1,1):
                line(s*2.45,t*11.1,.077,5.8)
                line(s*6.62,t*12.55,.078,2.9)
            line(0,t*8.2,4.97,.08)
            a=pi if t>0 else 0
            disc(b,cap(paint),x,y+8.2*t,.392,1.77,1.85,a,pi,n=26)
            disc(b,cap(paint),x,y+12.46*t,.392,6.71,6.79,a+.18,pi-.36,n=42)
            # Trussed basket stanchion, backboard, rim and tapered net.
            b.box(green,x,y+15.26*t,.39,1.11,1.17,.43)
            b.box(green,x,y+15.26*t,.82,.32,.29,3.12)
            b.line(green,(x,y+15.26*t,2.29),(x,y+13*t,3.6),.16)
            b.line(green,(x,y+15.26*t,3.89),(x,y+12.89*t,3.59),.11)
            b.box(museum,x,y+12.82*t,3.27,1.82,.09,1.06)
            for s in (-1,1):
                b.box(white,x+s*.88,y+12.73*t,3.27,.055,.07,1.06)
                b.box(white,x+s*.34,y+12.73*t,3.44,.061,.07,.48)
            for z in (3.27,4.29):b.box(white,x,y+12.73*t,z,1.8,.065,.064)
            b.box(white,x,y+12.73*t,3.9,.68,.065,.06)
            b.box(red,x,y+12.65*t,3.41,.16,.36,.063)
            for j in range(12):
                def rim(k,R,z):return (x+R*cos(k*tau/12),y+12.38*t+R*sin(k*tau/12),z)
                b.line(red,rim(j,.235,3.44),rim(j+1,.235,3.44),.039)
                b.line(white,rim(j,.235,3.43),rim(j+.5,.13,3.04),.014)
        else:
            line(t*4.115,0,.075,23.77)
            line(0,t*6.4,8.23,.075)
            b.pole(green,x+5.96*t,y,.37,.059,1.12,n=6)
    if hoops:
        line(0,0,W,.088)
        disc(b,cap(rust),x,y,.381,.001,1.8,n=34)
        disc(b,cap(paint),x,y,.394,1.76,1.84,n=34)
    else:
        line(0,0,.075,12.8)
        for z in grid(11,.97,.88):b.box(green,x,y,z,11.91,.023,.024)
        b.box(white,x,y,1.37,12.02,.082,.078)


def goal(b,x,y,angle,w=6.9,h=2.37):
    s=sin(angle);c=cos(angle)
    def pt(dx,dy,z):return (x+c*dx-s*dy,y+s*dx+c*dy,.248+z)
    for t in (-1,1):
        b.line(white,pt(t*w/2,0,0),pt(t*w/2,0,h),.091)
        b.line(white,pt(t*w/2,.9,0),pt(t*w/2,0,h),.073)
        b.line(white,pt(t*w/2,0,0),pt(t*w/2,.9,0),.07)
    b.line(white,pt(-w/2,0,h),pt(w/2,0,h),.101)
    b.line(white,pt(-w/2,.9,.068),pt(w/2,.9,.068),.07)
    for u in grid(round(w/.24),w):b.line(ash,pt(u,.89,0),pt(u,0,h),.018)
    for t in grid(11,1,.5):b.line(white,pt(-w/2,.89*(1-t),h*t),pt(w/2,.89*(1-t),h*t),.014)


def floodlight(b,x,y,h):
    b.pole(ash,x,y,.21,.47,.41,n=12)
    b.pole(white,x,y,.51,h*.012,h-.6,h*.0058,n=9)
    count=8 if h>10 else 2
    R=1.22 if h>10 else .44
    for j in range(count):
        a=tau*j/count
        b.line(white,(x,y,h-.47),(x+R*cos(a),y+R*sin(a),h),.091)
        b.box(slate,x+R*cos(a),y+R*sin(a),h-.12,R*.54,R*.43,.19,a)
        b.box(bulb if NIGHT else white,x+R*cos(a),y+R*sin(a),h-.183,R*.49,R*.37,.063,a)


def pine_mesh(n):
    b=Batch();H=r(6.5,8.31)
    b.pole(trunk,0,0,.12,.16,H,.027,n=9)
    b.pole(white,0,0,.12,.165,1.13,.151,n=9)
    for j in range(34):
        f=j/34;a=j*2.4+n
        z=H*(.25+f*.72);radius=r(.83,1.05)*(2.24-1.96*f)
        b.line(trunk,(0,0,z),(radius*cos(a),radius*sin(a),z-.21*radius),.043)
        for l in range(8):
            X=radius*(.23+.094*l)*cos(a);Y=radius*(.23+.094*l)*sin(a)
            Z=z-.13*radius+.17*sin(l*2.1)
            spread=r(.28,.64)*(1-.58*f)
            for k in range(7):
                theta=a+k*2.397
                dx=spread*cos(theta);dy=spread*sin(theta)
                d=r(-.34,.3)
                m=snow if SNOW and k%3==0 else leaves[choice((0,3,4))]
                b.poly(m,[(X-dy*.24,Y+dx*.24,Z+.18),(X-dx,Y-dy,Z-.27+d),
                          (X+dy*.31,Y-dx*.31,Z-.045),(X+dx,Y+dy,Z-.23-d)])
    return b.mesh("雪松 · 场边")


def playing_fields():
    layer('18  中心绿地 · 林间跑道与运动场')
    b=Batch()
    rubber=mat('绿色慢跑道','46786C',.69,texture=.76,bump=.009,wet=True)
    rust=mat('篮球场 · 红胶','AF565B',.64,texture=.82,bump=.004,wet=True)
    coating=mat('篮球场 · 绿胶','668067',.68,texture=.95,bump=.004,wet=True)
    green=mat('运动场深绿围网','195045',.47,.27)
    b.plane(turf,0,129,.162,282.5,136)
    # The visual references show two unmarked, partly worn natural grass pitches.
    if SNOW:
        park=snow
    else:
        from finishes import texture
        park=mat('操场 · 天然草皮','58643F',.82,texture=.107,bump=.046,wet=True)
        texture(park,'leafy_grass',4.67,.82,(.88,1.53,.81),.023,garden=True)
    b.plane(park,0,129.5,.18,236.41,121.3)
    track_loop(b,cap(rubber))
    for s in (-1,1):
        for y in (82,177):
            goal(b,s*36,y,pi if y==82 else 0)
        for x in (12,59):
            goal(b,s*x,114 if x==12 else 142,-s*pi/2 if x==59 else s*pi/2,3.8,1.65)
        goal(b,s*49,89,.19+pi,4.5,1.76)
        floodlight(b,72*s,94,18.1)
        floodlight(b,83*s,174,18.1)
        fence(b,(s*4.1,77.85),(s*68.7,77.85),green,3.38)
        fence(b,(s*3.8,181.6),(s*94.2,181.6),green,3.27)
        # Courts against the dormitories. Western basketball and eastern tennis.
        for y in ((82.62,114.51,146.4,178.29) if s<0 else (84.47,120.42,156.37)):
            court_markings(b,s*129.46,y,s<0,rust,coating,green)
        court_markings(b,s*110.7,82.62 if s<0 else 84.47,s<0,rust,coating,green)
        if s>0:
            from north_extra import badminton
            badminton(b,rust,coating,green)
            fence(b,(119.93,175.71),(139,175.71),green,3.11)
        fence(b,(s*139,66.5),(s*139,194.5),green)
        end=98.6 if s<0 else 102.21
        fence(b,(s*119.93,end),(s*119.93,194.5),green)
        fence(b,(s*101.08,66.5),(s*101.08,end),green)
        fence(b,(s*101.08,66.5),(s*139,66.5),green)
        fence(b,(s*101.08,end),(s*119.93,end),green)
        fence(b,(s*119.93,194.5),(s*139,194.5),green)
        for y in (67,98.6,130.4,162.3,194):
            for x in (119.7,139.34):floodlight(b,s*x,y,6.78)
    floodlight(b,-4.5,124,18.1)
    # 00:58 shows an open stair well beside the central green path.
    b.box(ash,-5.4,131,.19,3.77,7.63,.105)
    b.box(white,-5.4,127.34,.29,3.71,.26,1.73)
    b.box(cap(cream),-5.4,134.32,.296,3.54,1.19,1.63)
    b.box(slate,-5.4,131.02,.296,3.31,5.37,.043)
    for i in range(13):
        b.box(cap(ash),-5.4,133.56-i*.347,.344,2.88,.35,1.58-i*.118)
    b.box(cream,-5.4,130.21,.295,.14,5.46,1.66)
    for i in range(8):
        b.box(cap(cream),-5.46,135.06+.28*i,.25,2.3,.279,1.51-i*.189)
    for s in (-1,1):
        b.box(white,-5.4+s*1.75,131,.29,.257,7.75,1.74)
        b.box(cap(cream),-5.4+s*1.75,131,2.03,.33,7.82,.079)
        for u in grid(8,7.85,131):
            b.pole(slate,-5.4+s*1.75,u,2.11,.027,.79,n=5)
        b.box(slate,-5.4+s*1.75,131,2.88,.06,7.84,.061)
    # Flush paving, roadside benches, planting strips, limestone curbs.
    for yc in (42.81,62.34,194.05,215.98):
        width=216 if yc<50 else 274 if yc>210 else 210
        b.plane(pave,0,yc,.111,width,8.8 if yc>210 else 8)
        for s in (-1,1):
            for t in grid(13 if yc<50 else 15,width*.39,s*width*.279):
                b.box(stone,t,yc,.124,3.42,2.53,.18)
                b.box(turf,t,yc,.304,3.11,2.19,.069)
                if yc>210:tree(t,yc,.366,.63,-1)
                elif yc>60:tree(t,yc,.37,.68,-1)
                b.box(cap(plant),t,yc+.94,.38,3.1,.27,.35)
            b.box(cream,s*width*.27,yc+2.42,.167,width*.33,.35,.29)
            b.box(cap(plant),s*width*.27,yc+3.14,.19,width*.33,1.17,.61)
            for x in grid(4,width*.35,s*width*.276):
                b.box(ash,x,yc-1.94,.174,2.39,.67,.32)
                b.box(cap(bronze),x,yc-1.94,.49,2.52,.73,.133)
                b.box(bronze,x,yc-2.25,.64,2.52,.121,.31)
    for y in (52.,203.69):
        for x in grid(14,12):
            b.plane(paint,x,y,.123,.414,9.22)
        for x in grid(31,258):
            if abs(x)>9:b.plane(paint,x,y,.109,3.71,.11)
    b.plane(pave,0,196.84,.194,11,3.74)
    b.plane(pave,0,213.34,.173,28.11,6.73)
    b.plane(tile,0,221.83,.125,274.8,8.44)
    b.plane(cap(pave),0,218.57,.128,274.8,4.44)
    for x in grid(55,274.8):b.plane(tile,x,218.56,.131,.19,4.46)
    b.plane(pave,0,61.25,.187,13.81,6.24)
    b.done('中心绿地 · 篮球、足球与网球场')
    # The first version put two rows of trees through the running lane.
    # Keep their count while moving their roots to the planted verges.
    for obj in list(scene.objects):
        if obj.type!='MESH' or not obj.data.name.startswith(('行道树','林地','乔木')):continue
        x,y,z=obj.location
        if 70.9<y<83.3 and 32<abs(x)<113 and abs(z-.19)<.01:
            obj.location.y=66.76+r(-.7,.72)
    pines=[pine_mesh(i) for i in range(3)]
    for s in (-1,1):
        for row in (80,87,95):
            for k,y in enumerate(grid(5,56,144)):
                scale=r(.71,1.22)
                repeat(choice(pines),s*(row+r(-2.1,2.1)),y+r(-3.5,3.5),.187,r(0,tau),(scale,scale,scale))
        for t in grid(9,68,56*s):
            tree(t,68.0,.172,.65,-1)
    if not SNOW and not RAIN:
        from details import figure
        team=[figure(i) for i in range(5)]
        for y in (82.62,114.51,146.4,178.29):
            for j in range(8):
                repeat(choice(team),r(-135.64,-123.64),y+r(-10,10),.40,r(0,tau))
        for j in range(14):
            repeat(choice(team),choice((-1,1))*r(15,61),r(90,171),.182,r(0,tau))
        for j in range(8):
            repeat(choice(team),r(-1.96,.05),r(76,182),.263,choice((0,pi)))


def build_north():
    state=random.getstate()
    random.seed(249258)
    try:
        hongli()
        random.seed(32876)
        playing_fields()
        from north_extra import north_extra
        north_extra()
    finally:
        random.setstate(state)
