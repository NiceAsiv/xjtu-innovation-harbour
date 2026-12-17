# SPDX-FileCopyrightText: 2026 NiceAsiv
# SPDX-License-Identifier: GPL-3.0-or-later
"""V4, Hanying Hall side courts. Space dimensions in metres, estimated.
The building footprint ends at x=100, the side streets are near x=150.
All fittings are geometry. No satellite imagery or credentials are used.
"""
from planting import *
from understory import blossom
import geometry
NAME='39  涵英楼 · 东西停车庭院'

def _vehicle(index,body,glass):
    b=Batch()
    # Four-door hatchbacks and saloons. +X points to the front bumper.
    z=1.48+.12*(index%2)
    frustum(b,body,0,0,.177,4.42,1.77,.56,4.49,1.84)
    frustum(b,body,0,0,.737,4.49,1.84,.186,4.32,1.78)
    frustum(b,glass,-.19,0,.922,3.12,1.75,z-.97,1.94,1.47)
    frustum(b,cap(body),-.19,0,z-.05,1.95,1.475,.065,1.88,1.42)
    b.box(black,0,0,.155,3.6,1.54,.14)
    for side in (-1,1):
        b.box(body,-.25,.815*side,1.05,.128,.134,z-1.1)
        b.box(black,1.1,.945*side,.92,.155,.19,.089)
        b.box(slate,0,.912*side,.296,3.58,.035,.102)
        b.box(white,2.223,side*.62,.563,.064,.43,.143)
        b.box(red,-2.223,side*.62,.63,.066,.43,.16)
        for x in (-1.37,1.38):
            b.line(black,(x,side*.725,.308),(x,side*.937,.308),.615,.22)
            for j in range(8):
                a=pi*j/8
                b.box(black,x+.239*sin(a),side*.877,.308+.239*cos(a),.134,.158,.122)
                b.box(black,x-.239*sin(a),side*.877,.308-.239*cos(a),.134,.158,.122)
            # The wheel face is in the XZ plane.
            b.poly(museum,[(x+.181*cos(t*tau/12),side*.959,.311+.181*sin(t*tau/12)) for t in range(12)])
    b.box(black,2.226,0,.348,.056,.946,.21)
    return b.mesh('涵英楼 · 停靠车辆 '+str(index))

def parking(scene):
    state=random.getstate();prior=geometry.group.name
    random.seed(912345)
    try:
        _layout(scene)
        _approaches()
        _finish_planting(scene)
    finally:
        random.setstate(state);layer(prior)


_TREE_NAMES=('林地 ·','行道树 ·','乔木 ·','冬枝 ·','雪松 ·')


def _near_polygon(x,y,ring,pad):
    """Point-in-polygon, including a small clearance to projecting facade ribs."""
    inside=False
    a,b=ring[-1]
    for u,v in ring:
        dx,dy=u-a,v-b
        t=max(0,min(1,((x-a)*dx+(y-b)*dy)/max(1e-9,dx*dx+dy*dy)))
        if (x-a-dx*t)**2+(y-b-dy*t)**2 <= pad*pad:return True
        if (b>y)!=(v>y) and x<a+(y-b)*dx/dy:inside=not inside
        a,b=u,v
    return inside


def _approaches():
    # Low-altitude pass 05:27–05:40: paired tree islands, bicycles between the
    # medical school entrance and road. Keep the central pedestrian axis open.
    import northeast_fix as med
    from studios_landscape import cycle
    from minxing_fix import _hedge
    rng=random.Random(15262)
    layer('08b  医学化工 · 泓润、泓德、泓仁')
    b=Batch()
    for x,y,s in [(584,-91,-1),(501,28,1),(582.5,28,-1)]:
        for t in (-1,1):
            X=x+s*15.6
            Y=y+t*12.0
            b.box(ash,X,Y,.169,10.82,4.67,.213)
            b.box(turf,X,Y,.378,10.39,4.37,.058)
            for u in (-1,1):
                _hedge(b,X,Y+u*1.71,9.54,0,.438,round(X*17+Y+u))
                tree(*med.site(X+u*2.86,Y),.442,.77,2 if t==1 else 6)
            for v in (-1,1):
                by=Y+v*3.71
                b.plane(pave2,X,by,.162,11.31,2.49)
                for j in grid(13,10.51,X):
                    if rng.random()>(.68 if x==584 else .32):continue
                    px,py=med.site(j+rng.uniform(-.057,.057),by+rng.uniform(-.21,.21))
                    ob=repeat(cycle(rng.randrange(7)),px,py,.168,med.A-v*pi/2+rng.uniform(-.12,.12))
                    ob.name={584:'19 泓润楼 · 西院',501:'20 泓德楼',582.5:'21 泓仁楼'}[x]+' · 非机动车'
    b.done('医学化工 · 入口绿岛和非机动车带',(0,0,0),med.A)

    # 06:52–06:59. Museum-side walk opposite the solar roof: small planted
    # beds on one side of the carriageway, mature continuous shade on the other.
    layer('38  源居楼 · 庭院与沿街种植')
    b=Batch()
    for south,north in ((-235,-220),(-207,-182),(-175,-147)):
        length=north-south
        y=(south+north)*.5
        b.box(ash,-133.8,y,.155,6.45,length,.162)
        b.box(turf,-133.8,y,.307,6.19,length-.29,.064)
        _hedge(b,-131.51,y,length-1,pi/2,.384,-south)
        for j,v in enumerate(grid(round(length/6),length-1,y)):
            tree(-134.93,v,.378,rng.uniform(.8,1.025),[1,4,5,7][j%4])
        for v in grid(max(2,round(length/8)),length-1,y):
            b.box(ash,-141.05,v,.149,1.67,1.67,.091)
            b.box(turf,-141.05,v,.234,1.45,1.45,.051)
            tree(-141.05,v,.286,.66,6)
        for k in grid(round(length/2.3),length,y):
            b.plane(ash,-138.66,k,.208,3.24,.047)
    b.done('西红枫路 · 馆前草地与间断树池')


