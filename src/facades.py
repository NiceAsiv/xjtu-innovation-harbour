# SPDX-FileCopyrightText: 2026 NiceAsiv
# SPDX-License-Identifier: GPL-3.0-or-later
"""Metal screens, deep oculi and glazed circulation foyers on the cultural axis."""
from materials import *
_rng=random.Random(67123)
# Copper mesh is a warm weathered brown. The reading room screen is very pale
# in daylight, but its fritted glazing and ceiling lights show through at dusk.
_mesh=mat('阅览中心 · 穿孔铝板','C2C9C8' if not NIGHT else '505B62',.477,.32,texture=.422,bump=.003)
_metal=mat('阅览中心 · 拉丝铝框','DDE1DC' if not NIGHT else '808B8D',.33,.45)
_rust=mat('工程博物馆 · 耐候钢幕墙','8D4940',.58,.32,texture=.253,bump=.004)
_brown=mat('工程博物馆 · 竖向钢肋','98554B',.494,.41,texture=.713)
_copper=mat('工程博物馆 · 天井压顶','B87B70',.47,.39,texture=.48)
_mullion=mat('竖梃 · 黑钛铝型材','2D393E',.311,.529)
_crown=mat('阅览中心 · 透光女儿墙','CAD4CA',.483,.11,.617*L if NIGHT else .166*L,'DFEFD8')
_cool=mat('阅览中心 · 首层灯膜','849796',.23,.25,L*.283,'E1F4FF')
_amber=mat('博物馆 · 橱灯','706253',.237,.315,L*.642,'FFE2AE')
_glass=tuple(mat('文化场馆 · 冷灰玻璃 '+col,col,.122,.413) for col in ('324752','273D47','192C3B','2B363F','364D54'))
# The real expanded-metal skin admits partial views through to the interior.
# At drone distances a constant projected open-area fraction keeps the grid
# from aliasing. The mullions and light shafts remain physical geometry.
for _mat,_coverage in [(_mesh,.684 if NIGHT else .824),(_crown,.865),(_rust,.965)]:
    _mat.node_tree.nodes.get('Principled BSDF').inputs['Alpha'].default_value=_coverage
_band=mat('阅览中心 · 幕墙楼板断面','A4AEAC' if not NIGHT else '343F44',.48,.13)

def _tint(warm=False,chance=.48):
    if _rng.random()<chance*(.75 if NIGHT else .21 if GOLD else .16 if SNOW else .025):
        return _amber if warm else _cool
    return _rng.choice(_glass)

def _ribs(b,w,h,ma,center=None,open_court=False):
    # A genuine hole in the secondary skin: the shadowed cylindrical reveal,
    # glass curtain wall behind and transom are separate geometry.
    if center:
        u,z0,radius=center
        gateway=z0<radius
        theta=-math.asin((z0-.41)/radius) if gateway else 0
        span=pi-2*theta if gateway else tau
        for a,c,y,material in [(radius-.11,radius+.104,-.147,ma),
                                 (radius-.231,radius-.098,-.12,_mullion)]:
            disc(b,material,u,y,z0,a,c,theta=theta,span=span,n=88,vertical=True)
        def point(i,y):
            a=theta+i*span/88
            return u+(radius-.195)*cos(a),y,z0+(radius-.195)*sin(a)
        for i in range(88):
            b.poly(ma,[point(i,-.13),point(i+1,-.13),point(i+1,1.019),point(i,1.019)])
        # Louvered vents, vertical lights and the bridge linking the upper halls.
        if not open_court and not gateway:
            b.box(_mullion,u,.813,z0-.566,radius*1.875,.395,.643)
            b.box(ma,u,.748,z0-.264,radius*1.86,.37,.181)
        for f in ([] if open_court or gateway else grid(7,1.79*radius,u)):
            d=sqrt((radius-.193)**2-(f-u)**2)
            b.box(_mullion,f,.875,z0-d,.097,.226,d*2)
    for x in grid(round(w/1.296),w):
        if center and abs(x-u)<radius:
            d=sqrt(radius**2-(x-u)**2)
            for z,H in [(.713,z0-d-.719),(z0+d,h-z0-d)]:
                if H>0:b.box(ma,x,-.057,z,.05,.145,H)
        else:b.box(ma,x,-.057,.713,.054,.146,h-.713)
    for z in grid(round(h/4.12),h):
        if center and abs(z-z0)<radius:
            d=sqrt(radius**2-(z-z0)**2)
            for a,c in [(-w/2,u-d),(u+d,w/2)]:
                b.box(ma,(a+c)/2,-.038,z,c-a,.114,.059)
        else:b.box(ma,0,-.038,z,w,.114,.056)
    b.box(cap(ma),0,-.027,h-.177,w+.123,.291,.228)
    if center and gateway:
        for a,c in ((-w/2,u-radius),(u+radius,w/2)):
            b.box(ma,(a+c)/2,.262,.31,c-a,.61,.546)
        for a in grid(6,radius*2,u):
            b.box(_glass[1],a,1.089,.48,radius/3-.056,.08,7.31)
            b.box(ma,a-radius/6,1.01,.452,.088,.116,7.275)
            b.box(ma,a,1.01,3.532,radius/3,.12,.114)
            if abs(a-u)<radius*.46:
                b.box(_metal,a,.941,1.371,.066,.087,.948)
        b.box(cap(pave2),u,-1.915,.391,radius*1.92,6.14,.087)
        b.box(_amber,u,.927,3.726,radius,.131,.069)
    else:b.box(ma,0,.262,.31,w+.023,.611,.546)

