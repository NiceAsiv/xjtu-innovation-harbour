# SPDX-FileCopyrightText: 2026 NiceAsiv
# SPDX-License-Identifier: GPL-3.0-or-later
"""Outer-campus context, recreation courts and the two planted terraces at Tongheyuan.

The local plan and OSM constrain the sites. Heights, window counts and paths
outside the flight corridor are estimates. Only exterior massing is modelled.
"""
from materials import *
from planting import tree
from north import court_markings,fence,floodlight

def _office(b,x,y,w,d,h,floors,a=0,clad=white,trim=museum):
    """Low-cost courtyard wings for distant sites. Local long axis follows angle a."""
    c,s=cos(a),sin(a)
    def part(m,u,v,z,W,D,H):
        b.box(m,x+c*u-s*v,y+s*u+c*v,z,W,D,H,a)
    part(clad,0,0,.132,w,d,h)
    part(topstone,0,0,.13,w+.31,d+.25,.883)
    part(cap(topstone),0,0,h+.136,w+.15,d+.193,.26)
    dz=h/floors
    for k in range(floors):
        z=.161+k*dz
        part(glasses[(k+2)%5],0,0,z+.21*dz,w+.187,d+.154,.674*dz)
        part(trim,0,0,z+.842*dz,w+.23,d+.228,.237)
    for i,u in enumerate(grid(max(3,round(w/4.52)),w)):
        part(clad,u,0,.345,1.26 if i%3==0 else .594,d+.458,h-.11)
    for v in grid(max(3,round(d/4.54)),d):
        part(clad,0,v,.229,w+.385,1.148,h+.361)
    for t in (-1,1):
        part(cap(clad),0,t*(d/2-.23),h+.16,w+.716,.57,.878)
        part(cap(clad),t*(w/2-.23),0,h+.19,.53,d+.835,.919)
        part(trim,t*(w/2-1.84),0,.396,2.44,d+.519,h-.32)
    part(clad,w*.237,.093*d,h+.357,.229*w,.561*d,2.956)
    part(cap(trim),w*.237,.093*d,h+3.317,.235*w,.594*d,.232)
    for u in grid(5,.359*w,-.14*w):
        part(cap(pv),u,0,h+.48,.066*w,d*.467,.39)

def _west():
    layer('28  西片区 · 研究院与创新街区示意')
    b=Batch()
    # OSM maps a large site, not a separate outline for every building.
    # Use a few low, restrained volumes; keep the rest as open terrain.
    a=-.278
    b.plane(cap(pave),-1328,375,.102,505,101,a)
    b.plane(turf,-1328,375,.114,489,89,a)
    b.plane(tarmac,-1327,373,.125,487,6.77,a)
    for x,y,w,d,h,n in [(-1508,453,104,22,15,4),(-1388,418,103,27,18,5),
                         (-1266,381,94,27,18,5),(-1151,348,82,26,21,5),
                         (-1187,300,93,19,14,3),(-1309,336,80,19,14,3)]:
        _office(b,x,y,w,d,h,n,a)
    b.done('西部先进核能研究院 · 片区示意')
    for t in grid(36,454):
        tree(-1327+cos(a)*t,367+sin(a)*t,.13,.93,-1)
    # The three light-coloured buildings are visible between the long plots and the park.
    for x,y,w,d,h in [(-1081,41,48,26,15),(-1143,66,43,24,16),(-1056,89,46,33,14)]:
        _office(b,x,y,w,d,h,3,-.329)
    b.done('西片科研楼 · 远景体量')
    # Supplement the existing three generic volumes in outer.apartments, leaving
    # their placement intact. A glazed link and entry flank complete the court.
    b.plane(cap(pave),-518,-156,.121,127,106,-.19)
    b.plane(turf,-525,-157,.125,36,29,-.19)
    b.plane(pave2,-514,-157,.142,68,5,-.19)
    _office(b,-495,-160,27,12,15.2,4,pi/2-.19,cream,slate)
    b.box(glasses[1],-484,-161,.14,11,16,6.3,-.19)
    b.box(cap(ivory),-481,-161,6.131,19,17.38,.634,-.19)
    for j in grid(6,15.5):
        b.box(white,-476.64+.19*j,-161.6+j,.21,.51,.45,5.96,-.19)
    for j in grid(8,81):
        b.box(cap(plant),-536+j,-204-.19*j,.136,7.4,2.06,1.22,-.19)
    b.done('曹家滩创新中心附近 · 街区入口及连廊示意')
    # A fire-station symbol appears on the user sketch southwest of the core.
    _office(b,-694,-348,75,18,12.3,3,-.273,brick2,cream)
    b.plane(pave,-690,-361,.156,81,36,-.273)
    b.done('西南街区 · 远景配套用房')