def _asphalt():
    # Same road selection, strip width and midpoint cull as grounds.roads().
    from grounds import ways
    widths={'primary':17,'motorway':17,'trunk':17,'secondary':11,'tertiary':11,
            'unclassified':7.7,'residential':7.7,'primary_link':7.7,
            'living_street':7.7,'service':4.9}
    strips=[]
    for kind,category,_,path in ways:
        if kind!='highway' or category not in widths:continue
        for (x,y),(u,v) in zip(path,path[1:]):
            if abs(x+u)>4260 or abs(y+v)>3600:continue
            if max(x,u)<-235 or min(x,u)>890 or max(y,v)<-950 or min(y,v)>420:continue
            d=hypot(u-x,v-y)
            if d>1e-5:strips.append((x,y,(u-x)/d,(v-y)/d,d,widths[category]*.5))
    def blocked(x,y,pad=.35):
        for u,v,c,s,d,radius in strips:
            a,b=x-u,y-v
            if -pad<=a*c+b*s<=d+pad and abs(b*c-a*s)<=radius+pad:return True
        return False
    return blocked


def _medical_blocked(x,y,buildings):
    # Local axes of northeast_fix. Leave the planted light wells open.
    for _,shell,courts,_ in buildings:
        if not _near_polygon(x,y,shell,1.25):continue
        if not any(_near_polygon(x,y,p,0) for p in courts):return True
    # Enclosed overpasses, interior links, glass canopy and three portal approaches.
    return any(a<x<b and c<y<d for a,b,c,d in (
        (674,716,-84,-55),(518,566,62,92),(432,472,32,40),(612,651,32,40),
        (759.1,776.9,-120.4,-102.6),
        (560,570,-21,0),(576,585,-112,-70),(500,509,7,49),(575,583,7,49)))


def _yuanju_blocked(x,y,z,building):
    x-=building.ORIGIN[0];y-=building.ORIGIN[1]
    if any(_near_polygon(x,y,p,.55) for p in (building.SPINE,building.SW,building.NE)):
        return True
    u,v=x-29.67,y-45.46
    if abs(u*cos(.518)+v*sin(.518))<22.28 and abs(v*cos(.518)-u*sin(.518))<9.33:
        return True
    if 1.6<x<4.4 and 28<y<67 or 16<x<25 and -4<y<0:return True
    # The four low indoor trees on raised beds were scaled by yuanju_fix.
    if 15.71<x<57.015 and (.179 if x>35.73 else 15.31)<y<.57*x+14.34:
        return not (abs(z-.532)<.01 and 19<x<36 and 19<y<27)
    return False


