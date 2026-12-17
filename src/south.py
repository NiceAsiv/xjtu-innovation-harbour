# SPDX-FileCopyrightText: 2026 NiceAsiv
# SPDX-License-Identifier: GPL-3.0-or-later
"""The southern approach and the Milan campus studios.
Local metres, P5 station in its own rotated frame, with two running lines.
The OSM alignments used here come from src/osm.json (ODbL, see README).
"""
from hall import *
from planting import tree

def subtle(m):
    # Pale mineral coatings and standing-seam roofs keep a much finer contrast
    # than the dark stone and ground textures in the common material palette.
    for n in m.node_tree.nodes:
        if n.type=='VALTORGB':
            for e,f in zip(n.color_ramp.elements,(.904,1.023)):
                e.color=tuple(v*f for v in m.diffuse_color[:3])+(1.,)
    return m

# Wind sail square. The monument and the four piers are different stone assemblies.
def promenade():
    layer('21  风帆广场 · 思源碑 / 风帆铜浮雕')
    b=Batch()
    granite=mat('校碑 · 暖灰花岗岩','C9BBA4',.57,texture=3.8,bump=.012,wet=True)
    spar=mat('风帆 · 阳极铜','AA734B',.5,.53,texture=.78)
    lightstone=mat('风帆 · 分段洞石','C6A282',.66,texture=.65,bump=.009)
    lightstone2=mat('风帆 · 洞石亮面','CCAC8D',.66,texture=.75,bump=.009)
    relief=mat('风帆 · 铸铜浮雕','714534',.52,.39,texture=1.1,bump=.02)
    recess=mat('风帆 · 旧铜底','432924',.65,.42,texture=.6)
    Y=-777
    b.pole(ash,0,Y,.144,12.75,.234,n=112)
    b.pole(cap(granite),0,Y,.378,12.72,.114,n=112)
    b.pole(turf,0,Y,.49,12.42,.20,n=112)
    for w,d,z,t,m in [(26.64,4.92,.61,.18,ash),(26.54,4.76,.79,.09,granite),(26.16,4.45,.88,.034,water)]:
        b.box(m,0,Y,z,w,d,t)
    for s in (-1,1):
        # Sloping cuts in the ends of the two inscription slabs.
        def plaque(m,x1,x2,depth,z,h,slant=0):
            p=[(x*s,Y+v,Z) for Z,a in ((z,slant),(z+h,0.)) for x,v in
               [(x1+a,-depth),(x2,-depth),(x2,depth),(x1+a,depth)]]
            b.geom(m,p,CF if s>0 else [t[::-1] for t in CF])
        plaque(ash,5.98,12.56,.65,.908,.118,.048)
        plaque(granite,4.594,12.46,.533,1.023,1.209,1.45)
        plaque(cream,4.59,12.48,.563,2.224,.196)
        plaque(cap(stone),4.57,12.56,.63,2.415,.102)
        b.box(ash,12.222*s,Y-.54,1.045,.133,.063,1.22)
        b.box(cream,12.226*s,Y-.59,1.05,.065,.061,1.18)
        b.box(bronze,8.53*s,Y-.549,2.212,7.67,.038,.022)
        b.box(ash,8.98*s,Y-.573,1.012,6.65,.062,.057)
        b.line(cream,(4.65*s,Y-.57,2.237),(6.11*s,Y-.57,1.022),.085)
        for x in [4.18,6.1,10.25]:
            b.pole(slate,x*s,Y-3.28,.66,.147,.188,.113,n=12)
            b.pole(bulb,x*s,Y-3.28,.841,.085,.022,n=12)
        for j in range(18):
            def chain(i):
                t=i/18
                return (s*(1.29+3.38*t),Y,2.607-.64*sin(pi*t))
            b.line(recess,chain(j),chain(j+1),.051)
    for z,w,d,h,j,k,m in [(.91,6.4,3.6,.155,6.93,3.72,ash),(1.065,6.93,3.72,.13,6.2,3.25,cream),
                         (1.195,4.75,2.9,.12,4.98,3.02,ash),(1.315,4.98,3.02,.12,4.61,2.72,granite),
                         (1.435,2.51,2.18,.34,2.5,2.17,ash),(1.775,3.65,1.95,.24,3.47,1.87,cream),
                         (2.015,3.21,1.65,.667,3.21,1.65,granite),(2.68,3.39,1.73,.08,3.39,1.73,stone)]:
        frustum(b,m,0,Y,z,w,d,h,j,k)
    b.box(cream,0,Y-.912,1.59,1.32,1.18,.382)
    b.box(cream,0,Y-.849,2.09,2.953,.074,.50)
    # Segmented, slightly concave taper, decorative struts and fractional bronze panels.
    for j,x in enumerate((-22.1,-7.55,7.55,22.1)):
        y=-752 if abs(x)<10 else -747.4
        h=14.76 if abs(x)<10 else 13.53
        b.box(granite,x,y,.16,3.63,3.79,.318)
        def W(t):return 2.78+.996*t+2.58*t*t
        def D(t):return 2.49+1.82*t
        for i in range(9):
            u=i/9;v=(i+1)/9
            frustum(b,lightstone if (i+j)%3 else lightstone2,x,y,.468+u*h,W(u),D(u),h/9-.019,W(v),D(v))
            frustum(b,ash,x,y,.445+u*h,W(u)-.092,D(u)-.052,.027,W(u)-.084,D(u)-.054)
        b.box(cap(granite),x,y,h+.469,6.33,4.31,.092)
        b.box(spar,x,y-.061,h-.16,.33,.58,4.19)
        b.box(spar,x,y-2.15,h-.361,.31,.411,.95)
        for i in range(4):
            z=h+1.045+.43*i
            for s in (-1,1):
                w=2.54-.312*i
                p=[(s*u+x,Y1,z+Z) for u,Z,Y1 in ((.18,0,y-.17),(w,0,y-.17),(w-.28,.36,y-.17),(.18,.36,y-.17),
                      (.18,0,y+.17),(w,0,y+.17),(w-.28,.36,y+.17),(.18,.36,y+.17))]
                b.geom(spar,p,CF)
                b.line(cap(bronze),(x+.12*s,y,z+.36),(x+s*(w-.19),y,z+.36),.061,.46)
        for s in (-1,1):
            for dx in [1.32,1.72,2.08]:b.line(spar,(x+s*1.18,y,h+.499),(x+s*dx,y,h+1.11),.024)
            Y1=y+2.04*s
            b.box(granite,x,y+s*1.624,.471,1.855,.865,h*.775)
            b.box(recess,x,Y1,1.35,1.82,.08,h*.629)
            for a in (-1,1):
                b.box(spar,x+.884*a,Y1+.095*s,1.24,.082,.135,h*.64)
            for xx in grid(16,1.77,x):
                for z in [.494,1.35+h*.629]:b.box(spar,xx,Y1+.045*s,z,.058,.125,.824)
            # Vary disk, scroll and rib forms across the four reliefs.
            for k in range(5):
                z=1.542+k*h*.121
                x1=x+.307*sin(3*k+j)
                Y2=Y1+.145*s
                if (k+j)%3:
                    for R,M in [(.424,relief),(.341,spar),(.296,recess),(.25,bronze)]:
                        disc(b,M,x1,Y2+s*(.429-R)*.296,z+.714,.003,R,n=19,vertical=True)
                    b.line(relief,(x1,Y2,z+.069),(x1,Y2,z+.331),.138)
                    b.line(relief,(x1,Y2,z+1.115),(x1,Y2,z+1.564),.111)
                else:
                    b.box(relief,x1,Y2,z+.284,.992,.145,.867)
                    for k1 in range(4):b.box(spar,x1,Y2+s*.089,z+.352+k1*.225,.82,.08,.069)
                x2=x+(-.62 if x1>x else .62)
                b.line(relief,(x2,Y2,z),(x2,Y2,z+1.584),.126)
                for h1 in grid(4,1.32,z+.711):b.line(bronze,(x2-.127,Y2,h1),(x2+.12,Y2,h1+.143),.082)
        for s in (-1,1):
            b.pole(slate,x+1.28*s,y-2.18,.213,.132,.15)
            b.pole(light,x+1.28*s,y-2.18,.363,.092,.044)
    # Guard booths and low retractable grid barriers along the north side of the entrance.
    for s in (-1,1):
        b.box(cream,s*26.554,-740,.176,4.54,6.16,3.07)
        b.box(glasses[1],s*26.554,-740,1.286,4.63,6.23,1.665)
        b.box(cap(slate),s*26.554,-740,3.245,5.594,7.34,.265)
        for t in grid(4,4.35,s*26.55):
            b.box(dark,t,-743.136,1.235,.093,.11,1.79)
        for xx in [6.32,19.12]:
            for z in (.321,1.12):b.box(slate,s*xx,-735.59,z,8,.082,.078)
            for i in grid(14,8,xx*s):
                b.line(slate,(i-.278,-735.59,.32),(i+.278,-735.59,1.107),.032)
                b.line(slate,(i+.278,-735.59,.32),(i-.278,-735.59,1.107),.032)
            for q in (-1,1):b.box(slate,s*xx+q*3.94,-735.59,.212,.15,.22,1.14)
    b.done('风帆 · 铜雕和栅门')