def _east():
    layer('29  东片区 · 广场与生活配套示意')
    b=Batch();sky=mat('活动区 · 釉面蓝','7BAABD',.49)
    # The public maps show a long angular building east of the hotel.
    # The outline and offset segments follow src/osm.json in local metres.
    corners=[(931,-117.5),(955,-131),(1010,-161),(1081,-213)]
    for p,q in zip(corners,corners[1:]):
        angle=atan2(q[1]-p[1],q[0]-p[0]);length=hypot(q[0]-p[0],q[1]-p[1])
        _office(b,(p[0]+q[0])/2,(p[1]+q[1])/2,length+1.78,24.45,19.34,4,angle,white,slate)
        b.strip(pave,p,q,.123,55.96)
    b.done('安科广场 · 折线型商业裙楼')
    # Keep a paved southeast apron clear of the existing hotel and tower.
    b.plane(pave2,821,-115,.181,104,63,.177)
    b.plane(tile,824,-115,.193,95,55,.177)
    b.plane(cap(plant),828,-100,.211,8,13,.177)
    for j in grid(4,32):
        b.box(cap(stone),844+.98*j,-119+.174*j,.23,6.91,1.94,.46,.177)
        b.box(turf,844+.98*j,-119+.174*j,.72,6.14,1.466,.43,.177)
    for x in grid(12,98):
        tree(824+x,-139+.176*x,.19,.858,-1)
    for u in (-1,1):
        b.box(ash,844+u*16,-108+u*2.8,.217,2.2,2.1,5.3,.177)
        b.box(cap(white),844+u*16,-108+u*2.8,5.55,3.62,3.61,.28,.177)
    b.done('道科广场 · 铺地与景观示意')
    # Location is the kindergarten site polygon; internal arrangement is illustrative.
    a=.268
    b.plane(turf,724,-439,.135,78,76,a)
    b.plane(cap(pave),723,-440,.139,69.1,68.8,a)
    _office(b,718,-416,63,18,11.19,3,a,ivory,sky)
    _office(b,749,-435,40,14.8,11.19,3,a+pi/2,ivory,sky)
    play=mat('活动地面 · 杏','D79C4D',.791)
    for i,x in enumerate(grid(6,55)):
        b.box([cream,play,sky][i%3],721+x,-424.65+x*.273,1.35,6.86,1.81,2.21,a)
    b.pole(cap(play),717,-450,.161,18.98,.137,n=42)
    b.pole(cap(court),717,-450,.304,15.84,.062,n=42)
    for s in (-1,1):
        b.pole(cap(play),717+s*7,-450,.374,4.63,.055,n=24)
        b.box(cap(white),717+s*7,-450,.475,4.23,4.23,1.19,a)
        for i in grid(6,46):
            tree(723+i-.26*s*31,-440+s*32+i*.266,.2,.659,-1)
    b.done('创新港第一幼儿园 · 体量与庭院示意')
    _office(b,617,-463,58,18,14.32,4,.234)
    _office(b,595,-483,26,11,9.75,3,pi/2+.234)
    b.plane(cap(pave),620,-470,.12,66,46,.234)
    b.done('东片区 · 公共服务建筑示意')