def _finish_planting(scene):
    """Final ground-tree pass after sitework, winter planting and both car parks."""
    import northeast_fix as med
    import yuanju_fix as yuanju
    on_road=_asphalt()
    keep=[];conflicts=[];stock=[]
    for ob in scene.objects:
        if ob.type!='MESH' or ob.parent or ob.hide_render or ob.hide_viewport:continue
        if not ob.data.name.startswith(_TREE_NAMES):continue
        x,y,z=ob.location
        if z>1.1:continue  # Rooftop gardens.
        a=abs(x)
        u,v=med.C*x+med.S*y,med.C*y-med.S*x
        if 385<u<847 and -193<v<194:
            # Old grove seeds at the original ground level cross the eastern
            # court's low roof and paving. Keep the eight raised-bed specimens.
            east_court=747<u<789 and -141<v<-82 and z<.36
            if not (east_court or _medical_blocked(u,v,med.BUILDINGS) or on_road(x,y)):
                keep.append((u,v))
                continue
            if ob.data.name.startswith(('林地 ·','行道树 ·')) and z<.3:
                stock.append(ob)
        elif 82<a<149 and -93<y<42:
            wing=(a<100.8 and -46<y<38) or (a<139.7 and -88<y<-46)
            apron=142<a<148.6 and min(abs(y+40.55),abs(y-32.55))<3.85
            # New beds at z=.51 are above the asphalt. Keep the four rows clear.
            lot=101.6<a<144 and -44.35<y<37.55 and z<.45
            if not (wing or apron or lot or on_road(x,y)):continue
        elif -219<x<-152 and -242<y<-130:
            if not (_yuanju_blocked(x,y,z,yuanju) or on_road(x,y)):continue
        elif (-225<x<305 and -283<y<91) or (-25<x<480 and -930<y<-532):
            if not on_road(x,y,.18):continue
        else:continue
        conflicts.append(ob)

    # Use only the grass gaps between the edges of the paved precincts and
    # the sidewalk. Keep the marked crossings, door axes and existing beds free.
    moved=set()
    for u,ys in ((700.5,(-166,-156,-146,-136,-126,-116,-94)),
                 (830.5,range(-164,-60,10)),(549.5,range(101,174,10))):
        for v in ys:
            if not stock:break
            x,y=med.site(u,v)
            if on_road(x,y,1.85) or _medical_blocked(u,v,med.BUILDINGS):continue
            if any((u-i)**2+(v-j)**2<7**2 for i,j in keep):continue
            ob=stock.pop()
            ob.location=(x,y,-.12)  # Root just below the base turf at -.10.
            # Trim oversized grove instances without modifying their mesh.
            ob.scale=tuple(k/max(1,max(ob.scale)) for k in ob.scale)
            keep.append((u,v));moved.add(ob)
    for ob in conflicts:
        if ob not in moved:ob.hide_render=True;ob.hide_viewport=True
    print('Ground tree clearance: relocated',len(moved),'hidden',len(conflicts)-len(moved),flush=True)