SX,SY,A=-202.,-706.91,-.533
def station_point(u,v,z=0):
    return (SX+u*cos(A)-v*sin(A),SY+u*sin(A)+v*cos(A),z)

def station_walk():
    layer('22a  创新港站 · 落客区 / 慢行道')
    from planting import trees
    from arbor import broadleaf
    # The distant shelterbelts are laid out in the main site grid. Replant any
    # trees encroaching onto the station and entrance paths behind the carriageway.
    species=set(trees)
    for ob in scene.objects:
        if ob.type!='MESH' or ob.data not in species or ob.location.z>1:continue
        x,y,z=ob.location
        u=(x-SX)*cos(A)+(y-SY)*sin(A)
        v=-(x-SX)*sin(A)+(y-SY)*cos(A)
        if (-92<u<98 and -31<v<16) or (-45<u<-33 and 16<v<41) or (98<u<216 and -13<v<10):
            ob.location=station_point(u,-42.8-8.6*cos(u*3.4+v*.63),.02)
        elif -309<x<-260 and -260<y<-239:
            ob.location.x-=53
            ob.location.y+=16
    b=Batch()
    paver=mat('站前 · 青灰条石','87898A',.56,texture=1.323,wet=True)
    sand=mat('站前 · 盲道','C69A5D',.69,texture=1.52,wet=True)
    b.plane(cap(pave),0,-18.61,.139,148,15.22)
    b.plane(paver,0,-25.92,.151,148,.633)
    b.plane(paver,0,-17.627,.152,148,.338)
    b.plane(sand,0,-16.741,.154,148,.427)
    b.plane(ash,0,-23.544,.149,148,.106)
    b.plane(tarmac,0,-30.13,.112,174,7.404)
    for t in grid(18,172.8):
        b.plane(paint,t,-30.13,.116,4.77,.139)
    for t in grid(49,147.98):
        b.plane(tile,t,-18.616,.153,.06,15.214)
    for s in (-1,1):
        b.plane(paint,0,-30.13+s*3.317,.115,174,.123)
        for t in grid(7,6.78,s*55.73):
            b.plane(paint,t,-30.13,.122,.58,7.31)
        for t in grid(8,6.62,s*55.73):
            b.pole(dark,t,-25.94,.16,.083,.88,.064,n=7)
            b.pole(ivory,t,-25.94,.79,.09,.061,n=7)
        # Sheltered waiting area and benches near each exit.
        x=s*45.55
        for q in (-1,1):
            b.box(slate,x+q*4.28,-24.14,.155,.135,.135,2.779)
            b.box(slate,x+q*2.23,-24.14,.155,.147,.722,.377)
        b.box(bronze,x,-24.14,.553,6.322,.818,.172)
        b.box(glasses[2],x,-23.571,.352,8.61,.071,2.548)
        b.box(cap(museum),x,-24.421,2.858,9.626,2.436,.196)
        b.box(light,x,-25.56,2.822,9.231,.071,.057)
        for x in [12.7*s,34*s,64.7*s]:
            b.pole(slate,x,-25.52,.15,.087,4.261,.053)
            b.box(dark,x,-25.683,4.461,.351,.865,.091)
            b.box(bulb,x,-25.861,4.416,.262,.421,.067)
    for x,w in [(-67,11.53),(-27.09,18.816),(0,19.76),(27.09,18.816),(67,11.53)]:
        b.box(ash,x,-20.176,.136,w,3.299,.369)
        b.box(cap(cream),x,-20.176,.503,w+.146,3.442,.094)
        b.box(turf,x,-20.176,.598,w-.323,2.897,.093)
        for i in grid(round(w/.98),w-.87,x):
            for q in (-1,1):
                p=r(.196,.267)
                repeat(broadleaf(4 if q==1 else 8),*station_point(i,-20.176+.65*q,.354),r(0,tau),(p,p,p*.521))
    # A compact portal, direction signs and the stair cores visible between columns.
    for s in (-1,1):
        x=55.8*s
        b.box(museum,x,-12.93,.148,8.33,.241,3.122)
        b.box(glasses[1],x,-13.123,.193,7.861,.155,2.904)
        b.box(cap(white),x,-13.99,3.321,8.82,3.239,.218)
        b.box(slate,x,-15.454,2.994,8.719,.151,.454)
        for q in (-1,1):
            b.box(white,x+4.274*q,-15.075,.176,.232,.23,3.175)
        for pole in grid(7,7.813,x):b.box(museum,pole,-13.233,.23,.069,.103,2.867)
    b.done('站前广场 · 下客区与连廊铺装',(SX,SY,0),A)