def _courts():
    layer('30  东北角 · 硬地球场')
    rubber=mat('练习场 · 暗红','AC6450',.71,texture=.673,bump=.011,wet=True)
    floor=mat('练习场 · 青绿','438477',.78,texture=.693,bump=.013,wet=True)
    rail=mat('东北球场围网','236149',.45,.316)
    for x,y,a,hoops in [(354,258,-.023,True),(344.66,308.91,-.29,False)]:
        b=Batch()
        b.plane(cap(tile),0,0,.159,39.7,37)
        b.plane(cap(rubber),0,0,.26,38.06,34.13)
        for t in (-1,1):
            court_markings(b,9.346*t,0,hoops,rubber,floor,rail)
            fence(b,(19*t,-16.5),(19*t,16.5),rail)
            fence(b,(-19,t*16.5),(19,t*16.5),rail)
            for k in (-1,1):floodlight(b,19.265*t,k*13.116,7.402)
        b.done('东北角 · 篮球场' if hoops else '东北角 · 硬地球场示意',(x,y,0),a)
    # A few background trees originally crossed the pitch footprint.
    for obj in scene.objects:
        if obj.type!='MESH' or not obj.data.name.startswith(('林地','行道树','乔木')):continue
        x,y,z=obj.location
        if z<1 and 334<x<374 and 240<y<276:obj.location.x=333.3
        elif z<1 and 319<x<370 and 284<y<334:obj.location.x=317.9