def _screen(w,h,red,aperture=None,entry=False,open_court=False):
    b=Batch()
    ma=_brown if red else _metal
    face=_rust if red else _mesh
    gateway=aperture and aperture[1]<aperture[2]
    # Night lighting behind the muted openwork screen follows the floor slabs.
    bottom=4.51 if entry or open_court else .761
    head=h-2.58
    floorcount=max(2,round((head-bottom)/4.24))
    dh=(head-bottom)/floorcount
    n=round(w/1.96)
    for x in grid(n,w):
        b.box(_tint(red,.74),x,.899,.475,w/n-.067,.113,bottom-.49)
        b.box(_mullion,x,.807,bottom*.763,w/n,.105,.076)
        b.box(_mullion,x,.819,.467,.066,.119,bottom-.45)
        blind=(open_court or gateway) and abs(x-aperture[0])<aperture[2]+w/n
        if not blind:b.box(_mullion,x+.5*w/n,.788,.534,.114,.344,h-.725)
        for j in range(floorcount):
            z=bottom+j*dh
            tint=_tint(red,.455)
            if blind:continue
            b.box(tint,x,1.095,z,w/n,.17,dh-.042)
            b.box(_mullion,x,.991,z+dh*.788,w/n,.233,.086)
            b.box(_mullion,x,.992,z+dh*.141,w/n,.128,.139)
            if not red:b.box(_band,x,.455,z+.079,w/n,.217,.707)
        b.box(_tint(red,.621),x,1.101,head,w/n,.17,h-head-.013)
    for z in (bottom,head):
        if not gateway or z!=bottom:b.box(_mullion,0,.951,z-.257,w,.572,.343)
    # Polygon strips follow the rim, so no coincident decal or alpha stack is needed.
    zs=[bottom+k*dh for k in range(floorcount+1)]+[h]
    if aperture:
        u,z0,radius=aperture
        zs.extend(z0+radius*sin(pi*(j/44-.5)) for j in range(45))
    def part(a,c,d,e,z,z1,m):
        if min((c-a),(e-d))>.005:
            b.poly(m,[(a,.018,z),(c,.018,z),(e,.018,z1),(d,.018,z1)])
    zs=sorted(set(z for z in zs if z>=bottom))
    for z,z1 in zip(zs,zs[1:]):
        if z1-z<.0001:continue
        m=_crown if not red and z>=head else face
        if aperture and z0-radius<(z+z1)/2<z0+radius:
            d=sqrt(max(0,radius**2-(z-z0)**2));e=sqrt(max(0,radius**2-(z1-z0)**2))
            part(-w/2,u-d,-w/2,u-e,z,z1,m)
            part(u+d,w/2,u+e,w/2,z,z1,m)
        else:part(-w/2,w/2,-w/2,w/2,z,z1,m)
    _ribs(b,w,h,ma,aperture,open_court)
    for z in (bottom,head):
        if not aperture or abs(z-aperture[1])>aperture[2]:
            b.box(ma,0,.322,z,w+.155,.913,.186)
            if z==head and NIGHT:b.box(_amber if red else _cool,0,-.138,z,w,.076,.07)
    if entry:
        b.box(cap(ma),0,-1.426,4.41,w*.737,4.289,.334)
        b.box(_mullion,0,-3.531,4.207,w*.729,.224,.178)
        b.box(_amber if red else _cool,0,-3.441,4.154,w*.697,.159,.148)
        for x in (-.332*w,.332*w):b.box(_mullion,x,-2.681,.312,.207,.207,3.984)
    return b.mesh(('博物馆 · 耐候钢肋' if red else '阅览中心 · 银灰铝网')+('与月洞' if aperture else '与门厅'))