def viaduct():
    layer('22  创新港站 · 地铁五号线 / 高架桥')
    b=Batch()
    panel=mat('吸音墙 · 珐琅铝','BBD0D4',.43,.25)
    steel=mat('路轨 · 不锈钢','6F7374',.31,.69)
    # Surveyed rail centrelines fan out around the central platform.
    line=[(-1472,-2,6.41),(-792,-365,6.89),(-400,-587,7.24)]
    station_span=len(line)+1
    line += [(*station_point(u,0)[:2],7.24) for u in [-86,-65,65,88]]
    line += [(-65,-785,5.99),(-25,-807,4.66),(76,-862.6,2.43),(146,-890.6,2.39),(192,-901.2,2.39),(233,-907,2.39),
        (301,-910,2.39),(370,-903,2.39),(434,-888,2.39),(509,-860,2.39),(574,-824,2.39),(623,-786,2.39),(674,-742,2.39),
        (778,-627,2.39),(888,-506,2.39),(965.5,-423.1,5.6),(1062,-318.9,5.6),(1163,-204,2.39),(1412,70,2.39),(2260,1004,2.39)]
    # Nonuniform cubic interpolation keeps the large-radius curves smooth in silhouette.
    lengths=[0]
    for p,q in zip(line,line[1:]):lengths.append(lengths[-1]+hypot(q[0]-p[0],q[1]-p[1]))
    points=[]
    for i,(p,q) in enumerate(zip(line,line[1:])):
        im=max(0,i-1);ip=min(i+2,len(line)-1)
        n=max(1,round((lengths[i+1]-lengths[i])/(5.3 if -450<p[0]<700 or 880<p[0]<1080 else 29)))
        for j in range(n):
            t=j/n
            out=[]
            for k in range(3):
                dt=lengths[i+1]-lengths[i]
                m=(q[k]-line[im][k])*dt/(lengths[i+1]-lengths[im])
                g=(line[ip][k]-p[k])*dt/(lengths[ip]-lengths[i])
                out.append(p[k]+(q[k]-p[k])*t*t*(3-2*t)+t*(1-t)*((1-t)*m-t*g))
            if p[0]==965.5:
                out=[p[k]+(q[k]-p[k])*t for k in range(3)]
            elif p[0] in (888,1062):
                out[2]=p[2]+(q[2]-p[2])*t*t*(3-2*t)
            points.append((*out,i==station_span))
    points.append((*line[-1],False))
    def frame(i):
        pa=points[max(i-1,0)]; pb=points[min(i+1,len(points)-1)]
        a=atan2(pb[1]-pa[1],pb[0]-pa[0])
        x,y,g,inside=points[i]
        return lambda t,z:(x-sin(a)*t,y+cos(a)*t,z)
    dist=pier=0
    for i,(p,q) in enumerate(zip(points,points[1:])):
        x,y,g,inside=p
        u,v,h,_=q
        c=frame(i);d=frame(i+1)
        step=hypot(u-x,v-y)
        near=-392<x<355
        a=atan2(v-y,u-x)
        w=g+2.82;w2=h+2.82
        def strip(m,t,k,z,l,bottom=None):
            b.poly(m,[c(t-l*.5,z),d(k-l*.5,z),d(k+l*.5,z),c(t+l*.5,z)])
            if bottom is not None:
                for s in (-.5,.5):
                    b.poly(m,[c(t+l*s,bottom),d(k+l*s,bottom),d(k+l*s,z),c(t+l*s,z)])
        if not inside:
            b.poly(ash,[c(-w,9.25),c(w,9.25),d(w2,9.25),d(-w2,9.25)])
            b.poly(topstone,[c(-w,10.917),d(-w2,10.917),d(w2,10.917),c(w,10.917)])
            for s in (-1,1):
                b.poly(white,[c(s*w,9.25),d(s*w2,9.25),d(s*w2,10.917),c(s*w,10.917)])
                strip(cream,s*(w-.3),s*(w2-.3),11.78,.48,10.91)
                strip(slate,s*(w-.297),s*(w2-.297),11.875,.49,11.78)
                b.line(slate,c(s*(w-.255),12.51),d(s*(w2-.255),12.51),.061)
                b.line(slate,c(s*(w-.255),11.862),c(s*(w-.255),12.562),.071)
                if s>0 and not (965.5<=x<1062):
                    for z,t,m in [(11.87,12.75,panel),(12.75,13.89,glasses[3]),(13.89,14.76,panel)]:
                        b.poly(m,[c(w-.3,z),d(w2-.3,z),d(w2-.3,t),c(w-.3,t)])
                    for z in (12.75,13.89,14.76):b.line(white,c(w-.3,z),d(w2-.3,z),.074)
                    n=round(step/2.66) if near else 1
                    for r1 in grid(max(n,1),1,.5):
                        xx,yy,_=Vector(c(w-.3,11.78)).lerp(Vector(d(w2-.3,11.78)),r1)
                        b.box(white,xx,yy,11.78,.116,.22,3.014,a)
            if dist>=pier:
                pier+=27
                b.box(cream,x,y,.064,2.282,3.64,7.216,a)
                b.box(ash,x,y,8.613,2.85,2*w-1, .637,a)
                for s in (-1,1):b.line(cream,c(1.08*s,6.79),c(s*(w-1.3),8.812),1.061,2.2)
                b.box(cream,x,y,6.9,2.276,4.32,2.03,a)
                for s in (-1,1):
                    xx,yy,_=c(s*(w-.96),10.9)
                    b.pole(slate,xx,yy,10.9,.08,6.393,.055)
                    b.line(dark,c(s*(w-.96),16.815),c(s*(g-.51),16.815),.074)
                    b.line(dark,c(s*(w-.96),15.38),c(s*g,16.73),.067)
                    b.line(steel,c(s*g,16.115),c(s*g,16.84),.043)
            dist+=step
        for s in (-1,1):
            b.line(dark,c(s*g,16.178),d(s*h,16.178),.028)
            strip(slate,s*g,s*h,11.06,3.29,10.917)
            if near:
                for f in grid(round(step/.773),1,.5):
                    pt=Vector(c(s*g,11.061)).lerp(Vector(d(s*h,11.061)),f)
                    b.box(ash,*pt,.233,2.33,.124,a)
            for bias in (-.716,.716):
                strip(steel,s*g+bias,s*h+bias,11.32,.125,11.164)
    b.done('五号线 · 双轨桥梁与隔音屏')

