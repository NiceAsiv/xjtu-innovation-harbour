# SPDX-FileCopyrightText: 2026 NiceAsiv
# SPDX-License-Identifier: GPL-3.0-or-later
"""Outer campus additions. Dimensions in metres in the same site grid as osm.json.
Heights and elevations are inferred where no frontal photographs were available.
"""
from college import *
def badminton(b,rust,coating,green):
    # The north end of the eastern court block is marked separately on OSM.
    y=184.26
    b.plane(cap(rust),129.46,138.7,.351,18.64,71.85)
    b.plane(cap(rust),120.09,84.46,.352,37.37,35.72)
    b.plane(cap(rust),129.46,y,.36,18.64,16.57)
    for x in (125.08,133.84):
        b.plane(cap(coating),x,y,.371,8.11,15.31)
        for t in (-1,1):
            for a in (2.59,3.05):b.plane(cap(paint),x+t*a,y,.388,.059,13.42)
            for a in (1.98,5.94,6.7):b.plane(cap(paint),x,y+t*a,.389,6.14,.059)
            b.plane(cap(paint),x,y+4.34*t,.388,.057,4.76)
            b.pole(green,x+t*3.13,y,.384,.046,1.56,n=6)
        b.box(white,x,y,1.899,6.32,.05,.05)
        for z in grid(10,.75,1.52):b.box(slate,x,y,z,6.23,.018,.017)
        for t in grid(62,6.18):b.box(slate,x+t,y,1.14,.014,.014,.75)


def entry(origin,a,dx,dy,caption=None):
    b=Batch()
    for j in range(4):
        b.box(cap(stone),0,-2.62,.076+j*.11,13.55-j*.26,5.74-j*.59,.111)
    b.box(slate,0,-.68,.51,10.35,.44,3.99)
    for x in grid(8,9.87):
        b.box(glasses[2],x,-.912,.54,1.16,.087,3.84)
        b.box(ash,x,-.98,3.32,1.17,.062,.072)
    for s in (-1,1):
        b.box(stone,s*5.97,-1.34,.158,1.48,2.73,4.5)
        b.pole(white,s*5.55,-3.17,.194,.233,4.04,n=9)
        b.box(cream,s*7.27,-2.05,.125,1.44,3.52,.63)
        b.box(cap(plant),s*7.27,-2.05,.75,1.27,3.22,.52)
    b.box(slate,0,-2.06,4.14,13.76,4.13,.54)
    b.box(cap(ivory),0,-2.08,4.68,13.86,4.26,.148)
    b.box(light,0,-3.85,4.08,10.64,.078,.081)
    x=origin[0]+dx*cos(a)-dy*sin(a)
    y=origin[1]+dx*sin(a)+dy*cos(a)
    if caption:
        b.box(stone,0,-4.12,4.13,9.39,.36,1.47)
    b.done((caption or '附楼')+' · 门廊',(x,y,0),a)


def roof(b,w,d,h):
    # Recessed metal grilles and a screened service roof above the parapet.
    for t in (-1,1):
        b.box(white,t*w*.298,0,h,7.5,d*.43,2.39)
        b.box(slate,t*w*.298,-d*.216,h+.3,6.9,.26,1.71)
        for j in range(8):b.box(ash,t*w*.298,-d*.222,h+.32+j*.212,6.76,.214,.064)
        b.box(cap(stone),t*w*.298,0,h+2.39,7.96,d*.44,.19)
    for y in grid(3,d*.54):
        b.box(white,0,y,h,w*.28,2.95,.494)
        b.box(cap(pv),0,y,h+.5,w*.269,2.84,.13)
        for t in grid(6,w*.26):b.box(cap(ivory),t,y,h+.636,.056,2.84,.061)


