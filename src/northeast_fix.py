# SPDX-FileCopyrightText: 2026 NiceAsiv
# SPDX-License-Identifier: GPL-3.0-or-later
"""Medical and chemical engineering district, in metres on its own street grid.

"""
from materials import *
from hall import _stone_panel
from planting import tree, trees
import geometry


A=.242
C,S=cos(A),sin(A)
H=23.70
panel=_stone_panel('医学化工 · 月白色分缝板','DCE1E3','D0D6DB','919EA5')
reveal=_stone_panel('医学化工 · 灰色窗套','ADBAC1','BBC3C8','7C8B94')
grille=mat('实验楼 · 消光金属网','47515A',.43,.58)
duct=mat('实验楼 · 镀锌风管','CBD3D8',.31,.51,texture=.31)
pipe=mat('实验楼 · 蓝管线','4F6094',.44,.37)
tray=mat('实验楼 · 检修步道','B4ADAA',.69,texture=.91,wet=True)
blue=mat('医学化工 · 中空玻璃','254457',.103,.61,.035 if NIGHT else 0)

# Eastings/northings rotated back by A. The aerial outline includes the two
# bridges, which are split off below to keep 东银杏路 and 东栾华路 passable.
W19=[(584,-126),(675.2,-126),(675.2,-56.5),(584,-56.5)]
S19=[(559,-173.5),(677,-172),(677,-141),(559,-141)]
E19=[(709,-172.4),(807.5,-172.4),(807.5,-167.8),(814.7,-167.8),
     (814.7,-55.5),(714.8,-55.5),(714.8,-83),(731,-83),
     (731,-139.2),(709,-139.2)]
# Preserve the existing hospital canopy at (-33,-52.5) from (432,152).
D20=[(407,-12.6),(413,-12.6),(413,-8.45),(432,-8.45),(432,-16.2),
     (493.8,-16.2),(493.8,-7.5),(501,-7.5),(501,63.1),(518.9,63.1),
     (518.9,98.8),(407,98.8)]
R21=[(582.5,-7.5),(590,-7.5),(590,-16),(670.8,-16),(670.8,-11.5),
     (674.8,-11.5),(674.8,174),(562.4,174),(562.4,136),(568,136),
     (568,90.7),(565.2,90.7),(565.2,63.1),(582.5,63.1)]


def site(x,y):
    return C*x-S*y,S*x+C*y


def rect(x0,y0,x1,y1):
    # Clockwise, outward-facing normal points into the light well.
    return [(x0,y0),(x0,y1),(x1,y1),(x1,y0)]


# Two short enclosed bridges split the paved courts of 20 and 21. Ground
# level continues under them. The much bigger north court of 21 stays open.
BUILDINGS=[
    ('19 泓润楼 · 西院',W19,[rect(606,-112,650,-82)],(584,19)),
    ('19 泓润楼 · 西院南侧独立长楼',S19,[],None),
    ('19 泓润楼 · 东院',E19,[rect(747,-141,789,-82)],None),
    ('20 泓德楼',D20,[[(433,9),(433,64),(471,64),(471,31),(460,31),(460,9)]],(501,20)),
    ('21 泓仁楼',R21,[[(623,9),(623,31),(613,31),(613,64),(650,64),(650,9)],
                     rect(592,100,650,143)],(582.5,21)),
]


def fabric(b,m,x,y,z,w,h):
    b.poly(m,[(x-w/2,y,z),(x+w/2,y,z),(x+w/2,y,z+h),(x-w/2,y,z+h)])