def station():
    layer('23  创新港站 · 站厅 / 站台 / 和鸣苑廊桥')
    b=Batch()
    metal=subtle(mat('站房 · 钛锌曲面','9CABB5',.37,.63,texture=.223))
    blue=mat('站房 · 蓝色采光顶','557CA0',.163,.54)
    green=mat('五号线识别带','7DC149',.28,.12,.24)
    lacquer=mat('列车 · 珠光白','F4F4F0',.229,.21)
    b.plane(pave,0,0,.109,143,31)
    b.box(ash,0,0,5.52,128,22.96,.69)
    b.box(white,0,0,9.252,130,23.89,1.665)
    b.box(cap(pave2),0,0,10.918,123,11.01,1.424)
    for x in grid(15,127):
        for y in [-8.78,8.78]:
            b.pole(cream,x,y,.081,.815,5.47,.95,n=12)
            b.box(ivory,x,y,5.097,2.83,3.41,.55)
            b.pole(slate,x,y,6.155,.393,3.2)
    # Glazed concourse, split sides of the platform enclosure and screen doors.
    for s in (-1,1):
        b.box(metal,0,11.48*s,5.47,128,.282,.912)
        b.box(museum,0,11.945*s,9.26,129,.254,1.744)
        b.box(white,0,11.995*s,10.861,128.903,.363,.48)
        b.box(black,0,11.91*s,11.332,124,.188,1.41)
        b.box(white,0,12.047*s,12.664,124,.281,.212)
        for x in grid(46,124.1):
            b.box(glasses[1],x,11.15*s,6.21,2.674,.207,3.041)
            b.box(lit[2] if NIGHT and int(x)%3 else glasses[2],x,11.927*s,12.863,2.654,.111,4.526)
            b.box(white,x+1.34,12.054*s,11.311,.107,.178,6.679)
            b.box(slate,x+1.35,11.285*s,6.087,.13,.19,3.212)
            b.box(glasses[0],x,s*5.36,12.345,2.51,.076,2.051)
            b.box(slate,x+1.33,s*5.36,12.345,.162,.27,2.051)
        b.box(green,0,s*5.36,14.395,122,.124,.187)
        b.box(paint,0,s*4.657,12.357,122,.133,.022)
        b.box(metal,0,11.36*s,15.922,129,1.7,1.12)
        b.box(light,0,s*12.274,16.563,128,.077,.101)
        b.box(light,0,11.674*s,9.49,127,.11,.059)
        b.box(white,0,s*12.181,13.82,126,.249,.158)
        b.box(white,0,s*12.177,15.379,126,.249,.177)
        b.box(white,0,s*12.183,16.203,126,.249,.11)
        b.box(cream,s*43,0,.16,8,16.4,9.16)
        for x in (-32,32):
            b.box(ash,x,s*1.333,12.321,7.6,1.062,.61)
            b.box(cap(white),x,s*1.333,12.93,7.758,1.118,.14)
            b.box(black,x,s*3.26,15.528,4.32,.238,.81)
            b.box(green,x,s*3.39,15.545,4.22,.053,.062)
        b.box(metal,0,s*12.249,9.417,18.41,.274,3.395)
        b.box(green,0,s*12.38,9.437,18.35,.088,.19)
        # Covered egress stairs.
        for q in (-1,1):
            u=s*49;v=q*10.42
            b.box(slate,u,v,.122,18,3.49,.164)
            for j in range(36): b.box(pave2,u+s*(8-j*.361),v,.187,.37,3.365,6.02*(j+1)/36)
            for t in [-1,1]:
                b.line(metal,(u+s*8.2,v+1.72*t,1.25),(u-s*4.5,v+1.72*t,7.17),.194)
                b.line(metal,(u+s*8.2,v+1.72*t,3.64),(u-s*4.5,v+1.72*t,9.43),.173)
            b.line(cap(metal),(u+s*9.05,v,3.64),(u-s*4.6,v,9.45),3.82,.265)
    for j in grid(11,117):
        for y in (-4,4):
            b.pole(white,j,y,12.28,.27,8.644,n=9)
            b.line(white,(j,y,15.68),(j,y*1.95,19.977),.231)
    for t in (-1,1):b.box(light,0,t*3.187,18.597,124,.31,.204)
    # Rolled outer cladding and top-light waffle grid, flared at the east hood.
    def pt(x,t,dz=0):
        return (x,t*(13.15+max(0,x-47)*.205),21.892-4.545*t*t+dz+max(0,x-47)*.044)
    marks=[-66,-59,-54]+[i*3.5 for i in range(-15,15)]+[52.5,58,63,68,73]
    for j,(x,u) in enumerate(zip(marks,marks[1:])):
        for i in range(-12,12):
            a=i/12;d=(i+1)/12
            glass=-51<x<43 and -4<=i<4
            b.poly(cap(blue if glass else metal),[pt(x,a),pt(u,a),pt(u,d),pt(x,d)])
            if glass or x<-52 or x>49 or j%4==0:
                b.line(white if glass else museum,pt(x,a,.045),pt(x,d,.045),.094 if glass else .128)
            if glass or i%2==0:b.line(white if glass else slate,pt(x,a,.041),pt(u,a,.041),.063)
            if j in (0,len(marks)-2):
                e=x if j==0 else u
                b.poly(metal,[pt(e,a),pt(e,d),pt(e,d,-.471),pt(e,a,-.471)])
                b.line(white,pt(e,a,.07),pt(e,d,.07),.162)
        for t in (-1,1):b.line(white,pt(x,t),pt(u,t),.29)
    # Connection to the south face of Heming Yuan, across Siyuan Ring Road.
    # The sloping dining facade runs along v=39.5 and ends at u=-30.1.
    b.box(metal,-39,25.56,5.225,5.76,28.82,1.012)
    b.box(cap(white),-39,25.56,9.412,6.078,28.924,.58)
    for q in [-1,1]:
        b.box(glasses[3],-39+q*2.675,25.56,6.177,.112,28.82,3.273)
        b.box(white,-39+q*2.821,25.56,7.219,.115,28.82,.148)
        for t in grid(14,28.82,25.56):b.box(white,-39+q*2.777,t,6.229,.171,.145,3.264)
        b.pole(white,-39+q*2,35.73,.158,.494,5.11)
    b.done('银翼 · 采光顶和和鸣苑连廊',(SX,SY,0),A)
    # Six-car B train at the platform. Longitudinal car sections share a mesh.
    for i in range(6):
        x=i*19.283-32.22
        b.box(black,x,-7.24,11.353,18.833,2.467,.578)
        b.box(lacquer,x,-7.24,11.916,18.903,2.802,2.983)
        b.box(green,x,-7.24,12.545,18.919,2.817,.329)
        b.box(glasses[0],x,-7.24,12.975,18.947,2.834,1.295)
        b.box(cap(metal),x,-7.24,14.893,18.549,2.65,.284)
        for k in (-1,1):
            b.box(ash,x+4.32*k,-7.24,15.172,4.21,2.192,.422)
            for v in grid(4,17,x):
                b.box(lacquer,v,-7.24+k*1.43,11.98,1.622,.041,2.531)
                for p in (-1,1):b.box(glasses[2],v+p*.371,-7.24+k*1.466,13.059,.56,.051,1.022)
                b.box(green,v,-7.24+k*1.471,12.541,1.62,.021,.326)
    b.box(black,x+9.521,-7.24,12.893,.131,2.729,1.674)
    b.box(green,x+9.577,-7.24,12.418,.136,2.78,.482)
    for s in (-1,1):b.box(bulb,x+9.684,-7.24+.92*s,12.271,.082,.499,.207)
    b.done('五号线 · 站台列车',(SX,SY,0),A)

