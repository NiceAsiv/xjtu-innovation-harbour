# SPDX-FileCopyrightText: 2026 NiceAsiv
# SPDX-License-Identifier: GPL-3.0-or-later
"""Minxing precinct. Local metres; plan fitted to the supplied vertical and SW views.
OSM constrains the roads, not the internal building survey. Keep trees linked and
their normal species names so the game exporter can replace them by instanced LODs.
"""
from college import (Batch, grid, repeat, cap, facade_strip, pitched, portico,
                     turret, brick, stone, ivory, cream, ash, pave,
                     pave2, tile, turf, plant, slate, dark,
                     topstone, glasses, pv, red, bronze, light, white,
                     ridge, roof, dormerroof, mat, NIGHT, GOLD)
from planting import tree, crown
import random
from math import pi, sin, cos, hypot, atan2

CX = 145
NAME = '敏行楼 · '


def _trees(x1,y1,x2,y2,n,scale=.93,z=.245):
    for t in grid(n,1,.5):
        x=x1+(x2-x1)*t+random.uniform(-.31,.31)
        y=y1+(y2-y1)*t+random.uniform(-.31,.31)
        tree(x,y,z,scale,random.choice((0,2,3,6,8,11,13)))


def _edge(label,x1,y1,x2,y2,h,f,z=0):
    # Segment order is counterclockwise on the exterior. Skip party walls.
    ob=repeat(facade_strip(round(hypot(x2-x1,y2-y1),3),h,f,'red'),
              (x1+x2)/2,(y1+y2)/2,z,atan2(y2-y1,x2-x1))
    ob.name=NAME+label+'窗廊'


def _wing(label,x0,x1,y0,y1,faces='SN',h=25.4,f=6,garden=False,base=.16):
    x=(x0+x1)/2;y=(y0+y1)/2;w=x1-x0;d=y1-y0
    b=Batch()
    b.box(brick,x,y,base,w,d,h-base-.02)
    b.box(stone,x,y,base,w+.04,d+.04,(h-base)/f)
    b.box(stone,x,y,h-(h-base)/f,w+.05,d+.05,(h-base)/f)
    b.box(cap(topstone),x,y,h,w+.42,d+.42,.21)
    for k,(u,v,p,q) in zip('SENW',((x0,y0,x1,y0),(x1,y0,x1,y1),
                                   (x1,y1,x0,y1),(x0,y1,x0,y0))):
        if k in faces:_edge(label,u,v,p,q,h-base+.16,f,base-.16)
    if garden:
        # Two roof parterres and a paved service cross on each bay.
        for t in (-1,1):
            b.box(cap(cream),x+t*(w-.4)/2,y,h,.42,d,.85)
            b.box(cap(cream),x,y+t*(d-.4)/2,h,w-.4,.42,.85)
        a=pi/2 if d>w else 0
        W,D=max(w,d),min(w,d)
        def pos(u,v):return (x+u*cos(a)-v*sin(a),y+u*sin(a)+v*cos(a))
        b.plane(_planting_palette()[1],x,y,h+.24,W-2,D-2,a)
        b.plane(pave,x,y,h+.255,W-1.1,1.9,a)
        bays=max(1,round(W/24))
        for i,u in enumerate(grid(bays,W-3)):
            p,q=pos(u,0)
            b.plane(pave,p,q,h+.27,1.72,D-1.45,a)
            if not i%3:
                p,q=pos(u+1,0)
                b.box(stone,p,q,h+.25,8.6,7.3,2.63,a)
                b.box(cap(ivory),p,q,h+2.88,9.3,7.84,.26,a)
                if W>35:
                    for j in grid(6,8.7):
                        for k in grid(4,7):
                            b.box(cap(pv),*pos(u+1+j,k),h+3.14,1.37,1.69,.12,a)
            for v in (-1,1):
                _roof_bed(b,pos,a,u,v,D,h,(W-3)/bays,i)
                for t in (1.8,4.9,7.1):
                    tree(*pos(u+t,v*D*.29),h+.26,.36,-1)
    b.done(NAME+label)