def dining(origin,w,d,a,caption):
    b=Batch()
    b.plane(cap(pave),0,0,.119,w+8,d+6)
    if caption=='惠风苑':
        # 01:39 shows a planted roof inset in the gridded border of pale paving.
        b.box(cap(pave2),0,0,16.93,w-1.4,d-1.31,.083)
        for x in grid(16,w-1.6):b.box(ash,x,0,17.016,.062,d-1.47,.023)
        for y in grid(11,d-1.46):b.box(ash,0,y,17.042,w-1.5,.067,.022)
        for x,y,W,D in [(-13.51,0,10.8,23.72),(3.55,-4.58,23.29,14.54),(-2.57,7.28,10.88,9.11)]:
            b.box(stone,x,y,17.074,W+.007,D+.007,.34)
            b.box(turf,x,y,17.42,W,D,.112)
        b.box(cream,18.93,0,17.071,6.76,16.21,1.16)
        for y in grid(7,15.78):
            b.box(ash,18.86,y,18.23,4.86,1.72,.46)
            for dx in (-1.4,0,1.4):b.pole(cap(slate),18.86+dx,y,18.69,.52,.103,n=10)
    else:
        roof(b,w,d,16.93)
    for t in (-1,1):
        b.box(cap(cream),0,t*(d*.5+.46),10.6,w+.31,1,.39)
        b.box(ash,0,t*(d*.5+.49),10.45,w+.31,.92,.13)
        b.box(cap(cream),t*(w*.5+.46),0,10.6,1,d+1.72,.39)
        b.box(ash,t*(w*.5+.49),0,10.45,.92,d+1.72,.13)
        for y in grid(8,d-1):
            b.box(stone,t*(w*.5+.58),y,.13,.77,.67,16.08)
            b.box(cream,t*(w*.5+.62),y,.13,.88,1.06,.46)
    for x in grid(13,w-3):
        if abs(x)>7:b.box(stone,x,-d*.5-.58,0,.53,.86,16.16)
    b.done(caption+' · 立面及屋顶',(*origin,0),a)
    entry(origin,a,0,-d*.5,caption)


def station_east():
    # Occupies the mapped transport building, centred on south.viaduct().
    b=Batch()
    q=(1013.74,-371.0)
    a=.8241
    green=mat('创新港东 · 识别带','7FBC4A',.31,.18,.23)
    b.plane(cap(pave),0,0,.107,126,32)
    b.box(ash,0,0,5.51,121,24,.69)
    b.box(white,0,0,9.25,121.5,24.83,1.66)
    for s in (-1,1):
        for x in grid(14,119):
            b.pole(cream,x,s*9,.054,.76,5.46,.85,n=10)
            b.box(white,x,s*9,5.06,2.34,2.73,.46)
        for h in (6.21,10.91):
            b.box(glasses[1],0,s*12.13,h,120,.27,3.04 if h<9 else 5.91)
            for x in grid(32,119.9):
                b.box(white,x,s*12.32,h,.19,.33,3.04 if h<9 else 5.91)
        b.box(green,0,s*12.42,10.38,121.65,.23,.49)
        b.box(cream,0,s*12.19,14.36,120.26,.43,.26)
        b.box(slate,0,s*12.66,8.95,22,.54,2.05)
        b.box(ash,45*s,0,.078,13.7,19,5.47)
        b.box(glasses[1],45*s,12.24*s,.221,10.9,6.3,4.63)
        b.box(cap(white),45*s,12.22*s,4.85,11.47,7.75,.39)
    for i in range(18):
        t=-13.16+i*26.32/18;u=t+26.32/18
        z=lambda y:20.67-.023*y*y
        b.poly(cap(ash if 7<=i<=10 else white),[(-61,t,z(t)),(61,t,z(t)),(61,u,z(u)),(-61,u,z(u))])
        for s in (-1,1):
            b.line(white,(s*61,t,z(t)),(s*61,u,z(u)),.38)
            b.poly(glasses[1],[(s*60.43,t,z(t)),(s*60.43,u,z(u)),(s*60.43,u,16.54),(s*60.43,t,16.54)])
    b.done('创新港东站 · 高架站厅及弧形屋盖',(*q,0),a)