def deck(b,rings):
    """Roof slab sweep. Each span stops at a courtyard boundary."""
    ys=sorted({y for ring in rings for x,y in ring})
    for lo,hi in zip(ys,ys[1:]):
        y=(lo+hi)/2
        spans=[]
        for ring in rings:
            for (x0,y0),(x1,y1) in zip(ring,ring[1:]+ring[:1]):
                if min(y0,y1)<y<max(y0,y1):
                    def cross(v):return x0+(x1-x0)*(v-y0)/(y1-y0)
                    spans.append((cross(y),cross(lo),cross(hi)))
        spans.sort()
        assert len(spans)%2==0
        for (_,x,u),(_,xx,uu) in zip(spans[::2],spans[1::2]):
            if xx-x<.01:
                b.poly(cap(tray),[(x,lo,H),(uu,hi,H),(u,hi,H)])
            elif uu-u<.01:
                b.poly(cap(tray),[(x,lo,H),(xx,lo,H),(u,hi,H)])
            else:
                b.poly(cap(tray),[(x,lo,H),(xx,lo,H),(uu,hi,H),(u,hi,H)])


def perforations(b,x,w):
    # Four fields of dark square vents, plus the vertical ground-level grille.
    for row in range(4):
        for z in grid(4,3.21,7.2+row*4.42):
            for u in grid(max(3,round(w/1.04)),w*.78,x):
                fabric(b,black,u,-.07,z,.52,.39)
                fabric(b,grille,u,-.076,z,.52,.105)
    for u in grid(max(4,round(w/.85)),w*.77,x):
        fabric(b,grille,u,-.071,.63,.36,3.52)


def portico(b,w,num):
    # Film 05:25, 05:44, 06:03. Five tall piers divide six glass canopies.
    side=-1 if num!=21 else 1
    span=39.6
    x=-side*2.2
    bay=span/6
    for s in [-1,1]:
        width=(w-span)/2-s*x
        cx=s*(w-width)*.5
        b.box(panel,cx,.47,.09,width,1.04,H-.09)
        b.box(cap(white),cx,-.16,4.58,width,.39,.2)
        b.box(reveal,cx,-.12,.09,width,.33,.45)
        if s==side:perforations(b,cx,width-1.4)
    b.box(panel,x,.47,18.93,span,1.04,H-18.93)
    b.box(reveal,x,1.67,18.88,span,3.32,.24)
    # Blue-black glazed stair core beside the perforated white wall.
    stair=side*(w*.5-1.81)
    b.box(blue,stair,-.34,.24,3.61,.73,H-.24)
    for t in grid(4,3.52,stair):
        b.box(grille,t,-.74,.19,.074,.11,H-.16)
    for j in range(10):
        b.box(slate,stair,-.743,.22+2.31*j,3.63,.1,.111)
    b.box(cap(duct),stair,-.41,H-.14,3.77,.93,.26)
    for s in (-1,1):
        b.box(reveal,x+s*(span*.5-.15),1.65,.13,.32,3.54,18.81)
    b.box(dark,x,3.41,.13,span,.37,18.76)
    for i,u in enumerate(grid(6,span,x)):
        for j in range(4):
            z=.47+j*4.55
            fabric(b,pane(.66),u,3.19,z,bay-.12,4.34)
            for t in (-1,0,1):fabric(b,dark,u+t*bay*.25,3.17,z,.086,4.47)
            fabric(b,black,u,3.155,z+3.3,bay,.13)
        if i:
            t=u-bay/2
            b.box(panel,t,.035,.24,1.18,1.54,18.71)
            b.box(panel,t,-.05,.19,1.56,1.77,4.25)
            b.box(cap(white),t,-.09,.19,1.83,1.94,.49)
            b.box(ivory,t,-.83,4.24,1.32,.2,14.65)
        b.box(slate,u,-.06,4.03,bay-1.65,6.68,.29)
        b.box(cap(museum),u,-.06,4.32,bay-1.95,6.42,.083)
        b.box(grille,u,-3.31,3.67,bay-1.53,.21,.87)
        b.box(light,u,-3.13,3.92,bay-1.91,.13,.095)
        b.box(slate,u,-.19,4.39,.12,6.18,.11)
    for j in range(3):
        b.box(cap(pave2),x,-1.6+.23*j,.097+.127*j,span+.85-.33*j,9.75-.5*j,.128)