# Rectified marks on the two faces seen in the southwest photo.
WEST=[(197,787,1),(220,790,1),(222,901,1),(328,698,1),(343,814,1),(346,962,1),
      (338,1086,2),(327,1215,1),(376,518,1),(417,489,1),(424,659,2),(425,798,1),
      (422,950,2),(455,485,1),(456,655,1),(456,808,1),(455,1072,1),(499,419,1),
      (505,578,1),(502,765,1),(514,909,1),(496,1083,1),(539,1199,1),(547,419,1),
      (532,598,1),(545,749,2),(538,923,1),(551,1036,1),(558,600,1),(585,510,1),
      (582,710,1),(580,894,1),(583,1068,1),(578,1221,1)]
SOUTH=[(640,515,1),(641,741,1),(643,876,1),(648,1065,1),(654,1216,1),
       (677,405,1),(664,582,2),(672,726,1),(676,920,1),(677,1054,1),
       (684,1248,1),(727,573,1),(731,768,1),(731,1085,1),(744,636,1),(741,929,2),
       (753,1053,1),(753,1217,1),(796,490,1),(787,644,1),(796,799,2),(790,933,1),
       (798,1105,1),(823,961,1),(834,1225,1),(844,833,1),(881,988,1),(909,1108,2),
       (1013,790,1),(1031,918,1),(1013,1030,1),(1019,1253,2)]

