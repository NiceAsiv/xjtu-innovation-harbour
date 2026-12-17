# SPDX-FileCopyrightText: 2026 NiceAsiv
# SPDX-License-Identifier: GPL-3.0-or-later
"""West Wutong Road sports park. Site dimensions from osm.json, four-by-two
basketball layout and fenced western pair from the new oblique photograph.
The adjacent hard courts are interpreted from the local orthophoto.
"""
from materials import *
from planting import tree

MAIN=(-382.3625,-334.31,-.28235)
SOUTH=(-382.115,-409.2725,-.2741)

def _world(site,x,y):
    X,Y,a=site
    return X+x*cos(a)-y*sin(a),Y+x*sin(a)+y*cos(a)

def _local(site,x,y):
    X,Y,a=site
    return (x-X)*cos(a)+(y-Y)*sin(a),(y-Y)*cos(a)-(x-X)*sin(a)

def _hoop(metal):
    # Local +Y points out of court. Rim height 3.05 m above the playing surface.
    b=Batch()
    b.box(dark,0,15.89,.26,1.44,2.29,.12)
    b.box(metal,0,15.89,.38,1.34,2.14,.55)
    b.box(cap(metal),0,15.9,.93,1.35,2.15,.109)
    b.box(metal,0,15.06,1.03,.47,.48,2.58)
    b.box(metal,0,14.79,.43,.58,.21,1.95)
    for s in (-1,1):
        b.line(metal,(s*.47,16.66,.92),(s*.18,15.1,2.24),.118)
        b.line(metal,(s*.17,15.22,3.63),(s*.69,12.86,4.11),.084)
        b.line(metal,(s*.16,15.08,2.28),(s*.168,12.86,3.55),.136)
        b.box(ivory,s*.881,12.795,3.16,.056,.097,1.06)
        b.box(white,s*.298,12.742,3.3,.051,.045,.465)
    b.box(metal,0,13.94,3.51,.47,2.19,.21)
    b.box(museum,0,12.82,3.16,1.769,.057,1.066)
    for z in (3.16,4.215):b.box(white,0,12.765,z,1.807,.095,.056)
    for z in (3.312,3.733):b.box(white,0,12.742,z,.63,.038,.048)
    b.box(red,0,12.619,3.275,.182,.312,.056)
    # Counter-wound strands around the tapered net.
    def ring(j,r,z):
        a=j*tau/16
        return (r*cos(a),12.432+r*sin(a),z)
    for j in range(16):
        b.line(red,ring(j,.232,3.31),ring(j+1,.232,3.31),.027)
        for t in (1,-1):
            b.line(white,ring(j,.228,3.289),ring(j+t*1.6,.133,2.886),.012)
    return b.mesh('西区篮球场 · 箱式篮架及编网')


def _markings(rubber,coat):
    b=Batch()
    def line(x,y,w,d,z=.275):
        b.plane(cap(paint),x,y,z,w,d)
    b.plane(cap(coat),0,0,.262,15.13,28.12)
    for s in (-1,1):
        line(s*7.5,0,.061,28.)
        line(0,14*s,15.061,.061,.276)
        b.plane(cap(rubber),0,s*11.1,.266,4.9,5.8)
        for t in (-1,1):
            line(t*2.45,s*11.1,.06,5.8)
            line(t*6.6,12.52*s,.06,2.96)
            for y in (9.06,10.,10.88,11.81):line(t*2.62,s*y,.29,.059)
        line(0,8.2*s,4.95,.06,.277)
        a=pi if s>0 else 0
        disc(b,cap(paint),0,8.2*s,.278,1.77,1.83,a,pi,32)
        for j in range(9):disc(b,cap(paint),0,8.2*s,.278,1.77,1.83,a+pi+j*pi/9,.181,4)
        disc(b,cap(paint),0,12.425*s,.278,6.72,6.78,a+.211,pi-.422,61)
        disc(b,cap(paint),0,12.425*s,.279,1.22,1.28,a,pi,26)
    disc(b,cap(rubber),0,0,.267,.001,1.81,n=40)
    disc(b,cap(paint),0,0,.279,1.77,1.83,n=48)
    line(0,0,15,.063,.281)
    return b.mesh('西区篮球场 · 中圈及三分线')


def _lamp():
    b=Batch()
    b.pole(ash,0,0,.12,.215,.53,n=8)
    b.pole(white,0,0,.57,.105,7.54,.065,n=10)
    b.box(white,0,0,7.93,1.84,.13,.116)
    for k in (-1,1):
        b.line(slate,(0,0,7.36),(.69*k,0,7.94),.058)
        b.box(ash,k*.58,0,8.017,.72,.279,.49)
        for x in grid(6,.635,k*.58):b.box(slate,x,.147,8.031,.038,.08,.448)
        b.line(bulb if NIGHT else white,(k*.58-.298,-.154,8.277),(k*.58+.298,-.154,8.277),.052,.378)
    return b.mesh('西区篮球场 · 双头投光灯')