def _north():
    _wing('西翼花园顶',40,60,-766,-562,'SWN',garden=True)
    _wing('东翼花园顶',230,250,-678,-562,'SEN',garden=True)
    for x in (60,230):
        _edge('北院侧翼',x,-654 if x==60 else -581,x,-581 if x==60 else -654,25.4,6)
    _edge('西天井',60,-747,60,-678,25.4,6)
    for label,x0,x1,x2,x3 in [('西',60,110,60,89),('东',180,230,201,230)]:
        _wing('北横楼'+label+'段',x0,x1,-581,-562,garden=True)
        _wing('中横楼'+label+'段',x2,x3,-678,-654,garden=True)
    _wing('西天井南横楼',60,89,-766,-747,garden=True)
    _wing('北院红瓦正楼',110,180,-587,-561,'SENW',27.5,7)
    # Five dormers on each long face, as on the supplied roof photograph.
    ob=repeat(pitched(62,26,27.82,4.62),CX,-574,scale=(72.24/64.24,1,1))
    ob.name=NAME+'北院五开间老虎窗瓦顶'
    b=Batch()
    for x,y in ((45,-567),(45,-673),(245,-567)):
        turret(b,x,y,25.4)
    b.done(NAME+'风帆广场侧及东北角塔')


def _dormer():
    # Local +Y runs upslope. Recessed glass, paired mullions, gabled cheeks.
    b=Batch()
    b.box(cream,0,2,-.09,2.73,4.3,1.36)
    b.box(glasses[0],0,-.17,.04,2.24,.1,1.09)
    b.box(slate,0,-.245,.04,.056,.06,1.14)
    b.poly(cream,[(-1.39,-.159,1.26),(1.39,-.159,1.26),(0,-.159,2.12)])
    b.poly(dark,[(-1.06,-.207,1.12),(1.06,-.207,1.12),(0,-.207,1.88)])
    for t in (-1,1):
        b.line(ivory,(t*1.48,-.26,1.22),(0,-.26,2.13),.135)
        b.box(ivory,t*1.19,-.26,0,.161,.15,1.23)
        p=[(0,-.39,2.2),(t*1.57,-.39,1.29),(t*1.57,3.85,1.29),(0,6.12,2.2)]
        b.poly(cap(dormerroof),p if t>0 else p[::-1])
    b.box(cap(stone),0,-.25,-.05,2.7,.42,.14)
    return b.mesh(NAME+'坡顶老虎窗')


def _ring_roof():
    # One continuous court roof. Four ridge corners meet on the diagonals,
    # including valleys at the inner eaves; no flat-ended hips atop one another.
    b=Batch();dormer=_dormer()
    eave=27.84;rise=4.63
    for x,y,a,length in ((145,-794,0,88),(189,-730,pi/2,128),
                         (145,-666,pi,88),(101,-730,-pi/2,128)):
        def pt(u,v,z):return (x+u*cos(a)-v*sin(a),y+u*sin(a)+v*cos(a),z)
        L=length/2
        b.line(cap(ridge),pt(-L,0,eave+rise),pt(L,0,eave+rise),.39,.26)
        for s in (-1,1):
            # Local negative Y faces the street, positive Y the garden.
            v=s*13;w=L-v
            pts=[pt(-w,v,eave),pt(w,v,eave),pt(L,0,eave+rise),pt(-L,0,eave+rise)]
            b.poly(cap(roof),pts if s==-1 else pts[::-1])
            b.line(cap(ridge),pts[1],pts[2],.29,.25)
            b.line(bronze,pt(-w,v,eave-.17),pt(w,v,eave-.17),.21,.27)
            # Return at each hip mitres to the next wing in plan.
            lower=[pt(-w,v,eave-.67),pt(w,v,eave-.67)]
            lip=[lower[0],lower[1],pts[1],pts[0]]
            b.poly(cream,lip if s<0 else lip[::-1])
            inset=v-s*1.8
            soffit=lower+[pt(L-inset,inset,eave-.67),pt(inset-L,inset,eave-.67)]
            b.poly(cream,soffit[::-1] if s<0 else soffit)
            for i in range(1,29):
                t=i/29;z=eave+t*rise
                span=L-v*(1-t)
                b.line(cap(dormerroof),pt(-span,v*(1-t),z),pt(span,v*(1-t),z),.06,.052)
            for u in grid(round(length/.56),length):
                if abs(u)>L-13:continue
                b.line(cap(roof),pt(u,v,eave+.036),pt(u,0,eave+rise+.036),.065,.057)
            slots=grid(14,109) if length==128 else grid(10,76)
            for u in slots:
                if (y==-666 and abs(u)<23) or (y==-794 and abs(u)<15):continue
                repeat(dormer,*pt(u,9.88*s,eave+rise*.24),a+(pi if s>0 else 0))
    b.done(NAME+'南院四翼连续红瓦与内外斜脊')