def _milan_tower(b,x0,y0,h,chalk):
    """North and east faces of the same corner tower, not a second high-rise."""
    bronze=mat('米兰 · 墨绿氟碳遮阳板','41584D',.43,.51)
    pane1=mat('米兰 · 深色低辐射玻璃','274448',.151,.595,.036*L,'B2DAE4')
    jade=mat('米兰 · 天窗夹层玻璃','4A909D',.235,.445,.073*L,'92BFC6')
    silver=mat('米兰 · 镀锌格栅龙骨','A7B1B2',.44,.46)
    w,d=28.65,26.504
    Z=h-4.38
    def box(m,u,v,z,W,D,H):
        b.box(m,x0+u,y0+v,z,W,D,H)
    # Four recessed studio levels, double-height aluminium louvres, open top.
    box(chalk,2.096,d-.239,.27,4.192,.478,h-.27)
    box(chalk,w-.245,1.943,.27,.49,3.886,h-.27)
    # Leave both street fronts open behind the turnstiles.
    box(ash,w*.5,d*.5,3.588,w-1.49,d-1.48,5.37)
    box(dark,w*.5,d*.5+2.44,.282,w-1.49,d-6.65,3.3)
    box(dark,20.31,2.65,.284,14.74,3.64,3.317)
    for j in range(5):
        z=9.31+(Z-9.31)*j/4
        box(cap(topstone),w*.5,d*.5,z-.32,w-1.54,d-1.56,.32)
    for east in (False,True):
        length,start=(d,3.886) if east else (w,4.192)
        def edge(m,t,off,z,W,D,H):
            if east:box(m,w-off,t,z,D,W,H)
            else:box(m,t,d-off,z,W,D,H)
        end=length-1.64
        center=(start+end)*.5
        size=end-start
        edge(pane1,center,1.64,.31,size,.191,Z-.31)
        edge(dark,center,1.773,.28,size,.21,Z-.273)
        for t in grid(16,size,center):
            edge(dark,t,1.505,9.26,.076,.26,Z-9.26)
        for j in range(4):
            z=9.31+(Z-9.31)*j/4
            edge(bronze,center,1.39,z,size,.29,.5)
            edge(silver,center,1.23,z+.51,size,.21,.064)
            edge(slate,center,1.17,z+4.46,size,.15,.129)
            edge(black,center,1.281,z+2.93,size,.103,.068)
            if GOLD or NIGHT:
                for i,t in enumerate(grid(7,size,center)):
                    if (i+3*j)%4==1:edge(lit[(i+j)%len(lit)],t,1.526,z+.88,size/7-.11,.052,2.55)
        nr=round((length-start)/1.46)
        for i in range(nr+1):
            t=start+(length-start-.085)*i/nr
            edge(bronze,t,.058,9.31,.082,.142,h-9.31)
            edge(silver,t,.737,h-1.116,.108,1.568,.136)
            if i%2==0:
                edge(silver,t,1.383,Z,.134,.176,h-Z-1)
                for j in range(5):
                    edge(ash,t,.767,9.19+(Z-9.31)*j/4,.099,1.37,.114)
        # Blades turn the corner continuously, with a see-through crown.
        for i,z in enumerate(grid(94,h-9.526,(9.31+h)*.5)):
            if Z+.48<z<h-1.22 and i%3:continue
            edge(bronze,(start+length)*.5,-.055,z,length-start,.223,.078)
        edge(slate,center,.92,Z+1.085,size,.083,.098)
        for t in grid(73,size,center):
            edge(slate,t,.92,Z,.033,.033,1.111)
    # White L-shaped roof upstand. A diagonal glazed monitor and circular
    # exhaust are particularly prominent at 00:22–25 in the 4K aerial.
    box(chalk,2.445,d*.5+.38,Z,3.15,d-.784,h-Z)
    box(chalk,w*.5+.38,2.316,Z,w-.785,2.912,h-Z-.055)
    for x,y,W,D in [(2.02,d*.5,3.58,d-.44),(w*.5+2,1.84,w-4.5,3.31)]:
        box(cap(topstone),x,y,h-.041,W,D,.081)
    for i in range(7):
        box(ash,2.022,4.3+i*3.44,h+.043,3.5,.067,.021)
    for i in range(6):
        box(ash,4.47+4.48*i,1.844,h+.043,.067,3.3,.021)
    for i in range(12):
        b.plane(ash,x0+14.45,y0+4.25+1.79*i,Z+.014,20.22,.031)
    for rr,z,m in [(1.69,Z,white),(1.74,Z+3.798,silver),(1.62,Z+3.932,cap(ash))]:
        b.pole(m,x0+13.447,y0+20.193,z,rr,3.8 if z==Z else .136,n=32)
    for x in (6.19,8.15):
        box(museum,x,17.21,Z,1.43,2.55,1.196)
        for y in (16.68,17.74):b.pole(slate,x0+x,y0+y,Z+1.202,.417,.109,n=12)
    def q(t,k):
        return (x0+6.725+17.31*t+1.078*k,y0+5.495+16.322*t-1.142*k,Z+.026+(1-abs(k))*3.021)
    for i in range(21):
        t=i/21;u=(i+1)/21
        for k in (-1,1):
            poly=[q(t,k),q(u,k),q(u,0),q(t,0)]
            b.poly(cap(jade),poly if k==1 else poly[::-1])
            b.line(bronze,q(t,k),q(t,0),.1)
            b.line(slate,q(t,k),q(u,k),.159)
    for t in (0,1):
        b.poly(jade,[q(t,-1),q(t,1),q(t,0)])
        for k in (-1,1):b.line(slate,q(t,k),q(t,0),.131)
    b.line(silver,q(0,0),q(1,0),.168)