def _terraces():
    """Tong He Yuan, new aerial 00:43–00:49. Model coordinates are metres.
    Match the compound plan of the cafeteria within the OSM 255 site.
    The upper service terrace and ramps are fitted from the aerial view."""
    layer('31  同和苑 · 曲面餐厅与屋顶花园')
    b=Batch()
    enamel=mat('同和苑 · 氟碳铝板','F0F3F3',.417,.087,texture=.763)
    edge=mat('同和苑 · 板边','C3C8CC',.4,.228)
    graphite=mat('同和苑 · 立柱','2C323B',.31,.295)
    ink=mat('同和苑 · 紫色饰件','381F42',.386,.172,L*.034,'825583')
    blue=mat('同和苑 · 天蓝色屋顶步道','309AAC',.552,.05,texture=1.667,wet=True)
    tilewarm=mat('同和苑 · 木纹铺装','AB8A6C',.671,texture=3.73,wet=True)
    sedum=mat('同和苑 · 低矮屋面绿植','827845' if GOLD else '7A8544',.858,texture=.846,bump=.016)
    piping=mat('同和苑 · 设备管线','437965',.391,.37)
    screen=mat('同和苑 · 白色设备网','E7ECEE',.41,.359)
    glass=[mat('同和苑 · 黑色幕墙 '+col,col,.136,.425) for col in ('131820','151E26','151A22','181F28')]
    warm=[mat('同和苑 · 用餐区灯影 '+col,'262931',.221,.297,L*w,col)
          for col,w in [('E8B675',.317),('FFF0B8',.146),('FFC585',.055)]]

    def rounded(p,n=3,loop=True):
        for _ in range(n):
            out=[] if loop else [p[0]]
            for (x,y),(u,v) in zip(p,p[1:]+(p[:1] if loop else [])):
                out.extend([(.75*x+.25*u,.75*y+.25*v),(.25*x+.75*u,.25*y+.75*v)])
            p=out if loop else out+[p[-1]]
        return p
    def pairs(p):
        return zip(p,p[1:]+p[:1])
    def ring(p,off):
        # Offset along the normal so the white reveal keeps its width around bends.
        out=[]
        for i,(x,y) in enumerate(p):
            u,v=p[(i+1)%len(p)]
            dx=u-p[i-1][0];dy=v-p[i-1][1]
            d=math.hypot(dx,dy)
            out.append((x+dy/d*off,y-dx/d*off))
        return out
    def floor(m,p,z,flip=False):
        pts=[(*v,z) for v in p]
        if flip:pts.reverse()
        b.geom(m,pts,tessellate_polygon([[Vector(t) for t in pts]]))
    def reveal(m,p,q,z):
        for (u,v),(s,t) in zip(pairs(p),pairs(q)):
            b.poly(m,[(*u,z),(*v,z),(*t,z),(*s,z)])
    def belt(p,z,h,m):
        for u,v in pairs(p):
            b.poly(m,[(*u,z),(*v,z),(*v,z+h),(*u,z+h)])
    def rail(p,z,h):
        for i,(u,v) in enumerate(pairs(p)):
            if i%2==0:b.pole(screen,*u,z,.036,h,n=5)
            for dz in (h,.166):
                b.line(screen,(*u,z+dz),(*v,z+dz),.055,.068)
    def curtain(p,z,top,seed,lit=True):
        # Relative glazing widths vary where the façade rolls round a corner.
        for i,(u,v) in enumerate(pairs(p)):
            for j in (0,1):
                a=z+j*(top-z)*.5
                c=a+(top-z)*.5
                n=(i//3*37+j*23+seed)%113
                tint=glass[(i*29+j+seed)%4]
                if lit and n<(36 if NIGHT else 11 if GOLD else 0):
                    tint=warm[n%3]
                b.poly(tint,[(*u,a),(*v,a),(*v,c),(*u,c)])
            b.line(graphite,(*u,z),(*u,top),.078,.096)
            b.line(graphite,(*u,(z+top)/2),(*v,(z+top)/2),.093,.102)
    def cornice(p,z,h,d):
        q=ring(p,d)
        belt(q,z,h,enamel)
        reveal(edge,p,q,z)
        reveal(cap(enamel),q,p,z+h)
        for u in q:
            b.line(edge,(*u,z+.026),(*u,z+h-.02),.019)
    def trail(m,p,z,w):
        path=rounded(p,3,False)
        for u,v in zip(path,path[1:]):
            b.strip(cap(m),u,v,z,w)
        for u in path:
            b.pole(cap(m),*u,z-.027,w/2,.026,n=12)

    # Continuous lobes, with the main entrance recessed under the curtain wall.
    shell=rounded([(159.7,-221.1),(170.5,-231.5),(182.6,-231.2),(193.3,-218.8),
                   (206.3,-218.5),(214.4,-230),(228.6,-230),(233.4,-219.1),
                   (233.2,-202.5),(224.3,-189.7),(225.5,-180.1),(234.1,-168.4),
                   (234,-153.1),(229.1,-145.25),(208.5,-145.25),(202.1,-147.1),
                   (200.2,-159.6),(185.6,-159.6),(174.2,-145.41),(160.7,-145.41),
                   (159.91,-156.41),(159.91,-170.06),(170.4,-184.11),
                   (170.4,-193.4),(159.7,-203.51)])
    glazing=ring(shell,-1.276)
    curtain(glazing,.213,4.369,2)
    for i,(u,v) in enumerate(pairs(glazing)):
        if (i//6)%5 in (1,4):
            b.strip(enamel,u,v,.197,.218,4.166)
        elif i%5==0:
            b.box(enamel,*u,.183,.593,.441,4.146)
    belt(glazing,.139,.218,ash)
    floor(edge,glazing,4.285,True)
    cornice(glazing,4.251,.899,2.14)
    curtain(shell,5.145,13.571,13)
    cornice(shell,13.56,2.143,1.245)
    floor(cap(pave2),shell,15.703)
    rail(ring(shell,.517),15.708,.899)
    # Replace only the coarse support object from college.culture(), leaving
    # every other mesh, materials and random streams untouched.
    name='文化场馆 · 金属格栅与玻璃曲面'
    ob=scene.objects.get(name)
    if ob is None:
        ob=b.done('同和苑 · 曲面玻璃及白色檐口')
    else:
        ob.data=b.mesh('同和苑 · 曲面玻璃及白色檐口')
        ob.name='同和苑 · 曲面玻璃及白色檐口'
    ob['依据']='OSM 255 与航拍 00:43–00:49，层高、曲率及屋顶细部为近似'

    # Recess and stepped paved entrance directly below the name-bearing wing.
    b.plane(cap(pave),196,-187,.124,81.33,97.36)
    b.plane(cap(tile),193,-153.5,.133,15.92,27.84)
    for i in range(6):
        b.box(cap(ash),192.86,-154.89-i*.411,.141,11.22,.457,.133*(i+1))
    b.box(cap(slate),192.86,-159.21,.187,11.33,4.24,.75)
    b.box(glass[2],192.86,-160.78,.918,10.62,1.231,3.315)
    for k in grid(9,10.66,192.86):
        b.box(graphite,k,-160.09,.908,.085,.201,3.367)
        b.box(warm[2],k,-160.045,3.84,.892,.146,.375)
    for s in (-1,1):
        b.box(enamel,192.86+5.41*s,-159.79,.194,.664,1.535,4.091)
        b.box(ink,192.86+5.41*s,-158.991,2.813,.543,.093,.17)
        b.box(cap(plant),192.86+7.06*s,-154.71,.153,2.33,4.84,.529)
        b.box(cap(pave),194.9+s*10.8,-229.34,.127,7.75,11.842,.065)
    b.box(slate,182,-154.88,.158,2.37,1.89,2.274)
    b.box(cap(white),182,-154.88,2.39,2.59,2.24,.137)
    b.box(glass[1],182,-153.887,.845,2.013,.219,1.239)
    b.done('同和苑 · 北入口与门厅')

    # Roof garden. Timber decking, sedum islands and a turquoise leisure path.
    for patch in (
           [(164,-217),(166,-204),(179,-194),(190,-201),(188,-215),(178,-226)],
           [(197,-209),(209,-213),(218,-225),(229,-222),(230,-205),(220,-192),(201,-194)],
           [(162,-169),(163,-149),(171,-149),(182,-162),(179,-178),(172,-180)]):
        floor(cap(sedum),rounded(patch),15.724)
    for x,y,w,d in [(182,-193.6,18.2,7.56),(205,-204,19.25,8.01),(222,-174.6,8.04,10.72)]:
        b.plane(cap(tilewarm),x,y,15.735,w,d)
        for v in grid(round(d/.387),d,y):b.plane(cap(ash),x,v,15.742,w,.019)
    trail(blue,[(226,-148.7),(211,-148.7),(205.76,-151.5),(204.27,-161.73),
                (187.65,-165.51),(182.56,-166.34),(177.5,-184.25),(184.7,-194.6),
                (198.31,-197.57),(217.28,-204.3),(224.42,-216.98)],15.806,2.48)
    trail(blue,[(166.15,-153.81),(166.15,-165.37),(179.2,-179.54)],15.781,1.046)
    trail(pave,[(181.71,-193.2),(165.57,-210.9),(174.4,-222.27),(186.51,-212.44)],15.776,1.55)
    # Broad skylight with white flashing and a shallow blue-black clerestory.
    b.box(glass[1],191.55,-182.19,15.77,18.2,20.09,1.832)
    b.box(enamel,191.55,-182.19,17.568,19.37,21.039,.844)
    for u in grid(15,18.24,191.55):
        b.box(cap(edge),u,-182.19,18.412,1.164,19.92,.142)
        b.box(graphite,u,-182.19,15.809,.094,20.317,1.791)
    for x,y in [(173.23,-194.4),(208.71,-201.2),(186.86,-168.14)]:
        b.box(enamel,x,y,15.769,4.92,1.36,1.173)
        b.box(cap(white),x,y,16.942,5.091,1.512,.156)
        for s in (-1,1):b.box(graphite,x,y+s*.711,15.921,4.59,.116,.838)
    b.done('同和苑 · 曲形步道、花园与采光天窗')
    # Eastern penthouse. Mechanical plant sits on the high terrace within
    # semi-open white mesh screens, with a narrow border of planted sedum.
    upper=rounded([(206.43,-193.51),(216.94,-194.28),(221.98,-189.47),
                   (220.48,-181.18),(227.89,-169.26),(227.14,-156.97),
                   (224.74,-153.11),(214.39,-153.03),(208.22,-156.24),
                   (208.13,-166.66),(202.48,-178.84),(202.53,-188.27)])
    curtain(upper,15.764,18.92,26,False)
    cornice(upper,18.915,1.39,1.336)
    floor(cap(sedum),upper,20.305)
    floor(enamel,upper,18.918,True)
    b.box(glass[2],217.22,-153.26,15.77,8.661,2.032,3.21)
    for u in grid(8,8.54,217.22):
        b.box(graphite,u,-152.174,15.779,.094,.179,3.194)
    b.box(enamel,217.22,-152.264,15.747,8.978,.363,.113)
    b.done('同和苑 · 东翼屋顶玻璃厅')

    barrier=rounded([(205.27,-191.03),(217.98,-191.09),(218.27,-181.42),
                     (224.61,-169.22),(224.61,-157.23),(211.68,-156.76),
                     (211.44,-166.61),(205.27,-177.22)],2)
    floor(cap(ash),barrier,20.334)
    for p,q in pairs(barrier):
        d=hypot(p[0]-q[0],p[1]-q[1])
        n=max(1,round(d/1.84))
        for j in range(n):
            x=p[0]+j/n*(q[0]-p[0]);y=p[1]+j/n*(q[1]-p[1])
            b.box(screen,x,y,20.343,.089,.093,2.263)
        for j in range(9):
            z=20.43+j*.266
            b.line(screen,(*p,z),(*q,z),.064 if j%4==0 else .016)
        for j in range(1,n*9):
            if j%9==0:continue
            t=j/(n*9)
            b.box(screen,p[0]+t*(q[0]-p[0]),p[1]+t*(q[1]-p[1]),20.431,.015,.015,2.096)
    for i,y in enumerate(grid(15,30.64,-174.22)):
        x=211.89+min(6.44,max(0,(y+177)*.589))
        for s in (-1,1):
            u=x+3.14*s
            if s>0 or i%3!=1:
                b.box(enamel,u,y,20.35,3.78,1.796,1.308)
                b.box(graphite,u,y+.862,20.494,3.551,.143,.971)
                for k in grid(2,3.417,u):
                    b.pole(slate,k,y,21.638,.67,.13,n=16)
                    b.pole(edge,k,y,21.75,.233,.104,n=9)
                    for n in range(4):
                        b.box(cap(ash),k,y,21.767,1.28,.033,.034,pi*n*.25)
        if i>0:
            for s in (-1,1):
                for dz in (.0,.437):
                    b.line(piping,(oldx+s*.767,oldy,20.804+dz),
                           (x+s*.767,y,20.804+dz),.268,.267)
        oldx,oldy=x,y
    b.box(cap(enamel),219.77,-158.87,20.355,3.11,3.371,2.183)
    b.box(slate,219.77,-157.171,20.623,2.846,.117,1.611)
    for dz in grid(9,1.53,21.448):
        b.box(edge,219.77,-157.085,dz,2.846,.085,.036)
    b.done('同和苑 · 白网设备屏与机组')

def build_extras():
    state=random.getstate()
    try:
        random.seed(45111)
        _west()
        _east()
        _courts()
        _terraces()
    finally:random.setstate(state)