def _gate():
    # Through passage at the south end. Its three openings are real voids.
    _wing('南门三拱上层',132,158,-808,-782,'SENW',27.5,5,base=8.64)
    b=Batch()
    for u in (-12,-4,4,12):
        b.box(stone,CX+u,-795,.16,2,26,8.5)
        b.box(cream,CX+u,-795,.16,2.29,26.55,.71)
        b.box(ivory,CX+u,-795,5.09,2.31,26.34,.24)
    for mid in (137,145,153):
        for i in range(16):
            a=i*pi/16;c=(i+1)*pi/16
            u=mid-3*cos(a);v=mid-3*cos(c)
            p=5.3+2.26*sin(a);q=5.3+2.26*sin(c)
            b.poly(cream,[(u,-808,p),(u,-782,p),(v,-782,q),(v,-808,q)])
            for y in (-808,-782):
                pts=[(u,y,p),(v,y,q),(v,y,8.67),(u,y,8.67)]
                b.poly(stone,pts if y==-808 else pts[::-1])
                b.line(ivory,(u,y,p+.05),(v,y,q+.05),.23,.24)
        for y in grid(5,25,-795):
            b.box(light if NIGHT or GOLD else white,mid,y,7.43,1.17,.38,.09)
    b.plane(tile,CX,-795,.195,26,28)
    b.box(cap(cream),CX,-807,27.44,27,4,.48)
    b.geom(cap(roof),[(132,-809,27.92),(158,-809,27.92),(158,-798,27.92),
                       (132,-798,27.92),(145,-794,32.51)],[(0,1,4),(1,2,4),(3,0,4)])
    for x in (132,158):
        b.line(cap(ridge),(x,-809,27.93),(145,-794,32.5),.32)
    b.done(NAME+'南门三联拱贯通通道')


def _south():
    for name,lo,hi in [('西',89,113),('东',177,201)]:
        _wing('南院'+name+'纵翼',lo,hi,-782,-678,'EW',27.5,7)
        _wing('南院南横楼'+name,lo if lo==89 else 158,132 if lo==89 else hi,-806,-782,'SW' if lo==89 else 'SE',27.5,7)
        _wing('南院北横楼'+name,lo if lo==89 else 164,126 if lo==89 else hi,-678,-654,'N',27.5,7)
        a,b=(113,126) if lo==89 else (164,177)
        _edge('内院北回廊',a,-678,b,-678,27.5,7)
        a,b=(113,132) if lo==89 else (158,177)
        _edge('内院南回廊',b,-782,a,-782,27.5,7)
    _gate();_ring_roof()
    _wing('内院主门厅',126,164,-685,-647,'SENW',30,7)
    b=Batch()
    b.box(cream,CX,-666,29.9,40,40,.55)
    for t in (-1,1):
        # Slightly raised north-south ridge over the main portico.
        q=[(CX-20,-666+t*20,30.45),(CX+20,-666+t*20,30.45),(CX,-666+t*9,36.15)]
        b.poly(cap(roof),q if t<0 else q[::-1])
        q=[(CX+t*20,-686,30.45),(CX+t*20,-646,30.45),(CX,-657,36.15),(CX,-675,36.15)]
        b.poly(cap(roof),q if t>0 else q[::-1])
        for s in (-1,1):
            b.line(cap(ridge),(CX+t*20,-666+s*20,30.47),(CX,-666+s*9,36.16),.33)
        for y in (-683,-649):
            b.box(brick,CX+t*18.66,y,.16,1.42,4.8,30.9)
            b.box(cap(ivory),CX+t*18.66,y,31,1.85,5,.32)
    b.line(cap(ridge),(CX,-675,36.16),(CX,-657,36.16),.37)
    b.done(NAME+'中部门厅高起四坡顶')
    # The photographed four piers face the wooded courtyard, not the road.
    portico(Batch(),CX,-686.38,29,12,0,"敏行楼")

def _round(b,m,x,y,w,d,r,z):
    pts=[]
    for i,(u,v) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1))):
        for j in range(11):
            a=(i+j/10)*pi/2
            pts.append((x+u*(w/2-r)+r*cos(a),y+v*(d/2-r)+r*sin(a),z))
    b.poly(m,pts)