def windows(b,w,inner,vent,clinic=False):
    b.box(panel if not inner else white,0,.59,.074,w,1.23,H-.074)
    b.box(reveal,0,-.13,.085,w,.32,.43)
    if w<4:return
    start=.44
    if vent:
        start=min(9.5,w*.137)
        for s in (-1,1):perforations(b,s*(w-start)/2,start-.87)
    total=w-2*start
    count=max(1,round(total/(6.18 if inner else 6.85)))
    pitch=total/count
    for i,x in enumerate(grid(count,total)):
        # Outer bays are proud of the cladding. Atrium glazing sits in a
        # narrower frame, without the projecting upper lintels.
        size=pitch*(.84 if inner else .693)
        if not inner:
            for s in (-1,1):
                b.box(panel,x+s*(size*.5+.24),-.29,.33,.53,.78,18.73)
            b.box(cap(white),x,-.32,18.82,size+1.07,.87,.29)
        for j in range(5):
            if clinic and not j:continue
            z=.53 if j==0 else 5.49+(j-1)*4.54
            h=3.60 if j==0 else 2.59
            b.box(reveal,x,-.09,z-.23,size+.26,.19,h+.44)
            fabric(b,dark,x,-.196,z-.061,size+.12,h+.114)
            fabric(b,pane(.71),x,-.205,z,size-.097,h-.07)
            for s in (-1,1):fabric(b,slate,x+s*size*.193,-.217,z,.081,h)
            fabric(b,dark,x,-.226,z+.77*h,size,.096)
            b.box(cap(museum),x,-.26,z-.196,size+.14,.42,.116)


def edge(b,w,inner):
    # Blue roof utility runs with galvanized posts, return braces and mesh.
    b.box(grille,0,.22,H-.25,w,.76,.29)
    b.box(cap(duct),0,.18,H+.04,w,.52,.16)
    for y in (.92,2.25):
        b.box(cap(pipe),0,y,H+.23,w,.107,.115)
    if w<4:return
    h=1.13 if inner else 2.18
    for z in (.24,.61*h,h):
        b.box(grille,0,.51,H+z,w,.091,.114)
    for i,t in enumerate(grid(max(1,round(w/3.38)),w)):
        b.box(grille,t,.52,H,.114,.114,h+.11)
        b.box(slate,t,1.59,H+.101,.13,2.78,.12)
        if not inner and not i%2:
            b.line(grille,(t,.51,H+h),(t,2.76,H+.15),.092)
        if not i%3:b.box(cap(duct),t,1.52,H+.099,.33,2.46,.07)


def shell(title,outer,courts,door):
    b=Batch()
    deck(b,[outer]+courts)
    b.done(title+' · 上人屋面',(0,0,0),A)
    for idx,ring in enumerate([outer]+courts):
        for (x,y),(u,v) in zip(ring,ring[1:]+ring[:1]):
            if not idx and ((x==u==518.9) or (x==u==565.2)):
                # Ends of the enclosed bridge have supporting walls.
                is_end=True
            else:is_end=False
            width=hypot(u-x,v-y)
            a=A+atan2(v-y,u-x)
            pos=site((u+x)/2,(v+y)/2)
            if door and x==u==door[0] and width>60:
                portico(b,width,door[1])
                desc=' · 六跨门厅'
            else:
                vent=not idx and width>59
                windows(b,width,idx>0 or is_end,vent,y==v==-8.45)
                desc=' · 庭院窗列' if idx else ' · 月白色外墙'
            edge(b,width,idx>0)
            b.done(title+desc,(*pos,0),a)