def _milan_wings(b,chalk):
    """Low planted galleries, notched east side, sunken north glass arcade."""
    felt=mat('米兰 · 景天绿植','76814B' if not GOLD else '85814D',.86,texture=.67,bump=.057)
    glass=mat('米兰 · 天井落地窗','273B39',.194,.43,.049*L,'DFC091')
    rooflight=mat('米兰 · 乳白天窗','ABC4C8',.274,.21,.21*L,'DBE8D8')
    def slab(m,x1,x2,y1,y2,z,t):
        b.box(m,(x1+x2)/2,(y1+y2)/2,z,x2-x1,y2-y1,t)
    def gallery(x1,x2,y1,y2,top,raised=False):
        # Distinct heights avoid coincident top faces at the stepped edges.
        if raised:
            slab(glass,x1+.37,x2-.371,y1-.13,y2-.573,.234,4.978)
            for x in grid(round((x2-x1)/1.6),x2-x1-.685,(x1+x2)*.5):
                b.box(dark,x,y2-.502,.241,.086,.146,5.011)
            for s in [x1+.311,x2-.311]:
                for y in grid(max(2,round((y2-y1)/1.64)),y2-y1,(y1+y2)/2):
                    b.box(dark,s,y,.234,.122,.109,4.989)
                b.box(slate,s,(y1+y2)*.5,3.033,.126,y2-y1,.096)
            b.box(slate,(x1+x2)/2,y2-.462,3.033,x2-x1-.68,.147,.092)
            slab(chalk,x1,x2,y1,y2,5.201,top-5.201)
            slab(ash,x1,x2,y1,y2,5.146,.052)
        else:
            slab(chalk,x1,x2,y1,y2,.176,top-.176)
            slab(ash,x1-.019,x2+.019,y1-.021,y2+.021,.178,.212)
        slab(cap(topstone),x1-.042,x2+.042,y1-.04,y2+.04,top,.201)
        slab(cap(felt),x1+.441,x2-.44,y1+.436,y2-.432,top+.2,.139)
        for y in (y1+.094,y2-.084):
            slab(cap(museum),x1,x2,y-.112,y+.112,top+.198,.309)
        for x in (x1+.083,x2-.083):
            slab(cap(museum),x-.112,x+.112,y1+.19,y2-.19,top+.2,.312)
    gallery(-277.6,-228.96,-209.61,-151.12,9.341)
    gallery(-253.98,-220.53,-233.24,-209.54,9.288)
    gallery(-229.02,-220.12,-209.45,-187.32,9.322,True)
    gallery(-229.11,-222.9,-187.32,-169.6,9.135,True)
    gallery(-229.08,-219.69,-169.58,-151.29,9.313,True)
    gallery(-276.83,-260.07,-151.31,-143.14,9.288)
    gallery(-260.09,-251.31,-151.13,-137.213,9.265)
    gallery(-251.25,-232.21,-151.14,-142.253,9.112,True)
    gallery(-232.23,-219.65,-151.19,-136.47,9.332,True)
    # Two recessed glass boxes next to the projecting northern bays.
    gallery(-273.58,-260.12,-143.19,-141.43,7.861,True)
    slab(chalk,-238.92,-232.13,-143.07,-142.23,.191,9.026)
    for x,y in [(-262.27,-141.91),(-257.22,-136.79),(-253.47,-136.79),(-235.62,-141.79)]:
        b.box(white,x,y,.214,1.19,.566,.942)
        b.box(ash,x,y+.34,.304,.777,.116,.721)
        for k in range(8):b.box(white,x,y+.406,.349+.085*k,.722,.056,.024)
        b.line(cream,(x+.54,y,.328),(x+.54,y-.663,.328),.075)
    for j in range(3):
        slab(cap(tile),-232.43,-220.9,-137.35,-135.85-j*.329,.137+j*.053,.057)
    for x in [-229.98,-228.77]:
        b.box(bronze,x,-136.923,1.26,.041,.102,.719)
    for x in (-230.686,-228.057,-229.371):
        b.box(slate,x,-136.884,.29,.072,.132,2.791)
    for s in (-1,1):
        b.box(white,-237.43+s*2.23,-142.044,.227,.437,.46,4.996)
    # Full-height west screen wraps a continuous gallery with one tall door.
    x=-282.44
    for a,c,z in [(-209.63,-160.6,.223),(-156.6,-135.04,.223),(-160.6,-156.6,5.932)]:
        b.box(chalk,x,(a+c)*.5,z,.399,c-a,10.197-z)
        b.box(ash,x-.206,(a+c)*.5,z,.076,c-a,.38 if z<1 else .098)
    b.box(cap(slate),x,-172.276,10.197,.434,74.552,.111)
    slab(cap(tile),-282.485,-277.57,-209.51,-135.03,.142,.107)
    for y in (-160.47,-156.74):
        b.box(chalk,-280.12,y,.237,4.86,.268,5.761)
    b.box(ash,-279.998,-158.61,5.872,5.03,4.011,.196)
    for t in grid(4,3.69,-158.6):
        b.box(glass,-277.693,t,.251,.162,.862,5.412)
        b.box(dark,-277.81,t+.438,.234,.12,.069,5.547)
    # East-facing glass slots in the long covered west passage.
    for y in (-198.38,-181.79,-170.57,-151.24):
        b.box(glass,-277.651,y,.24,.131,6.422,4.347)
        for v in grid(6,6.422,y):b.box(dark,-277.784,v,.263,.107,.091,4.379)
    for y in grid(10,58.1,-180.24):
        b.box(slate,-282.136,y,.221,.176,.178,8.927)
        b.box(ash,-279.78,y,8.928,4.963,.232,.235)
    # The south wall is blank apart from the narrow doorway and high coping.
    slab(chalk,-254.06,-219.09,-236.022,-235.52,.232,9.805)
    slab(cap(slate),-254.08,-219.07,-236.046,-235.478,10.038,.108)
    slab(ash,-253.98,-219.115,-236.093,-235.709,.23,.235)
    b.box(dark,-222.2,-236.102,.255,1.226,.142,2.329)
    # Offset milk-glass rooflights, plant rails, grouped vents and air handlers.
    for x,y,w,d in [(-269,-194,4.52,17.8),(-254,-195,4.41,12),(-242,-190,4.21,14.2),
                    (-265,-173,4.32,14.3),(-250,-172,4.82,15.5),(-238,-163.35,4.26,14.41),
                    (-265,-157,4.62,8.23),(-244,-218.22,4.27,13.051)]:
        b.box(slate,x,y,9.579,w,d,.4)
        b.box(cap(rooflight),x,y,9.974,w-.55,d-.526,.173)
        for v in grid(round(d/1.54),d-.52,y):
            b.box(white,x,v,10.144,w-.54,.102,.059)
        for s in (-1,1):b.box(museum,x+s*(w/2-.127),y,9.951,.232,d,.262)
    for x,y,d in [(-273,-186.8,16),(-260,-177,18.01),(-248,-194.12,15.2),(-233,-190.5,14.7),
                  (-258,-158,10),(-232.4,-165,16.3),(-235.1,-219,15.34),(-225,-222.5,10.1)]:
        b.box(cap(white),x,y,9.658,.87,d,.592)
        b.box(museum,x+.854,y,9.682,.726,d,.093)
        for v in grid(5,d,y):b.box(ash,x+.883,v,9.782,.66,.095,.058)
    for x,y in [(-231,-181),(-252.6,-163),(-268.1,-207.19),(-233.22,-145.48),(-243.22,-201.58)]:
        for i in range(2):
            u=x-1.877*i
            b.box(white,u,y,9.569,1.758,1.44,1.03)
            b.pole(slate,u,y,10.601,.586,.104,n=16)
            for v in grid(8,.983,y):b.box(museum,u,v,10.709,.703,.037,.04)