from functools import lru_cache
from materials import SNOW


@lru_cache(None)
def _planting_palette():
    # The campus-wide grass finish is too bright in this sheltered court.
    from finishes import texture
    lawn=mat(NAME+'北院 · 细叶草坪','274E39',.93,texture=.19,bump=.013)
    if not SNOW:
        texture(lawn,'leafy_grass',1.67,.55,(.21,.66,.34),.023,garden=True)
    sedum=mat(NAME+'屋顶 · 景天草甸','516535',.91,texture=.48,bump=.021)
    bushes=tuple(mat(NAME+'修剪灌木 '+c,c,.81,texture=3.8,bump=.035)
                 for c in ('23452D','3B5C2D','587333','738D39','624339'))
    return cap(lawn),cap(sedum),bushes


def _roof_bed(b,pos,a,u,v,D,h,width,index):
    # 02:37 in the low pass: alternating sedum beds, clipped globes and a
    # narrow perimeter hedge. Preserve the cross paths and equipment access.
    _,_,greens=_planting_palette()
    z=h+.26; reach=min(10.3,width*.5-.82)
    start=4.43 if index%3==0 else 1.53
    limit=D*.5-1.36
    if limit<=start:return
    mid=(start+limit)/2
    m=greens[(index+(v>0)*2)%5]
    b.box(cap(m),*pos(u-(reach+1.32)/2,v*mid),z,reach-1.32,limit-start,.205,a)
    b.box(cap(greens[1]),*pos(u+reach*.49,v*(limit-.37)),z,reach-.99,.72,.61,a)
    b.box(cap(greens[2]),*pos(u-1.42,v*mid),z,.53,limit-start,.47,a)
    state=random.getstate()
    try:
        random.seed(7111+int(abs(sum(pos(u,v)))*100))
        for k in range(2):
            for j in range(5):
                size=random.uniform(.62,.89) if not k else random.uniform(.43,.64)
                p,q=pos(u-2.76-j*1.48+k*.27,v*(start+1.1+k*1.36))
                crown(b,greens[(index+j//3+2-k)%4],p,q,z+.16+.72*size,
                      size,size*.97,size,8,.058)
    finally:
        random.setstate(state)


def _hedge(b,x,y,length,a,z,seed):
    # Small layered clumps with occasional breaks; no extra scene instances.
    greens=_planting_palette()[2]
    state=random.getstate()
    try:
        random.seed(seed)
        for j,u in enumerate(grid(max(2,round(length/1.39)),length)):
            if j%17==8:continue
            v=random.uniform(-.29,.29)
            h=random.uniform(.41,.73)
            crown(b,greens[random.choice((0,0,1,1,2,3))],x+u*cos(a)-v*sin(a),
                  y+u*sin(a)+v*cos(a),z+h*.7,.91,.91,h,6,.174)
    finally:
        random.setstate(state)


def _fringe():
    # A short, linked clump only at the straight margins of the lawn.
    if SNOW:return
    b=Batch();rng=random.Random(844)
    colours=_planting_palette()[2][:3]
    for _ in range(118):
        x=rng.uniform(-1.52,1.52);y=rng.uniform(-.28,.28)
        for j in range(4):
            a=j*pi*.5+rng.uniform(-.35,.35);u=cos(a);v=sin(a)
            h=rng.uniform(.064,.162)
            b.poly(rng.choice(colours),[(x-.012*v,y+.012*u,0),(x+.012*v,y-.012*u,0),
                   (x+.039*u+.007*v,y+.039*v-.007*u,h*.6),(x+.098*u,y+.098*v,h)])
    me=b.mesh(NAME+'北院软草边')
    for t in (-1,1):
        for x in (89,110,129,158,179,201):
            repeat(me,x+rng.uniform(-2,2),-620+t*22.15,.214,rng.choice((0,pi)))


def _garden():
    b=Batch()
    # North garden: continuous rounded lawn, outer promenade and stone crossing.
    b.plane(pave,CX,-618,.164,170,74)
    _round(b,tile,CX,-620,162,55,16,.178)
    slab=mat(NAME+'北院步道 · 灰褐火烧板','A69A88',.72,texture=1.24,wet=True,bump=.004)
    _round(b,slab,CX,-620,161.3,54.3,15.65,.185)
    _round(b,ash,CX,-620,153,46,11.5,.194)
    _round(b,_planting_palette()[0],CX,-620,152.48,45.48,11.24,.216)
    _fringe()
    b.plane(ash,CX,-617,.224,4.58,59.96)
    for y in grid(30,59.91,-617):
        w=7.7 if abs(y+620)<4.1 else 4.49
        for x in grid(3,w,CX):
            b.plane(slab,x,y,.234,w/3-.033,1.963)
    for t in (-1,1):
        x=CX+t*41
        b.box(_planting_palette()[1],x,-589.53,.168,70,3.6,.16)
        _hedge(b,x,-590.1,67,0,.33,64+t)
        _hedge(b,CX+t*46,-650.1,42,0,.18,79+t)
        for y in (-605,-635):_hedge(b,CX+t*82,y,18,pi/2,.18,1010+t+y)
        _trees(x-35,-589.5,x+35,-589.5,13,.93,.33)
        for y in (-606,-634):_trees(CX+t*82,y-9,CX+t*82,y+9,4,.88)
        _trees(CX+t*23,-649,CX+t*68,-649,8,.77)
        b.plane(tile,CX+t*81,-620,.204,6.5,8)
        b.plane(pave2,CX+t*81,-620,.215,6.2,7.6)
    b.done(NAME+'内场 · 圆角草坪与石板路')
    # Second courtyard. The treed island has a clear loop and paved forecourt.
    b.plane(pave,CX,-730,.167,64.2,104.2)
    for x in grid(13,63.9,CX):
        b.plane(ash,x,-730,.178,.046,103.9)
    for y in grid(24,103,-730):
        b.plane(ash,CX,y,.181,63.8,.041)
    for w,d,r,z,m in [(48,80,18,.189,ash),(47.4,79.4,17.7,.197,tile),
                      (34,66,11,.21,pave2),(32.6,64.6,10.3,.222,turf)]:
        _round(b,m,CX,-736,w,d,r,z)
    for y in (-696,-776):
        b.plane(tile,CX,y,.202,13,12.3)
        for t in (-1,1):
            b.plane(pave2,CX+t*6.15,y,.208,.43,12.3)
    for t in (-1,1):
        for i in (-1,1):
            _round(b,turf,CX+i*13.35,-696.2+t*1.77,10.3,3.51,1.7,.214)
        x=CX+t*26.6
        b.box(turf,x,-734,.186,3.9,84,.11)
        _trees(x,-691,x,-776,16,.9,.30)
        for y in grid(8,77,-734):
            b.box(ash,x-t*2.55,y,.17,.53,2.2,.36)
            b.box(cap(cream),x-t*2.55,y,.53,.67,2.39,.14)
            b.pole(slate,x,y+2,.23,.091,3.56,n=8)
            b.pole(light if NIGHT or GOLD else cream,x,y+2,3.79,.209,.53,n=8)
            b.pole(cap(slate),x,y+2,4.32,.27,.097,n=8)
    for u in grid(5,28):
        length=51 if abs(u)>9 else 59
        _trees(CX+u,-736-length/2,CX+u,-736+length/2,round(length/6),
               random.uniform(.94,1.28))
    for i in range(100):
        x=random.uniform(-14.6,14.6);y=random.uniform(-30,30)
        if hypot(max(0,abs(x)-6),max(0,abs(y)-22))<8.6:
            crown(b,plant,CX+x,-736+y,.63,1.45,1.31,random.uniform(.5,1.12),6)
    b.done(NAME+'南院 · 树岛环路与门前铺装')


def _gym():
    b=Batch()
    deck=mat(NAME+'场馆 · 暖灰金属屋面','B8AD93',.56,.16,texture=.28,wet=True)
    skylight=mat(NAME+'场馆 · 采光条','5D6562',.27,.42)
    x=248;y=-751
    b.box(brick,x,y,.16,48,110,14.51)
    b.box(stone,x,y,.16,48.45,110.56,4.1)
    b.box(cap(cream),x,y,14.3,48.81,111,.86)
    for t in (-1,1):
        for k in grid(14,107,y):
            b.box(glasses[1],x+t*24.03,k,4.74,.19,5.55,8.75)
            for h in (6.34,9.53,12.7):b.box(slate,x+t*24.18,k,h,.21,5.62,.13)
            b.box(ivory,x+t*24.1,k+3.7,.23,.81,.81,14)
        for j in grid(9,46,x):
            b.box(glasses[0],j,y+t*55.07,4.51,3.23,.23,8.73)
            b.box(cream,j+2.55,y+t*55.09,.24,.78,.75,14.08)
        # Two shallow falls, each with a series of dark recessed light strips.
        def height(u):return 16.38-abs(u)*.05
        def point(u,v,dz=0):return (x+t*u,y+v,height(u)+dz)
        q=[point(0,-55),point(24,-55),point(24,55),point(0,55)]
        b.poly(cap(deck),q if t>0 else q[::-1])
        for k in grid(11,103):
            b.line(skylight,point(2,k,.069),point(20,k,.069),.59,.083)
            for edge in (-.3,.3):
                b.line(cap(topstone),point(2,k+edge,.077),point(20,k+edge,.077),.081,.17)
        for u in grid(8,24):
            b.line(cap(cream),point(u,-55,.021),point(u,55,.021),.102,.053)
        q=[(x-24,y+t*55,15.13),(x+24,y+t*55,15.13),(x,y+t*55,16.38)]
        b.poly(stone,q if t<0 else q[::-1])
    b.box(cap(deck),x,y,16.4,.36,110,.15)
    # Low glazed canopy to the east garden wing spans the service walk.
    b.box(slate,235,-687,5.51,21.8,18.4,.26)
    for u in grid(6,21.7,235):
        for v in grid(5,18.4,-687):
            b.box(cap(pave2),u,v,5.77,3.51,3.53,.11)
    for u in (225,245):
        for v in (-681,-687,-693):b.box(cream,u,v,.16,.42,.42,5.42)
    b.done(NAME+'东侧场馆 · 双坡采光屋面与连廊')


def _edges():
    b=Batch()
    metal_roof=mat('敏行楼 · 车棚蓝灰金属板','446174',.42,.37,wet=True)
    # Leave the existing Fan Plaza planting strips west of X=39 untouched.
    b.plane(pave,64.5,-711.5,.168,49.2,109.3)
    b.plane(turf,74.5,-712,.187,18.1,56)
    _trees(68,-686,68,-740,10,.82)
    _trees(81,-686,81,-740,10,.82)
    for x in (66,82):_hedge(b,x,-712,51,pi/2,.189,142+x)
    for y in (-601,-643,-704,-744):_hedge(b,39.14,y,32,pi/2,.122,-y)
    b.plane(pave2,74.5,-712,.193,2.67,68)
    b.plane(pave,145,-557,.17,210,8)
    for x in (82,208):
        b.box(turf,x,-557,.18,69,3.4,.14)
        _trees(x-34,-557,x+34,-557,14,.92,.32)
        _hedge(b,x,-556.5,65,0,.32,231+x)
    b.plane(pave,212.5,-743,.17,23.2,130.2)
    b.plane(tile,212.5,-743,.178,6.1,129.8)
    for x in (206,219):
        b.box(turf,x,-747,.18,5.6,111,.1)
        _trees(x,-691,x,-802,20,.92,.29)
        _hedge(b,x,-747,106,pi/2,.29,217+x)
    for x,y,w,h in [(265,-620,29,126),(282,-741,19,119),(248,-812,50,9)]:
        b.plane(pave,x,y,.161,w,h)
        if w<h:
            b.plane(tile,x,y,.172,5.64,h)
            for t in (-1,1):
                a=x+t*(w*.5-3)
                b.box(turf,a,y,.168,4.17,h-4,.12)
                _trees(a,y-h/2+2,a,y+h/2-2,round(h/6.1),1.06,.29)
                _hedge(b,a,y,h-6,pi/2,.29,x+t)
    b.plane(pave,63,-789,.159,52,46)
    for x,y,w,d in [(58,-780,34,5.2),(64,-797,30,11.2)]:
        for u in grid(5,w,x):
            for t in (-1,1):b.pole(slate,u,y+t*d*.4,.16,.107,3.31,n=8)
        b.box(cap(metal_roof),x,y,3.42,w,d,.18)
        for u in grid(round(w/.81),w,x):
            b.box(cap(slate),u,y,3.60,.059,d,.047)
    b.done(NAME+'风帆广场侧车棚与西天井、场馆树带')


def _parking():
    # The south boundary follows the taper of the OSM campus parcel, always
    # inside Siyuan South Ring Rd. Outer through lane and two crossing aisles.
    from parking_fix import _vehicle
    b=Batch()
    drive=mat(NAME+'南停车区 · 石屑沥青','6B6964',.81,texture=1.29,wet=True,bump=.007)
    stall=mat(NAME+'南停车区 · 透水砖','74766A',.82,texture=2.65,wet=True,bump=.006)
    stripe=mat(NAME+'南停车区 · 磨耗标线','B0AEA2',.67,wet=True)
    # Reuse the same low-cost car builder as the Hanying courts. Rename
    # before linking to keep those later assets and their IDs unmodified.
    cars=[]
    for i,tint in enumerate(('D6DBD6','30363D','6E7D89','743E38','9CA29E')):
        body=mat(NAME+'车漆 '+tint,tint,.29,.27)
        me=_vehicle(i,body,glasses[i%len(glasses)])
        me.name=NAME+'南区停靠车辆 '+str(i)
        cars.append(me)
    boundary=[(83,-810),(83,-830),(135,-852),(176,-863),(278,-875),
              (287,-870),(287,-807),(201,-807),(201,-806),(89,-806),(89,-810)]
    b.poly(drive,[(x,y,.161) for x,y in boundary])
    b.plane(ash,145,-813,.173,111,10.29)
    b.plane(tile,145,-816,.179,16,17)
    b.plane(drive,241,-818,.176,83,8.5)
    for x1,x2 in ((90,132),(158,200),(224,273)):
        b.box(turf,(x1+x2)/2,-811,.176,x2-x1,3.3,.13)
        _trees(x1,-811,x2,-811,round((x2-x1)/5.2),.93,.31)
        _hedge(b,(x1+x2)/2,-811.5,x2-x1-2,0,.31,44+x1)
    for (x1,y1),(x2,y2) in zip(boundary[1:5],boundary[2:6]):
        b.strip(turf,(x1+1.7,y1+2.7),(x2-1.7,y2+2.7),.175,4.2)
        _trees(x1+2,y1+2.7,x2-2,y2+2.7,max(1,round((x2-x1)/5.8)),.94)
    # Parallel banks step down with the diagonal curb and end at tree islands.
    spaces=[]
    for x0,x1,y in [(90,134,-823),(156,203,-823),(217,276,-824),
                    (119,203,-835),(217,276,-836),(152,203,-841),
                    (217,276,-842),(173,203,-853),(217,276,-854),(217,276,-860)]:
        n=int((x1-x0)/2.67);w=n*2.67
        b.plane(stall,(x0+x1)/2,y,.181,w,5.3)
        for u in grid(n+1,w+2.67,(x0+x1)/2):
            b.plane(stripe,u,y,.191,.086,5.23)
        for t in (-1,1):
            b.plane(stripe,(x0+x1)/2,y+t*2.61,.192,w,.086)
            a=(x0+x1+t*(w+2.8))/2
            b.box(ash,a,y,.17,2.54,5.27,.163)
            b.box(turf,a,y,.332,2.28,5.06,.083)
            tree(a,y,.412,.76,3)
        back=-1 if y in (-835,-836,-854) else 1
        for u in grid(n,w,(x0+x1)/2):
            b.box(ash,u,y+back*1.94,.186,1.62,.17,.125)
            spaces.append((u,y,back))
    rng=random.Random(2794)
    for u,y,back in rng.sample(spaces,round(.10*len(spaces))):
        yaw=rng.choice((-1,1))*pi/2+rng.uniform(-.031,.031)
        repeat(rng.choice(cars),u+rng.uniform(-.11,.11),y-back*.105,.182,yaw)
    b.done(NAME+'南停车区 · 斜边分排与树池')


def finish_minxing_planting(scene):
    """After landscape(): exclude only legacy ground trees conflicting here."""
    count=0
    for ob in scene.objects:
        if ob.type!='MESH' or not ob.name.startswith(('林地 ·','行道树 ·','乔木 ·','冬枝 ·','雪松 ·')):
            continue
        if any('Minxing' in c.name for c in ob.users_collection):continue
        x,y,z=ob.location
        if z>1 or not (39.8<x<287.5 and -874<y<-553):continue
        curb=max(-874,-830-.423*(x-83),-852-.268*(x-135),-863-.118*(x-176))
        if y<curb:continue
        if y<-808 and x<83:continue
        ob.hide_render=True;ob.hide_viewport=True;count+=1
    return count


def build_minxing():
    state=random.getstate()
    try:
        random.seed(120945)
        _north();_south();_gym();_garden();_edges();_parking()
    finally:
        random.setstate(state)