def _layout(scene):
    # Avoid both the new aisles and the existing conference roofs. Preserve remote vegetation.
    for ob in scene.objects:
        if ob.type!='MESH' or not ob.name.startswith(('林地 ·','行道树 ·','乔木 ·','冬枝 ·','雪松 ·','绿篱 · shrub','花坛 · 月季','4×4 m')):continue
        x,y,z=ob.location
        if z<1.1 and ((99.7<abs(x)<144.1 and -46.7<y<39.1) or (81<abs(x)<139 and -87<y<-46.7)):
            ob.hide_render=True;ob.hide_viewport=True
    layer(NAME)
    surface=mat('涵英楼 · 沥青花岗岩混合面层','55595B',.73,texture=.74,wet=True,bump=.013)
    stall=mat('停车坪 · 淡灰透水砖','807F7D',.73,texture=2.25,wet=True,bump=.006)
    wedge=mat('车挡 · 琥珀','E1BD56',.56)
    body=[mat('漆面 · '+c,c,.255,.27) for c in ['DFE4E5','F5F5ED','B7BCC0','536171','252C36','3D4E61','822B37']]
    cars=[_vehicle(j,m,glasses[j%len(glasses)]) for j,m in enumerate(body)]
    roses=[blossom([mat('侧院花境 · '+s,s,.72) for s in cols]) for cols in [('9F2947','D37583','FFF3DD'),('DF943A','EBA562','FDEFAD')]] if not SNOW else []
    shrubs=[m for m in bpy.data.meshes if m.name.startswith('绿篱 · shrub_03')]
    def sidecourt(sign):
        tag='涵英楼 · '+('东' if sign>0 else '西')+'侧'
        b=Batch()
        b.box(surface,sign*122.8,-3.4,.069,42.4,81.9,.105)
        b.box(pave,sign*102.62,-3.35,.136,2.65,82.04,.157)
        # Northern and southern apron. Keep open links to east and west streets.
        for y in (-40.55,32.55):
            b.plane(surface,sign*145.28,y,.13,5.8,6.88)
            for k in grid(7,6.4,y):b.plane(paint,sign*143.03,k,.182,2.86,.38)
            for t in [109,117,132]:
                for j in (-1,1):b.box(ash,sign*t,y+j*3.49,.172,.24,.18,.22)
        # Direction arrows, tactile pedestrian line and drain gratings.
        for y in grid(52,80,-3.4):
            b.plane(tile,sign*102.62,y,.295,2.63,.024)
        for x in (112.32,132.03):
            for y in (-27,-2,20):
                dy=1 if x<120 else -1
                b.plane(paint,sign*x,y,.183,.196,2.88)
                for t in (-1,1):b.strip(paint,(sign*x,y+1.5*dy),(sign*x+t*.65,y+.55*dy),.186,.166)
            for y in (-34,-14,6,26):
                b.box(black,sign*(x-2.54),y,.175,.36,.71,.027)
                for k in grid(8,.7,y):b.plane(ash,sign*(x-2.54),k,.205,.36,.032)
        b.done(tag+'停车场 · 回车道与人行路口')
        # Three runs with two pedestrian gaps between them. 24 bays to a row.
        b=Batch();beds=Batch();parked=0
        ranges=[(-36.15,8),(-13.77,8),(8.61,8)]
        for row,x in enumerate((106.85,118.11,126.05,138.03)):
            face=1 if row%2==0 else -1
            for start,n in ranges:
                depth=2.55*n
                b.plane(stall,x*sign,start+depth/2,.181,5.28,depth)
                for k in range(n+1):
                    b.plane(paint,x*sign,start+k*2.55,.19,5.23,.095)
                for s in (-1,1):
                    b.plane(paint,(x+s*2.59)*sign,start+depth/2,.189,.103,depth)
                for k in range(n):
                    y=start+(k+.5)*2.55
                    end=sign*(x-2.08*face)
                    b.box(black,end,y,.188,.145,1.6,.104)
                    for j in (-.48,.48):b.box(wedge,end,y+j,.288,.153,.22,.018)
                    if random.random() < ([.76,.5,.42,.31] if sign<0 else [.31,.46,.37,.62])[row]:
                        f=face if random.random()<.83 else -face
                        car=repeat(random.choice(cars),sign*(x+.205*face),y+r(-.115,.115),.193,pi if sign*f<0 else 0)
                        car['lot_side']=sign;parked+=1
            for y in (-14.76,7.62):
                b.plane(pave,sign*x,y,.199,5.25,1.79)
        b.done(tag+'停车场 · 四排车位与止轮器')
        for j,x in enumerate([122.11,142.1]):
            w=2.43 if not j else 2.27
            for k,(start,n) in enumerate(ranges):
                d=2.55*n
                mid=start+d/2
                beds.box(ash,sign*x,mid,.181,w,d,.235)
                beds.box(turf,sign*x,mid,.417,w-.27,d-.28,.083)
                beds.box(cap(plant),sign*x,mid,.494,.82,d-.51,.31)
                for yy in grid(3,d-1.8,mid):
                    tree(sign*x,yy,.51,r(.80,1.17),random.choice([1,2,3,4,6,7,8]))
                for yy in grid(15,d-1,mid):
                    if shrubs:
                        sc=r(.37,.52);repeat(choice(shrubs),sign*x+r(-.1,.1),yy,.494,r(0,tau),(sc,sc,sc*.89))
                if roses:
                    for s in (-1,1):
                        for yy in grid(18,d-1.13,mid):
                            repeat(roses[(j+k)%2],sign*x+s*.687,yy,.512,0,(.77,1.24,r(.78,1.31)))
        for y in (-38,30.5):
            for x in [122.1,141.8]:
                beds.pole(slate,sign*x,y,.185,.104,4.62,.066,9)
                beds.box(slate,sign*x,y,4.68,1.47,.267,.171)
                beds.box(bulb if NIGHT else white,sign*x,y,4.638,1.275,.213,.043)
        beds.done(tag+'停车场 · 分段花丛隔离带与树池')
        if sign<0:
            # Dark canopy seen along the western curb. Its exact roof composition is unknown.
            for start,n in ranges:
                length=n*2.55
                for y in grid(4,length,start+length/2):
                    b.pole(slate,-140.37,y,.205,.095,3.05,.085,8)
                    b.line(slate,(-140.36,y,2.57),(-137.55,y,3.16),.125)
                    b.box(slate,-138.05,y,3.14,5.64,.135,.18)
                for u in grid(4,5.66,-138.05):
                    for y in grid(12,length,start+length/2):
                        b.box(cap(pv),u,y,3.24,1.395,1.681,.085)
                for u in [-140.93,-135.17]:b.box(museum,u,start+length/2,3.205,.086,length,.17)
            b.done('涵英楼 · 西侧深色分段车棚')
        print('PARK',tag,96,parked,flush=True)
    sidecourt(-1);sidecourt(1)