def _roof(b,x,y,w,d,h,red,k):
    # The long court behind the west oculus is open. The other bays have
    # staggered orthogonal screens over recessed terraces (00:27–00:32).
    ma=_brown if red else _metal
    trim=_copper if red else _metal
    glass=[_rng.choice(_glass) for _ in range(round(w/5))]
    gen=random.Random(724+k+22*red)
    def bar(X,Y,W,D,z,t,m=ma):
        b.box(m,X,Y,z,W,D,t)
        if SNOW:b.box(cap(m),X,Y,z+t,W+.02,D+.02,.049)
    def rim(X,Y,W,D,T,z,t):
        for s in (-1,1):
            bar(X+s*(W-T)/2,Y,T,D,z,t)
            bar(X,Y+s*(D-T)/2,W-2*T,T,z,t)
    def screen(X,Y,W,D):
        # Bays share girders, but intermediate frames stop or turn back
        # independently. Thin bright seams trace the tops of the girders.
        nx=max(1,round(W/7.4));ny=max(1,round(D/6.7))
        dx=W/nx;dy=D/ny
        b.box(cap(ash),X,Y,h-2.17,W,D,.24)
        for i,U in enumerate(grid(nx,W,X)):
            bar(U-dx/2,Y,.225,D,h-.862,.703)
            for j,V in enumerate(grid(ny,D,Y)):
                bar(U,V-dy/2,dx,.194,h-.758,.619)
                if gen.random()<.68:
                    b.box(glass[(i+j)%len(glass)],U,V,h-1.925,dx-.71,dy-.84,.174)
                    for s in (-1,1):
                        b.box(trim,U+dx*.25*s,V,h-1.751,.101,dy-.84,.13)
                a=gen.choice([.22,.34,.48,.67,.78])
                c=gen.choice([.2,.31,.53,.74])
                u=U+(a-.5)*dx;v=V+(c-.5)*dy
                if (i+j)%2:
                    bar(u,V,.164,dy,h-.527,.34)
                    bar(U+dx*(a-1)/2,v,a*dx,.147,h-.497,.321,trim)
                    bar(U+dx*a/2,2*V-v,(1-a)*dx,.157,h-.514,.35)
                else:
                    bar(U,v,dx,.176,h-.644,.456)
                    bar(u,V+dy*(c-1)/2,.149,c*dy,h-.53,.38)
                    bar(2*U-u,V+dy*c/2,.16,(1-c)*dy,h-.501,.35,trim)
                if gen.random()<.59:
                    rim(U,V,dx*.68,dy*.67,.123,h-.449,.32)
        bar(X+W/2,Y,.22,D,h-.91,.72)
        bar(X,Y+D/2,W,.212,h-.92,.735)
    rim(x,y,w-.05,d-.05,.86,h-2.31,2.327)
    for s in (-1,1):
        bar(x+s*(w/2-.443),y,.865,d,h+.02,.101,trim)
        bar(x,y+s*(d/2-.443),w-1.75,.864,h+.02,.101,trim)
        for v in grid(round(d/1.28),d,y):
            b.box(ma,x+s*(w/2-.443),v,h+.122,.853,.029,.012)
        for u in grid(round(w/1.28),w-1.75,x):
            b.box(ma,u,y+s*(d/2-.443),h+.122,.026,.847,.012)
    W=w-1.74;D=d-1.74
    if red and k==1:
        Y=y+7.6;T=12.9
        wall=y+1.15
        screen(x,(wall+y-D/2)/2,W,wall-y+D/2)
        b.box(ma,x,wall,9.51,W,.56,h-9.45)
        b.box(ma,x,y+D/2-.41,9.51,W,.79,h-9.51)
        b.box(ma,x+W/2-.44,Y,9.51,.86,T,h-9.51)
        b.box(cap(pave2),x,Y,9.55,W,T,.226)
        for a in grid(13,W-7,x+.45):
            bar(a,Y,.245,T,h-4.318,1.391)
            b.box(trim,a,Y,h-2.922,.26,T,.069)
        b.box(_mullion,x-W/2+1.03,Y,9.78,.102,T,.975)
        b.box(trim,x-W/2+1.03,Y,10.76,.136,T,.068)
    elif k==4:
        b.box(cap(pave2),x,y,h-2.27,W,D,.147)
        for a in grid(3,4,x+W*.29):
            b.box(_metal,a,y+2.51,h-2.121,1.15,.59,.917)
            b.box(_mullion,a,y+2.21,h-1.97,.751,.052,.579)
    elif k==1 and not red:
        # Four rectangular panels around the square reading-room light well.
        for s in (-1,1):
            screen(x+s*(W+8)/4,y,(W-8)/2,D)
            screen(x,y+s*(D+8)/4,8,(D-8)/2)
        rim(x,y,8.28,8.28,.386,h-5.26,5.25)
        b.box(_glass[2],x,y,h-5.261,8,8,.082)
    elif red and k==0:
        screen(x,y+3.1,W,D-6.2)
        b.box(ma,x,y-D/2+6.2,h-5.24,W,.461,5.21)
        b.box(_glass[1],x,y-D/2+3.1,h-5.24,W,6.2,.069)
        for a in grid(3,W,x):bar(a,y-D/2+3.1,.512,6.2,h-1.451,1.093)
    else:screen(x,y,W,D)