def bridge(name,x0,x1,y0,y1):
    # A single glazed box spans the street with a clear ground floor.
    b=Batch()
    w=x1-x0
    d=y1-y0
    b.box(grille,0,0,5.35,w,d,1.2)
    b.box(cap(tray),0,0,H-.36,w,d,.36)
    for s in (-1,1):
        y=s*d*.5
        b.box(panel,0,y,5.35,w-5.1,.62,1.45)
        b.box(panel,0,y,H-4.5,w-5.1,.62,4.48)
        b.box(light,0,y-s*.34,5.20,w-6,.18,.117)
        for t in (-1,1):
            b.box(panel,t*(w/2-3.88),y,5.4,2.56,.72,H-5.4)
            b.box(blue,t*(w/2-1.24),y-s*.29,5.42,2.57,.26,H-5.44)
        for u in grid(5,w-10.8):
            for v in grid(5,4.19,u):b.box(dark,v,y+s*.312,20.42,.46,.07,1.97)
        for x in grid(15,w-10.11):
            for j in range(3):
                b.box(blue if j==1 else pane(.23),x,y-s*.54,6.72+j*4.19,(w-10.11)/15,.19,4.21)
            b.box(grille,x,y-s*.36,6.52,.092,.29,12.89)
        for z in (6.63,10.83,15.03,19.15):
            b.box(dark,0,y-s*.38,z,w-9.9,.29,.23)
        for z in (H+.28,H+1.19,H+2.24):
            b.box(grille,0,y-s*.62,z,w,.13,.13)
        for t in grid(14,w):
            b.box(slate,t,y-s*.62,H,.14,.14,2.29)
            b.line(grille,(t,y-s*.62,H+2.24),(t,y-s*3.3,H+.12),.084)
    for y in grid(3,6):
        b.box(grille,0,y,H+.14,w,.41,.16)
        b.box(cap(duct),0,y,H+.36,w,.27,.24)
    for x in grid(12,w):
        b.box(slate,x,0,H,.19,6,.22)
        b.box(slate,x,0,5.23,.18,d,.143)
    b.done(name,(*site((x0+x1)/2,(y0+y1)/2),0),A)


def court_link(name,x0,x1):
    """Lighter enclosed galleries between the two sides of each south court."""
    b=Batch()
    width=x1-x0
    for j in range(3):
        z=4.94+4.54*j
        b.box(reveal,0,0,z,width,5.96,.52)
        for y in (-2.79,2.79):
            for u in grid(14,width):
                b.box(blue if j==1 else pane(.31),u,y,z+.52,width/14-.06,.1,4.02)
                b.box(grille,u-width/28,y,z+.51,.073,.22,4.05)
            b.box(grille,0,y,z+3.55,width,.2,.117)
    b.box(panel,0,0,18.56,width,6.19,.63)
    b.box(cap(tray),0,0,19.19,width,6.08,.13)
    for s in (-1,1):
        b.box(grille,0,2.76*s,19.31,width,.16,.21)
        b.box(light,0,s*2.54,4.86,width,.096,.098)
    for u in (-width*.27,width*.27):
        for y in (-2.16,2.16):
            b.box(panel,u,y,.12,.46,.52,4.85)
    b.done(name,(*site((x0+x1)/2,36),0),A)


def solar_and_skylight():
    # The surveyed west roof of 20 shows an oblique, staggered PV row.
    b=Batch()
    for j in range(4):
        x=419.1+(.34 if j%2 else -.34)
        y=14.8+j*10.52
        a=-.28
        def pt(u,v):
            return (x+u*cos(a)-v*sin(a),y+u*sin(a)+v*cos(a),H+.47+v*.279)
        for t in grid(6,10.8):
            for v in (0,1.5,3):
                b.poly(cap(pv),[pt(t+u,v+q) for u,q in
                                  ((-.863,.034),(.863,.034),(.863,1.46),(-.863,1.46))])
            for v in (.2,4.3):
                X,Y,Z=pt(t,v)
                b.box(grille,X,Y,H,.09,.11,Z-H)
        for v in (0,1.5,3,4.5):
            b.line(duct,pt(-5.49,v),pt(5.49,v),.069)
        for t in range(7):
            b.line(duct,pt(-5.4+t*1.8,0),pt(-5.4+t*1.8,4.5),.065)
    b.done('20 泓德楼 · 西翼斜排光伏',(0,0,0),A)

    # Square roof lantern at the centre of the larger east court of 19.
    b.box(reveal,0,0,.123,13.86,13.86,.7)
    b.box(blue,0,0,.823,13.54,13.54,2.17)
    for j in range(4):
        a=j*pi/2
        def point(t,v):
            r=6.94-v
            return (t*cos(a)+r*sin(a),t*sin(a)-r*cos(a),3.02+v*.217)
        b.poly(cap(blue),[point(-6.94,0),point(6.94,0),point(0,6.94)])
        b.line(duct,point(-6.94,0),point(0,6.94),.113)
        for i in range(4):
            v=i*1.735
            b.line(duct,point(v-6.94,v),point(6.94-v,v),.083)
        for t in grid(7,13.86):
            b.line(duct,point(t,0),point(t,6.94-abs(t)),.084)
            x,y,z=point(t,.12)
            b.box(grille,x,y,.81,.13,.13,2.22)
    b.done('19 泓润楼 · 东院方形玻璃采光棚',(*site(768,-111.5),0),A)