def _enclosure(b,green,w,d,divide):
    # Continuous upper rail with openings for paired access gates.
    from north import fence
    for y in (-d,d):fence(b,(-w,y),(w,y),green,4.63)
    for x in ([-w,-26.4,w] if divide else [-w,w]):
        for s in (-1,1):
            fence(b,(x,s*1.56),(x,s*(d-.141)),green,4.63)
            b.box(green,x,1.51*s,.196,.145,.16,4.73)
            b.box(slate,x,1.5*s,.216,.35,.36,.27)
        b.box(green,x,0,4.796,.128,3.09,.13)
        b.box(green,x,0,3.51,.112,3.09,.126)
        for u in grid(19,3.02):b.box(green,x,u,3.58,.024,.019,1.233)
    for s in (-1,1):
        b.box(ash,s*(w+.25),0,.173,.41,2*d+.51,.094)
        b.box(slate,0,s*(d+.26),.171,2*w+.18,.339,.104)
        for x in grid(round(w*1.26),2*w):
            b.box(ash,x,s*(d+.26),.275,.079,.29,.011)


def _courts(rng):
    b=Batch()
    rust=mat('西区 · 砖红面层','A76367',.74,texture=.46,bump=.009,wet=True)
    green=mat('西区 · 栏网烤漆','627047',.52,.26)
    stanchion=mat('西区 · 翠绿篮架','267461',.45,.26)
    courtblue=mat('西区 · 青绿球场','44827B',.67,texture=.48,bump=.008,wet=True)
    lamp=_lamp();hoop=_hoop(stanchion);surface=_markings(rust,courtblue)
    b.box(cap(pave),0,0,.002,110.11,77.31,.187)
    b.box(cap(rust),0,0,.189,106.67,73.52,.071)
    _enclosure(b,green,53.32,36.73,True)
    for s in (-1,1):
        for u in (-39.94,-13.1,13.12,39.68):
            v=18.01*s
            repeat(surface,*_world(MAIN,u,v),0,MAIN[2])
            for t in (-1,1):
                repeat(hoop,*_world(MAIN,u,v),0,MAIN[2]+(pi if t<0 else 0))
        for u in (-52.81,-26.99,.12,26.41,52.82):
            repeat(lamp,*_world(MAIN,u,s*33.61),0,MAIN[2]+(0 if s>0 else pi))
        for x in (-26.96,.12,26.52):
            repeat(lamp,*_world(MAIN,x,s*2.36),0,MAIN[2]+(pi if s>0 else 0))
        for y in (-25.5,-14.62,13.55,24.44):
            b.box(ash,s*50.62,y,.262,.534,3.06,.362)
            b.box(cap(bronze),s*50.62,y,.624,.586,3.23,.134)
            b.box(bronze,s*50.85,y,.754,.094,3.22,.303)
    b.done('西梧桐路 · 八片篮球场与分隔栏网',(*MAIN[:2],0),MAIN[2])
    # A separate four-court compound south of the hedge; markings are approximate.
    from north import court_markings
    b.box(cap(pave),0,0,.001,85.21,38.27,.194)
    b.box(cap(rust),0,0,.195,82.1,35.32,.154)
    _enclosure(b,green,41.04,17.63,False)
    for u in (-30.23,-11.03,11.03,30.23):
        court_markings(b,u,0,False,rust,courtblue,green)
    for u in (-40.43,-20.58,0,20.58,40.43):
        for s in (-1,1):
            repeat(lamp,*_world(SOUTH,u,s*16.59),0,SOUTH[2]+(0 if s>0 else pi))
    b.done('西区 · 南侧四片硬地场示意',(*SOUTH[:2],0),SOUTH[2])
    if not (SNOW or RAIN):
        from pedestrians import human
        players=[human(i) for i in (0,1,2,3,4,5,6)]
        for k,(u,v) in enumerate([(-39.94,18.01),(-13.1,-18.01),(13.12,18.01),(39.68,-18.01)]):
            for j in range(6):
                X,Y=_world(MAIN,u+rng.uniform(-5.8,5.8),v+rng.uniform(-9,9))
                repeat(rng.choice(players),X,Y,.278,rng.uniform(0,tau))