def _volume(b,x,y,w,d,h,red,k):
    b.box(_mullion,x,y,.239,w-2.32,d-2.31,9.26 if red and k==1 else h-5.52)
    b.box(_metal,x,y,.142,w+.169,d+.135,.289)
    _roof(b,x,y,w,d,h,red,k)
    for i in range(4):
        angle=i*pi/2
        W,D=(w,d) if i%2==0 else (d,w)
        central=(i==(1 if red else 3))
        aperture=None
        if k==0 and central:aperture=(0.,h*.535,5.32)
        court=red and k==1 and i==3
        if court:aperture=(-7.6,15.0,5.28)
        if k==1 and i==0 and not red:aperture=(-7.22,13.14,5.64)
        if k==2 and central:aperture=(-5.38,7.581,4.415) if red else (4.47,1.84,5.52)
        if k==2 and i==0 and red:aperture=(7.19,15.69,5.16)
        entry=(i==0 and k==4) or (i==2 and k==0) or (i==1 and k==1 and not red)
        me=_screen(W,h,red,aperture,entry,court)
        repeat(me,x+sin(angle)*D/2,y-cos(angle)*D/2,0,angle)
    for s in (-1,1):
        for t in (-1,1):b.box(_brown if red else _metal,x+s*w*.5,y+t*d*.5,.292,.169,.178,h-.213)

def _path(b,s,red):
    x=s*89
    ma=_brown if red else _metal
    b.plane(pave,x,-184,.136,105,107)
    # Three-level plinth and the curb around the lawn by the north lobby.
    for i in range(3):
        b.box(cap(pave2),x,-184,.137,84.28-i*.714,82.83-i*.596,.066+i*.078)
    b.box(ash,s*96,-127,.093,79.31,23.288,.236)
    b.plane(turf,s*96,-127,.334,78.64,22.891)
    b.plane(cap(pave2),s*83,-121,.348,5.72,46.24)
    b.plane(pave2,s*95.42,-129.47,.354,77.225,2.67)
    b.box(_mullion,56*s,-184,.221,21.04,17.593,4.811)
    for j in grid(10,17.43,-184):
        b.box(_tint(red,.723),45.458*s,j,.48,.105,1.622,4.164)
        b.box(ma,45.319*s,j+.826,.41,.257,.08,4.642)
    b.box(cap(ma),54*s,-184,5.163,17.716,18,.123)
    for dy in (-1,1):
        y=-184+dy*8.85
        for a in grid(9,15.22,53.22*s):
            b.box(_tint(red,.627),a,y,.42,1.638,.128,4.584)
            b.box(_mullion,a+.815,y,.365,.085,.391,4.752)
    # Glazed stair enclosure and small canopy facing the central avenue.
    b.box(_mullion,s*43.58,-207,.25,6.238,11.363,3.614)
    for u in grid(9,11.071):
        b.box(_tint(red,.211),s*40.42,-207+u,.41,.12,1.112,3.207)
    b.box(cap(ma),s*43.58,-207,3.86,6.45,11.678,.285)
    for j in range(4):b.box(cap(pave2),s*(39.523+j*.382),-207,.273-j*.043,.387,11.278,.147)
    for j in (-1,1):
        b.box(slate,s*48,-213+10.391*j,.272,9.5,.095,.187)
        for t in grid(5,8.8,48*s):b.box(_metal,t,-213+10.391*j,.346,.067,.069,1.002)
        b.box(_metal,s*48,-213+10.391*j,1.32,9.5,.083,.065)
    for u in (60,82,113,130):
        for v in (-119.9,-140.1):
            b.pole(_mullion,u*s,v,.383,.109,4.219,.072,n=8)
            b.pole(_cool,u*s,v,4.584,.223,.322,.311,n=9)
            b.pole(_metal,u*s,v,4.911,.334,.105,.152,n=9)