def services():
    # Roof access penthouses sit over the corner cores, not in the courtyards.
    b=Batch()
    for x,y in [(595,-69),(664,-68),(663,-156),(580,-154),(727,-69),(795,-70),
                (724,-154),(802,-155),(420,84),(491,77),(479,-3),(420,3),
                (601,0),(663,53),(580,157),(663,158),(597,78),(661,0)]:
        b.box(panel,x,y,H,11.55,7.81,2.75)
        b.box(grille,x,y,H+2.74,11.96,8.17,.14)
        b.box(cap(duct),x,y,H+2.88,11.59,7.93,.096)
        for u in grid(4,11.1,x):
            b.box(grille,u,y,H+2.96,.065,7.71,.08)
        for s in (-1,1):
            b.box(slate,x,y+s*3.912,H+.63,7.75,.13,1.57)
            for j in range(5):
                b.box(museum,x,y+s*4.01,H+.67+j*.317,7.81,.11,.074)
        b.box(dark,x+5.79,y,H+.08,.16,1.82,2.3)
        b.box(cap(white),x+6.33,y,H+2.41,1.35,2.33,.14)
    b.done('医学化工组团 · 屋顶楼梯与电梯机房',(0,0,0),A)

    # Use linked meshes for the repeated air-handling units, duct risers
    # and equipment trays; their approximate positions follow 05:44/06:03.
    b.box(slate,0,0,0,3.42,7.59,.22)
    b.box(white,0,1.63,.22,2.73,3.45,1.63)
    for s in (-1,1):
        b.pole(grille,0,1.63+s*.81,1.846,.717,.118,n=12)
        b.pole(museum,0,1.63+s*.81,1.95,.16,.09,n=8)
        for j in range(3):
            b.box(slate,0,1.63+s*.81,1.982,1.41,.049,.061,j*pi/3)
        b.box(museum,s*1.37,1.63,.49,.114,3.07,1.16)
        for z in grid(5,1.14,1.08):
            b.box(duct,s*1.426,1.63,z,.123,3.01,.054)
        b.box(duct,s*.72,-1.66,.73,.69,3.62,.61)
        b.box(duct,s*.72,-3.24,.23,.69,.64,.64)
        for t in (-.6,-2.61):b.box(museum,s*.72,t,.68,.75,.09,.71)
    unit=b.mesh('科研屋面 · 双风扇排风机组')
    for x,y,n,k in [(631,-69,9,0),(628,-154,11,2),(665,-107,8,1),
                     (759,-66,9,0),(804,-108,9,1),(761,-155,10,2),
                     (418,62,4,3),(454,82,8,0),(454,-3,6,2),(485,39,6,1),
                     (605,34,7,3),(629,-4,7,2),(634,82,10,0),(628,159,10,0),
                     (664,119,8,1),(580,115,4,3),(663,28,5,1)]:
        a=k*pi/2
        for u in grid(n,n*4.24):
            repeat(unit,*site(x+cos(a)*u,y+sin(a)*u),H,A+a)
        for s in (-1,1):
            X=x-sin(a)*s*5.34
            Y=y+cos(a)*s*5.34
            b.box(slate,X,Y,H,n*4.24,1.46,.21,a)
            b.box(cap(duct),X,Y,H+.21,n*4.24,1.12,.64,a)
            for u in grid(n,n*4.24):
                b.box(museum,X+cos(a)*u,Y+sin(a)*u,H+.17,.19,1.23,.76,a)
    # Long distribution lines on all four roof wings, grouped by colour.
    for x,y,length,a in [(448,70,73,0),(455,-8.7,57,0),(413,38,73,pi/2),
                         (494,36,71,pi/2),(635,93,59,0),(633,68,57,0),
                         (668.6,76,146,pi/2),(746,-163.6,55,0),(635,-63,57,0),
                         (619,-165,95,0),(594,-94,41,pi/2),(628,-119,66,0)]:
        for i,m in enumerate((pipe,duct,grille,duct,pipe)):
            u=(i-2)*.37
            b.box(cap(m),x-sin(a)*u,y+cos(a)*u,H+.32,length,.19,.19,a)
        for u in grid(round(length/4.72),length):
            b.box(grille,x+cos(a)*u,y+sin(a)*u,H,.23,2.16,.32,a)
    b.done('医学化工组团 · 风管与管托',(0,0,0),A)