def milan():
    layer('24  米兰楼 · 设计学院')
    b=Batch()
    chalk=subtle(mat('米兰 · 氟碳抹灰','F4F1E8',.801,texture=3.51,bump=.002))
    plaster=mat('米兰 · 内窗石膏','D5CDC0',.678,texture=4.12)
    louvre=mat('米兰 · 遮阳翅片','48504F',.47,.483)
    x0,y0,h=-282.64,-236.03,36.6
    def corner(side,marks,length):
        # Real recesses, tessellated flat wall with a separate glass plane at each reveal.
        def P(t,z,d=0):
            return (x0+t,y0+d,z) if side else (x0+d,y0+t,z)
        def loop(points):
            return [Vector((u,z,0)) for u,z in points]
        entrance=12.34 if side else 5.216
        ext=loop([(0,3.44),(entrance,3.44),(entrance,.27),(length,.27),(length,h),(0,h)])
        loops=[ext]
        for i,(x,y,big) in enumerate(marks):
            q=abs(x-613)/(468 if side else 458)
            t=length*q/(.675+.325*q)
            z=.267+(h-.267)*(1424-19*q-y)/(1150-370*q)
            w=(1.28 if big==2 else .695)*r(.84,1.029)
            angle=r(-.45,.38) if big==1 else .051
            if x in (220,222,505,578,744):angle=.754
            R=cos(angle);S=sin(angle)
            points=[(t+w*(a*R-c*S),z+w*(a*S+c*R)) for a,c in ((-.503,-.51),(-.561,.618),(.551,.524),(.427,-.517))]
            loops.append(loop(points))
            backface=[(t+(u-t)*.868,z+(v-z)*.874) for u,v in points]
            for k in range(4):
                a=points[k];c=points[k-1];u=backface[k];v=backface[k-1]
                b.poly(plaster,[P(*a),P(*c),P(*v,.447),P(*u,.447)])
                b.line(louvre,P(*u,.439),P(*v,.439),.058)
            b.poly(pane(.62),[P(*a,.452) for a in backface])
        verts=[P(v.x,v.y) for lp in loops for v in lp]
        faces=tessellate_polygon(loops)
        b.geom(chalk,verts,[f if side else f[::-1] for f in faces])
        # Recessed corner entrance and stainless security gates.
        b.poly(plaster,[P(entrance,.27),P(entrance,3.44),P(entrance,3.44,4.16),P(entrance,.27,4.16)])
        b.poly(glasses[0],[P(0,.27,4.33),P(0,3.44,4.33),P(entrance,3.44,4.33),P(entrance,.27,4.33)])
        b.line(ash,P(entrance,.271),P(length,.271),.116,.107)
        b.line(slate,P(0,h),P(length,h),.084,.123)
    corner(False,WEST,26.504);corner(True,SOUTH,28.65)
    b.box(ash,x0+14.33,y0+13.25,.18,28.66,26.50,.098)
    # Recessed ochre threshold and the charcoal diamond paving in the 00:16 aerial.
    ochre=mat('米兰 · 赭黄入口铺装','CB873A',.63,texture=.81,wet=True)
    apron=mat('米兰 · 深灰铺地','514C48',.71,texture=1.1,wet=True)
    b.box(ochre,x0+5.94,y0+1.756,.217,12.42,4.81,.069)
    b.box(copper,x0+11.523,y0+1.754,.286,1.16,4.54,.006)
    b.box(slate,x0+5.94,y0-.666,.176,12.48,.084,.113)
    b.plane(cap(apron),x0+26.635,y0-2.303,.167,63.23,4.47)
    for i in range(14):
        u=x0-4.655+4.47*i
        for j in (0,1):
            b.strip(tile,(u,y0-4.49+j*4.38),(u+4.47,y0-.11-j*4.38),.17+j*.002,.179)
    b.box(cream,x0+6.22,y0+2.595,3.412,12.39,5.213,.116)
    for x in grid(9,12,x0+6.29):
        b.box(slate,x,y0+4.301,.291,.094,.12,3.154)
        b.box(museum,x,y0+1.146,.28,.214,.96,1.02)
        b.box(dark,x,y0+1.146,1.31,.212,.959,.051)
    for y in grid(4,4.17,y0+2.1):b.box(louvre,x0+4.27,y,.246,.138,.087,3.227)
    # West entry reveal: panelled directory, ceiling spots, black door pulls.
    b.box(chalk,x0+1.349,y0+5.089,.281,2.668,.282,3.135)
    for i in grid(3,1.437,x0+1.318):
        for j in grid(3,1.368,2.01):b.box(bronze,i,y0+4.927,j,.442,.081,.402)
    for t in grid(6,11.481,x0+6.111):
        b.pole(slate,t,y0+1.728,3.376,.131,.044,n=12)
        b.pole(light,t,y0+1.728,3.361,.092,.015,n=12)
    for t in grid(9,12,x0+6.29):
        b.box(lit[1] if NIGHT else red,t,y0+.662,1.109,.159,.024,.066)
        b.box(dark,t,y0+1.147,.345,.26,1.055,.104)
    for s in (-1,1):
        b.box(slate,x0+8.663+s*.104,y0+4.199,1.079,.046,.114,1.161)
    b.box(gold,x0-.035,y0+6.42,1.375,.088,1.17,.742)
    b.box(dark,x0-.035,y0+8.53,.281,.091,1.286,2.381)
    b.box(black,x0+16.13,y0-.038,.263,1.67,.145,2.517)
    b.box(black,x0+20.62,y0-.038,.263,1.09,.145,2.344)
    _milan_tower(b,x0,y0,h,chalk)
    _milan_wings(b,chalk)
    # The former central atrium is now a planted roof. Consume only the
    # former fixed-species tree transforms so downstream buildings keep seeds.
    for _ in range(4*3):random.random()
    # The old placeholder lawn crossed the 7th building's diagonal studio.
    # Separate court gardens are placed by yuanju_fix after the wings exist.
    for _ in range(4*3):random.random()
    # Sidewalk paving, tactile strips, zebra crossing, whitewashed plane tree trunks.
    b.plane(cap(pave),-221.785,-187.933,.133,140.638,110.552)
    b.plane(tile,-220.318,-238.228,.152,138.136,.189)
    for x in grid(44,136,-221.355):b.plane(tile,x,-239.404,.156,.04,6.78)
    for s in grid(11,10.1,-277.02):b.plane(paint,s,-247.799,.174,.547,8.843)
    # The adjacent landscaping module places the west and south street trees.
    for x in grid(13,109.664,-211.604):
        if abs(x+238)<6:continue
        if x < -217 or abs(x+193.95)<4.8:  # Keep the 7th building's entrance clear.
            for _ in range(3):random.random()
            continue
        tree(x,-241.544,.175,.893,7)
        b.box(ash,x,-241.544,.151,2.046,2.119,.198)
        b.box(turf,x,-241.544,.354,1.949,2.039,.153)
    b.done('米兰设计学院 · 转角门廊、采光脊与双层百叶')

def build_south():
    state=random.getstate()
    random.seed(50721)
    promenade();viaduct();station();station_walk();milan()
    from south_extra import housing
    housing()
    from yuanju_fix import connect_yuanju
    connect_yuanju()
    random.setstate(state)