def _watercourt():
    # Overhead sequence at 00:20–00:22. A long unbroken reflecting pool,
    # shallow transverse forebay, then staggered curved bronze weirs.
    b=Batch()
    metal=mat('西迁广场 · 弧形铜质堰板','976845',.34,.663,.033*L,'D89257')
    edge=mat('西迁广场 · 堰顶压条','D5A375',.269,.627,.096*L,'FFAA56')
    pool=mat('西迁广场 · 倒影池','1E342F',.077,.205,bump=.007 if RAIN else .002)
    lamp=mat('西迁广场 · 池内灯','967048',.35,.32,.435*L,'FFBA82')
    # Existing grid underneath is retained as the submerged drain bed.
    for y,w,d in [(-124.,30.6,29.1),(-163.,15.5,43.4)]:
        b.box(ash,0,y,.496,w+.69,d+.75,.328)
        b.plane(pool,0,y,.839,w,d)
        for s in (-1,1):
            b.box(cap(_metal),s*(w/2+.135),y,.819,.316,d+.634,.117)
            b.box(cap(_metal),0,y+s*(d/2+.137),.818,w,.314,.129)
        if y==-163.:
            for s in (-1,1):
                for x in grid(15,15.6):
                    b.pole(_mullion,x,y+21.88*s,.89,.038,.329,n=6)
                    b.pole(edge,x,y+21.88*s,1.219,.061,.046,n=6)
                b.box(_mullion,0,y+21.88*s,1.151,14.57,.022,.032)
        else:
            for j in range(3):
                b.box(cap(ash),0,-133.35-j*.425,.831,30.67,.433,.354-.081*j)
            for s in (-1,1):
                for i in range(2):
                    b.box(cap(ash),s*(14.75-i*.467),-121.53,.832,.471,23.96,.229+.147*i)
                    b.box(cap(ash),0,-110.04-i*.47,.834,28.24,.487,.234+.15*i)
            for x in grid(5,23.722):
                b.box(metal,x,-135.87,.838,.096,3.59,.123)
                b.box(edge,x,-135.87,.961,.123,3.59,.026)
                for dy in (-1.76,1.76):
                    b.box(metal,x,-135.87+dy,.84,4.744,.109,.121)
            for idx,x in enumerate(grid(7,25.08)):
                z=.84
                h=.56 if idx%2 else .481
                # Alternate the bend positions along adjacent water channels.
                points=[]
                for j in range(39):
                    u=j/38.
                    curve=math.tanh((u-(.62 if idx%2 else .41))*10.74)
                    points.append((x+1.309*curve,-132.98+u*22.104))
                for p,q in zip(points,points[1:]):
                    b.strip(metal,p,q,z,.132,h)
                    b.strip(edge,p,q,z+h,.177,.056)
                for dy in (-130.7,-114.91):
                    b.pole(lamp,x+(1.15 if dy>-120 else -1.15),dy,1.404,.137,.048,n=8)
    b.done('西迁广场 · 倒影池与铜质曲流堰')

def build_facades():
    layer('20  学术文化区 · 博物馆 / 阅览中心')
    _watercourt()
    for s in (-1,1):
        red=s<0
        b=Batch()
        _path(b,s,red)
        for k,(u,v,w,d,h) in enumerate([
                (83,-161,46,35,23.95 if red else 21.35),
                (106,-194.25,37,31.3,24.71 if red else 22.9),(69,-207.5,34,25,23.1 if red else 17.2),
                (65.11,-186.8,24.37,16.3,12.9),(104,-215,35,10,12.2)]):
            _volume(b,u*s,v,w,d,h,red,k)
        b.done('工程博物馆 · 天井与入口' if red else '阅览中心 · 天井与入口')