def gardens():
    b=Batch()
    # Reuse earlier grid planting from details.accents inside these plots. A
    # tree from the old regular grid can otherwise grow through a stairwell.
    available=[]
    species=set(trees)
    for obj in scene.objects:
        if obj.type!='MESH' or obj.data not in species or obj.location.z>1:continue
        u,v,_=obj.location
        x,y=C*u+S*v,C*v-S*u
        if (550<x<831 and -180<y<-44 or
            399<x<534 and -29<y<106 or
            550<x<684 and -29<y<185):
            available.append(obj)
    def field(x0,x1,y0,y1):
        b.plane(cap(pave),.5*(x0+x1),.5*(y0+y1),.111,x1-x0,y1-y0)
    field(552,684,-178,-45)
    field(702,830,-178,-45)
    field(400,533,-28,105)
    field(551,683,-28,184)

    def bed(x,y,w,d,n,scale=.78):
        b.box(ash,x,y,.069,w+.54,d+.54,.266)
        b.box(turf,x,y,.319,w,d,.096)
        vertical=d>w
        a=pi/2 if vertical else 0
        length=max(w,d)
        width=min(w,d)
        for s in (-1,1):
            for t in grid(max(1,round(length/3)),length):
                X=x-s*(width*.5-.48) if vertical else x+t
                Y=y+t if vertical else y+s*(width*.5-.48)
                h=r(.33,.65)
                b.box(plant,X,Y,.376,length/max(1,round(length/3))+.017,.79,h,a)
                if SNOW:b.box(snow,X,Y,.371+h,length/max(1,round(length/3)),.81,.092,a)
        for t in grid(n,length-1.2):
            f=r(-.16,.16)*width
            X=x+(f if vertical else t)
            Y=y+(t if vertical else f)
            u,v=site(X,Y)
            # Stay clear of the hospital and #22 tree adjustment in north_extra.
            if (396<u<424 and 80<v<114) or (404<u<479 and 235<v<330):continue
            size=scale*r(.82,1.18)
            if available:
                obj=available.pop()
                obj.location=(u,v,.412)
                obj.scale=(size,size,size*r(.88,1.23))
            else:tree(u,v,.412,size,-1)

    def garden_spaces():
        for _,_,courts,_ in BUILDINGS:
            for p in courts:
                if len(p)==4:
                    yield p
                else:
                    (x0,y0),(x1,_)=p[0],p[-1]
                    yield rect(x0,y0,x1,32)
                    yield rect(min(x for x,y in p),40,max(x for x,y in p),64)
    for court_vertices in garden_spaces():
        (x0,y0),_,(x1,y1),_=court_vertices
        w=x1-x0
        d=y1-y0
        x=(x1+x0)/2
        y=(y1+y0)/2
        b.plane(cap(tile),x,y,.145,w,d)
        b.plane(cap(pave2),x,y,.151,w,2.45)
        for s in (-1,1):
            if x0==747:
                for sign in (-1,1):
                    bed(x+s*10.3,y+sign*17.5,13.8,13.4,2,.72)
            else:bed(x+s*(w*.235),y,w*.403,d-8.5,max(2,round(d/7)),.71)
            for t in (-1,1):
                v=y+t*(d/2-2.82)
                b.box(slate,x+s*w*.26,v,.164,3.33,.43,.37)
                b.box(cap(bronze),x+s*w*.26,v,.532,3.7,.51,.11)

    # Portal plazas and roadside belts, with openings for the hospital access.
    for x,y,s in [(584,-91,-1),(501,28,1),(582.5,28,-1)]:
        b.plane(cap(tile),x+s*17.6,y,.142,34.4,45)
        for v in grid(8,43.8,y):
            b.plane(cap(pave2),x+s*15.8,v,.153,31.5,.19)
        for t in (-1,1):
            bed(x+s*19.63,y+t*23.5,21.2,4.8,3,.86)
            bed(x+s*25.95,y+t*13.3,6.5,11.3,2,.73)
            for v in grid(6,14,y+t*13.3):
                b.pole(slate,x+s*31.83,v,.132,.143,.64,n=7)
                b.pole(duct,x+s*31.83,v,.775,.147,.083,n=7)
    # South frontage, rows of plane trees and frontage hedges.
    for x,y,w,d,n in [
            (453,-22,37,4.9,5),(403.2,28,3.5,58,8),(455,102.6,76,3.4,9),
            (614,-23.8,101,5.4,13),(680,57,3.7,141,17),(680,152,3.7,36,5),
            (615,180,103,4.19,14),(556.4,135,4.52,79,9),
            (611,-49.9,109,5.32,14),(680,-124.9,3.86,73,9),
            (765,-49.25,103,5.47,13),(823,-112,6.4,111,16),
            (710,-111,5.51,39,5),(621,-176.1,101,2.76,14),(761,-175.7,91,2.5,11)]:
        bed(x,y,w,d,n,.94)

    # Road-level glass canopy and green island in front of 21 (06:03).
    b.box(reveal,565,-10.7,.109,7.81,18.7,.51)
    b.box(cap(blue),565,-10.7,.619,7.66,18.5,.14)
    for t in grid(10,18.5,-10.7):
        b.box(cap(duct),565,t,.763,7.85,.071,.076)
    for t in grid(4,7.9,565):
        b.box(cap(duct),t,-10.7,.769,.082,18.7,.092)
    # Leave a continuous open slot between the west courtyard and south bar.
    b.plane(cap(tile),629.4,-133.6,.134,92.2,5.72)
    for t in (-1,1):
        for u in grid(9,84,630):
            b.pole(black,u,-133.6+t*3.64,.109,.108,.87,n=6)
            b.pole(light,u,-133.6+t*3.64,.971,.109,.18,n=6)
    for x,y,a in [(542,28,0),(542,-12,0),(693,-105,0),(611,-36,pi/2),
                  (455,-37,pi/2),(743,-36,pi/2)]:
        for t in grid(9,9):
            b.plane(paint,x-t*sin(a),y+t*cos(a),.107,9.87,.52,a)
    b.done('医学化工 · 内庭、广场与林带',(0,0,0),A)


def build():
    saved=random.getstate()
    current=geometry.group.name
    try:
        random.seed(192021)
        layer('08b  医学化工 · 泓润、泓德、泓仁')
        for spec in BUILDINGS:shell(*spec)
        bridge('19 东西院 · 东栾华路上空连廊',675.2,714.8,-83,-56.5)
        bridge('20 至 21 · 东银杏路上空连廊',518.9,565.2,63.1,90.7)
        court_link('20 泓德楼 · 内院横连廊',433,471)
        court_link('21 泓仁楼 · 南院横连廊',613,650)
        solar_and_skylight()
        services()
        gardens()
    finally:
        layer(current)
        random.setstate(saved)