def stops():
    b=Batch()
    for t in (-1,1):
        b.box(cream,0,7.41*t,.09,5.31,3.77,3.93)
        b.box(glasses[2],0,7.41*t,1.08,5.41,3.88,2.06)
        for v in (-1,1):
            for x in grid(5,5.35):b.box(slate,x,7.41*t+v*1.96,1.08,.08,.074,2.06)
            b.box(ivory,v*2.6,7.41*t,.09,.26,4.11,4.22)
        b.box(light,0,t*4.11,4.08,5.77,.13,.085)
    b.box(stone,0,0,4.16,7.52,19.39,.54)
    b.box(cap(ivory),0,0,4.7,7.68,19.54,.18)
    b.done('惠园西口 · 门卫及双向通道',(-280.12,52.41,0))
    q=(-.23,-104.32)
    b.box(stone,0,-1.04,.067,35.42,4.38,.165)
    b.box(cap(ash),0,0,3.62,35.14,6.12,.23)
    for x in grid(19,35.14):
        b.box(cream,x,0,3.84,.103,6.13,.089)
    for s in (-1,1):
        b.box(slate,0,3.012*s,3.21,35.11,.23,.44)
        b.box(light,0,2.72*s,3.48,34.39,.059,.18)
        for x in grid(7,33.6):
            yp=.82 if s>0 else -2.59
            b.pole(ash,x,yp,.184,.09,3.46,n=7)
            b.line(ash,(x,yp,2.54),(x,s*2.94,3.52),.117)
            b.line(ash,(x,yp,2.54),(x,s*.57,3.52),.117)
        for x in (3.2,8.1,13.6):
            b.box(ash,s*x,-1.67,.211,3.38,.36,.39)
            b.box(cap(bronze),s*x,-1.67,.6,3.57,.49,.135)
    b.done('西迁广场 · 校车候车处',(*q,0))


def north_extra():
    layer('18b  生活区及附属建筑')
    dining((184.82,182.77),52.86,34.10,0,'朗清苑')
    dining((-186.75,177.88),51.00,35.11,pi,'惠风苑')
    entry((432,152),.242,-33,-52.5,'校医院')
    for name,x,y,w,d,h,f,a in [('动物实验中心',441.36,282.42,48.54,77.2,19.3,4,.236),
                               ('安全体验馆',342.48,-805.95,34.66,82.98,12.87,3,-.011)]:
        block(x,y,w,d,h,f,False,a,'white',False)
        b=Batch()
        b.plane(cap(pave),0,0,.121,w+8,d+7)
        roof(b,w,d,h+.23)
        b.done(name+' · 屋顶及外院',(x,y,0),a)
        entry((x,y),a if f==4 else a+pi,0,-d*.5,None if f==4 else name)
    stops()
    station_east()
    # Replant trees that lay inside the new mapped outlines.
    from planting import trees
    species=set(trees)
    for obj in list(scene.objects):
        if obj.type!='MESH' or obj.data not in species or obj.location.z>1:continue
        x,y,z=obj.location
        if 322<x<363 and -851<y<-756:
            obj.location.x=319+sin(x) if x<343 else 366+sin(x)
        elif -286<x<-274 and 39<y<65:obj.location.y=36.06
        elif 155<x<215 and 158<y<202:obj.location.y=155+sin(x)
        elif -215<x<-158 and 157<y<201:obj.location.y=154+sin(x)
        elif 396<x<424 and 80<y<114:obj.location.x=389+sin(y)
        elif 404<x<479 and 235<y<330:obj.location.x=399+sin(y)
        elif 939<x<1088 and -460<y<-292:
            c=cos(.8241);s=sin(.8241)
            u=c*(x-1013.74)+s*(y+371)
            v=c*(y+371)-s*(x-1013.74)
            if abs(u)<67 and abs(v)<19:
                v=-24.7+sin(y)
                obj.location=(1013.74+c*u-s*v,-371+s*u+c*v,z)