def _gardens(rng):
    from sitework import path
    from planting import trees
    from arbor import broadleaf
    b=Batch()
    # The east edge meets the existing X=-299 carriageway. Keep both
    # traffic lanes and the crossroads with Gefei Road at their old heights.
    b.poly(turf,[(x,y,.032) for x,y in [
        (-420,-255),(-442,-321),(-449,-357),(-461,-428),(-442,-449),
        (-309,-449),(-307,-261),(-313,-256)]])
    b.box(cap(pave),-307.65,-349.58,.043,2.91,186.7,.082)
    b.box(ash,-306.33,-349.55,.098,.21,186.64,.089)
    for y in grid(89,186.3,-349.55):b.plane(tile,-307.66,y,.127,2.47,.045)
    # Open, gently curving park paths connect the gates to the street sidewalks.
    west=_world(MAIN,-54.8,0);east=_world(MAIN,54.8,0)
    west2=_world(SOUTH,-42.45,0);east2=_world(SOUTH,42.45,0)
    routes=[
      [(-428.2,-255.8),(-404,-263.3),(-367,-264.6),(-336,-266),(-307.21,-269.7)],
      [(-362,-257),(-366.5,-264.6),(-369,-276.91),_world(MAIN,4,38.56)],
      [west,(-440.45,-317.2),(-444.13,-315.5)],
      [east,(-323.67,-351.11),(-307.62,-355.25)],
      [west2,(-437.16,-394.5),(-455.85,-390.84)],
      [east2,(-332.32,-423.2),(-318.85,-427.8),(-307.68,-428.38)],
      [(-449.1,-367.5),(-424.17,-364.13),(-388.66,-373.44),(-359.03,-386.2),
           (-332,-392.82),(-307.73,-390.49)]]
    allpoints=[]
    for i,route in enumerate(routes):
        samples=path(route);allpoints.extend(samples)
        for a,c in zip(samples,samples[1:]):b.strip(cap(pave),a,c,.133+.00277*i,2.73)
        for x,y in samples[1:-1]:b.pole(cap(pave),x,y,.083,1.37,.049+.00277*i,n=12)
    def near_path(x,y):
        return any((u-x)**2+(v-y)**2<6.67 for u,v in allpoints)
    def acceptable(x,y):
        if not (-447<x<-310.67 and -447<y<-259):return False
        if x< -434.92+.2*(y+233.25)+10.41:return False
        for site,W,D in [(MAIN,58.51,41.31),(SOUTH,45.56,21.81)]:
            u,v=_local(site,x,y)
            if abs(u)<W and abs(v)<D:return False
        return not near_path(x,y)
    # Keep all previous roadside species. Only move a tree if it would
    # grow through the two new walkways or the enclosure itself.
    species=set(trees);occupied=[]
    for ob in list(scene.objects):
        if ob.type!='MESH' or ob.data not in species or ob.location.z>1:continue
        x,y,z=ob.location
        if not (-447<x<-309.1 and -446<y<-257.):continue
        if near_path(x,y) or any(abs(u)<W and abs(v)<D for site,W,D in
             [(MAIN,55.61,39.),(SOUTH,43.13,20.)] for u,v in [_local(site,x,y)]):
            for _ in range(120):
                X=rng.uniform(-400,-315);Y=rng.uniform(-290,-260)
                if acceptable(X,Y) and not any((X-u)**2+(Y-v)**2<11 for u,v in occupied):
                    x,y=X,Y;ob.location=(x,y,.067);break
        occupied.append((x,y))
    for k in range(1550):
        if len(occupied)>258:break
        x=rng.uniform(-446,-311);y=rng.uniform(-445,-259.33)
        if not acceptable(x,y):continue
        if any((x-u)**2+(y-v)**2<18.2 for u,v in occupied):continue
        occupied.append((x,y))
        s=rng.uniform(.84,1.39)
        if k%6==0:
            repeat(broadleaf([0,3,7,9][(k//6)%4]),x,y,.05,rng.uniform(0,tau),(s*.91,s*.91,s))
        else:tree(x,y,.053,s,-1)
    # Shallow planted edges inside the perimeter walkway and shaded rest areas.
    for u in grid(21,102):
        if 1<u<7:continue
        x,y=_world(MAIN,u,40.45)
        if near_path(x,y):continue
        b.box(cap(plant),x,y,.051,4.42,1.2,rng.uniform(.47,.88),MAIN[2])
    for y in grid(36,172,-349.55):
        if near_path(-309.62,y):continue
        b.box(cap(plant),-309.64,y,.041,.82,3.83,rng.uniform(.43,.68))
    for y in (-289,-307.1,-333.1,-375.63,-409.8):
        b.pole(slate,-306.54,y,.15,.071,6.22,.043,n=8)
        b.line(white,(-306.54,y,5.11),(-305.12,y,6.4),.092)
        b.box(white,-304.89,y,6.394,.96,.28,.135)
        b.box(bulb if NIGHT else ash,-304.89,y,6.341,.83,.23,.059)
    for x,y in [(-345,-269.18),(-340.44,-269.18),(-370.4,-261.6),(-375.1,-261.6)]:
        for t in (-1,1):b.box(ash,x+t*1.09,y,.064,.169,.57,.376)
        b.box(cap(bronze),x,y,.44,2.82,.57,.11)
        b.box(bronze,x,y+.241,.55,2.82,.087,.346)
    b.done('西梧桐路 · 场外步道、休憩绿带和道路照明')


def build_courts():
    import geometry
    original=geometry.group;state=random.getstate()
    try:
        layer('33  躬行楼西侧 · 林间球场')
        random.seed(7093)
        rng=random.Random(322373)
        _courts(rng)
        _gardens(rng)
    finally:
        random.setstate(state)
        geometry.group=original
