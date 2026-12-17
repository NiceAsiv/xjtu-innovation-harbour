# SPDX-FileCopyrightText: 2026 NiceAsiv
# SPDX-License-Identifier: GPL-3.0-or-later
"""Surface depot on West Wutong Road. Coordinates are local metres.

The yard, west office and four long strips use the bundled OSM geometries.
The two broad butterfly roofs and lime buses follow the oblique view at
01:13–01:16. Storeys, bays, charger details and boarding area are estimates.
No embedded photographic textures, lettering or external file dependencies.
"""
from materials import *
import geometry

NAME='40  公交调度站 · 西梧桐路'


def _clear_previous():
    # The former block and its five PV tables share a mesh with unrelated
    # buildings. Keep the original hidden, relink a filtered copy in place.
    old=scene.objects.get('实验组团 · 科创街区')
    if old and not old.hide_render:
        mesh=old.data
        mask={v.index for v in mesh.vertices if -410<v.co.x<-324 and -528<v.co.y<-458}
        if len(mask)!=56:
            raise ValueError('Bus depot placeholder changed, recheck the seven old boxes')
        keep=[v.index for v in mesh.vertices if v.index not in mask]
        remap={index:i for i,index in enumerate(keep)}
        b=Batch()
        b.v=[tuple(mesh.vertices[i].co) for i in keep]
        for f in mesh.polygons:
            if f.vertices[0] in mask:continue
            b.f.append(tuple(remap[i] for i in f.vertices))
            m=mesh.materials[f.material_index]
            b.i.append(b.slots.setdefault(m,len(b.slots)))
        copy=old.copy()
        copy.name='实验组团 · 科创街区保留部分'
        copy.data=b.mesh(copy.name)
        old.users_collection[0].objects.link(copy)
        old.hide_render=True
        old.hide_viewport=True
    for ob in scene.objects:
        if ob.type!='MESH' or not ob.data.name.startswith(('林地 ·','行道树 ·','雪松 ·','乔木 ·','冬枝 ·')):continue
        x,y,z=ob.location
        if z<1 and -316<x<-304 and (-568<y<-472 or y<-588 and y>-600):
            ob.hide_render=True
            ob.hide_viewport=True


def _coach(green,window,rim,amber):
    # Forward +X, kerb side -Y. Recessed wheel openings, dark continuous
    # glazing and a bevelled roof avoid a stack of plain cuboids.
    b=Batch()
    def shell(m,z1,z2,X,Y,x,y):
        def ring(w,d,z):
            return [(a,c,z) for a,c in [(-w+.18,-d),(w-.22,-d),(w,-d+.21),(w,d-.21),
                                        (w-.22,d),(-w+.18,d),(-w,d-.18),(-w,-d+.18)]]
        b.geom(m,ring(X,Y,z1)+ring(x,y,z2),prism(8))
    shell(green,.945,1.26,5.215,1.238,5.215,1.238)
    shell(black,1.26,2.776,5.214,1.238,5.137,1.214)
    shell(green,2.776,2.972,5.137,1.214,5.054,1.151)
    shell(cap(ivory),2.972,3.043,5.054,1.151,4.97,1.052)
    b.box(black,0,0,.305,10.03,1.84,.64)
    for a,c in [(-5.179,-3.54),(-2.382,2.34),(3.5,5.176)]:
        b.box(green,(a+c)/2,0,.267,c-a,2.436,.682)
    def axle(m,x,y,z,r,length):
        verts=[(x+r*cos(i*tau/20),v,z+r*sin(i*tau/20)) for v in (y+length*.5,y-length*.5) for i in range(20)]
        b.geom(m,verts,prism(20))
    for side in (-1,1):
        for x in (-2.96,2.92):
            axle(black,x,1.04*side,.494,.494,.317)
            axle(rim,x,1.196*side,.494,.319,.062)
            axle(slate,x,1.228*side,.494,.221,.038)
            axle(rim,x,1.247*side,.494,.097,.045)
            for i in range(8):
                axle(museum,x+.155*cos(i*pi/4),1.248*side,.494+.155*sin(i*pi/4),.021,.025)
            for i in range(10):
                a=i*pi/10;t=a+pi/10
                b.line(black,(x+.552*cos(a),side*1.211,.49+.552*sin(a)),
                       (x+.552*cos(t),side*1.211,.49+.552*sin(t)),.069,.074)
        for x in grid(8,9.72):
            b.box(window,x,1.235*side,1.325,1.163,.024,1.297)
            b.box(black,x,1.25*side,2.371,1.18,.014,.041)
            b.box(rim,x,1.25*side,2.625,1.13,.014,.011)
        b.box(ivory,0,1.245*side,1.087,9.96,.016,.081)
        b.box(plant,0,1.246*side,1.019,9.96,.015,.047)
        for k in (3.6,-3.95,1.86,-1.96):b.box(amber,k,side*1.228,.576,.135,.031,.063)
        # Hinged mirrors, low beams, vertical rear lamps and wipers.
        b.line(black,(4.928,1.17*side,2.586),(5.215,1.488*side,2.575),.045)
        b.box(slate,5.209,1.488*side,2.144,.123,.153,.435)
        b.box(light,5.182,side*.804,.632,.055,.326,.121)
        b.box(red,-5.187,side*.902,.563,.064,.167,.427)
        b.line(slate,(5.241,side*.72,1.178),(5.158,side*.25,1.894),.029)
    for x in (4.237,-.51):
        b.box(black,x,-1.261,.277,1.348,.027,2.427)
        for s in (-1,1):
            b.box(window,x+s*.318,-1.283,.468,.561,.024,2.108)
            b.box(amber,x+s*.091,-1.299,1.087,.026,.019,.546)
        b.box(rim,x,-1.254,.267,1.266,.161,.067)
    b.box(slate,5.193,0,.329,.113,1.961,.183)
    b.box(green,5.22,0,.484,.05,.412,.117)
    b.poly(window,[(5.232,-.976,1.071),(5.232,.976,1.071),(5.15,.948,2.635),(5.15,-.948,2.635)])
    b.box(black,5.183,0,2.344,.041,1.598,.272)
    for x in grid(8,.819):b.box(amber,5.207,x,2.445,.061,.052,.071)
    b.box(window,-5.195,0,1.546,.057,1.981,.892)
    for z in grid(6,.342,1.036):b.box(dark,-5.223,0,z,.035,1.403,.024)
    for x,w in [(-2.677,2.84),(1.459,3.23)]:
        b.box(cap(white),x,0,3.039,w,1.708,.218)
        for u in grid(3,w-.31,x):
            b.pole(slate,u,0,3.254,.305,.03,n=12)
            for yy in grid(7,.541):b.box(museum,u,yy,3.281,.571,.025,.018)
        for y in (-.832,.832):b.box(museum,x,y,3.091,w-.17,.064,.087)
    return b.mesh('公交 · 低地板单车')


def _office(center,a,w,d,levels,wall,frame,window):
    b=Batch()
    h=levels*3.42+.36
    b.box(wall,0,0,.129,w,d,h-.13)
    b.box(ash,0,0,.13,w+.22,d+.21,.456)
    for side in (-1,1):
        y=d*.5*side
        n=round(w/3.35)
        for row in range(levels):
            z=.316+3.42*row
            b.box(frame,0,y,z,w+.17,.238,.155)
            for i,x in enumerate(grid(n,w)):
                door=side<0 and row==0 and i in (n//2,n//2-1)
                win=lit[i%len(lit)] if (NIGHT or GOLD) and (i+row*3)%7==0 else window
                height=2.736 if door else 1.729
                low=z+(.012 if door else .882)
                b.box(frame,x,y+side*.067,low-.087,2.321,.095,height+.158)
                b.box(win,x,y+side*.128,low,2.153,.041,height)
                b.box(frame,x,y+side*.16,low,.064,.064,height)
                b.box(dark,x,y+side*.165,low+height-.414,2.168,.064,.057)
                b.box(cap(white),x,y+side*.172,low-.12,2.42,.292,.095)
                if row and i%3==0:
                    b.box(museum,x,y+side*.24,low-.586,1.06,.406,.461)
                    for j in grid(5,.31):b.box(slate,x,y+side*.458,low-.357+j,.947,.037,.023)
        for u in grid(max(4,round(w/7)),w):
            b.box(white,u,y+side*.077,.271,.157,.18,h-.151)
        for k in grid(max(2,round(d/3.3)),d):
            for j in range(levels):
                b.box(frame,side*(w/2+.02),k,1.12+3.42*j,.166,1.51,1.828)
                b.box(window,side*(w/2+.106),k,1.214+3.42*j,.04,1.345,1.628)
        b.box(white,0,y,h,w+.16,.171,.521)
        b.box(white,side*w/2,0,h,.171,d+.18,.521)
        b.box(cap(frame),0,y,h+.521,w+.247,.248,.081)
        b.box(cap(frame),side*w/2,0,h+.521,.247,d+.243,.081)
    b.box(cap(topstone),0,0,h-.022,w,d,.099)
    for x in grid(4,w*.81):
        b.box(museum,x,0,h+.077,2.578,1.419,.642)
        for u in (-.57,.57):b.pole(dark,x+u,0,h+.72,.469,.086,n=12)
    for j in range(3):b.box(pave,0,-d/2-1.54+j*.15,.114+j*.074,7.38,3.15-.3*j,.076)
    b.box(frame,0,-d/2-1.27,3.257,7.36,2.65,.156)
    b.box(cap(white),0,-d/2-1.29,3.412,7.411,2.709,.071)
    b.box(light,0,-d/2-2.52,3.19,6.836,.056,.069)
    b.done('公交 · '+('北侧站务房' if levels==3 else '西侧调度长楼'),(*center,0),a)

def _shelter(index,center,a,w,d,buses,frame,amber):
    b=Batch()
    half=d/2
    n=(9,10,8)[index]
    # Paired rising wings with central gutter and bifurcating steel piers.
    b.box(ash,0,0,.121,w-.17,1.151,.239)
    b.box(cap(pave),0,0,.353,w-.199,1.057,.079)
    b.box(frame,0,0,4.733,w,.348,.244)
    for side in (-1,1):
        edge=half*side
        for y in (.269,half*.72,half-.06):
            b.box(white,0,y*side,4.773+.121*y,w,.134,.184)
        b.box(white,0,edge,4.819+.121*half,w,.136,.259)
        b.box(light,0,side*(half-.42),4.694+.121*half,w-.74,.103,.043)
        for x in grid(2*n,w):
            dx=w/(4*n)-.008
            corners=[(x-dx,0),(x+dx,0),(x+dx,edge),(x-dx,edge)]
            if side<0:corners.reverse()
            for z,m in [(4.943,museum),(5.02,cap(white))]:
                pts=[(u,v,z+.121*abs(v)) for u,v in corners]
                b.poly(m,pts if z>5 else pts[::-1])
            b.line(white,(x-dx,0,5.031),(x-dx,edge,5.031+.121*half),.052,.07)
    for x in grid(6,w-.98):
        b.box(frame,x,0,.417,.264,.264,4.357)
        b.box(white,x,0,.424,.389,.382,.68)
        for side in (-1,1):
            b.line(white,(x,0,2.948),(x,side*.69*half,4.761+.083*half),.205,.238)
            b.line(white,(x,0,4.739),(x,side*half,4.739+.121*half),.136,.184)
    # Charging pedestals stand on the island. Rear bumpers end before it.
    for x in grid(n,w-.77):
        b.box(white,x,0,.435,.682,.474,1.293)
        for s in (-1,1):
            b.box(dark,x,.253*s,1.171,.478,.055,.383)
            b.box(amber,x,.29*s,1.262,.291,.028,.04)
            for p,q in [((x+.21,.23*s,1.01),(x+.48,.3*s,.621)),
                        ((x+.48,.3*s,.621),(x+.41,.29*s,1.34))]:
                b.line(black,p,q,.041)
    for sign in ([1] if index==2 else [-1,1]):
        for i in range(n+1):
            u=(i/n-.5)*(w-.77)
            b.plane(paint,u,sign*6.46,.151,.092,11.55)
        for i,x in enumerate(grid(n,w-.77)):
            b.box(slate,x,sign*2.196,.135,1.939,.161,.133)
            b.plane(amber,x,sign*2.196,.27,1.683,.168)
            if i not in ((0,2,3,6,7) if sign>0 else (1,2,4,7)) or i==index+2:continue
            y=sign*(6.246+.129*sin(i*2.041+index))
            repeat(buses[(i+index)%len(buses)],center[0]+x*cos(a)-y*sin(a),
                   center[1]+x*sin(a)+y*cos(a),.126,a+sign*pi/2)
    b.done(('公交 · 北排双翼充电棚','公交 · 南排双翼充电棚','公交 · 斜列停靠棚')[index],(*center,0),a)


def _platform(buses,frame,window,amber):
    b=Batch()
    # East kerb, clear of both driveways. +Y departures have their doors to +X.
    b.box(ash,-310.16,-519,.121,4.561,54.8,.247)
    b.box(cap(pave),-310.16,-519,.364,4.531,54.778,.069)
    for y in grid(33,54.72,-519):b.plane(tile,-310.16,y,.439,4.522,.018)
    b.plane(amber,-311.82,-519,.444,.332,54.6)
    for y in grid(98,54.6,-519):b.plane(ash,-311.82,y,.445,.335,.022)
    for y in (-505,-530):
        b.box(frame,-310.021,y,3.515,3.685,15.517,.156)
        b.box(cap(white),-310.021,y,3.663,3.716,15.62,.079)
        b.box(light,-311.741,y,3.421,.078,14.98,.062)
        for x in grid(8,3.48,-310.021):b.box(museum,x,y,3.74,.044,15.46,.046)
        for v in grid(5,14.951,y):
            b.box(frame,-308.967,v,.432,.122,.139,3.106)
            b.line(frame,(-308.967,v,2.426),(-310.707,v,3.496),.089)
        for v in grid(4,11.952,y):
            b.box(window,-308.93,v,.712,.041,2.83,2.482)
            b.box(white,-308.97,v,1.673,.084,2.884,.066)
            b.box(frame,-309.053,v,.634,.26,.258,.364)
            for q in grid(5,2.526,v):
                b.box(bronze,-309.534,q,.862,.489,.457,.096)
                b.box(bronze,-309.333,q,.957,.081,.457,.34)
            b.box(frame,-309.534,v,.785,.371,2.62,.098)
            for u in (-.96,.96):b.box(frame,-309.55,v+u,.43,.133,.119,.363)
        b.box(dark,-310.264,y+6.171,.426,.163,.183,2.178)
        b.box(frame,-310.264,y+6.171,1.962,.139,1.23,.872)
        b.box(white,-310.35,y+6.171,2.046,.04,1.081,.671)
        for i in range(4):b.box((seat,plant,amber,slate)[i],-310.385,y+6.16,2.181+i*.129,.054,.842-i*.059,.054)
        b.plane(paint,-316.102,y,.154,.103,14.39)
        for v in (-7.141,7.141):b.plane(paint,-314.324,y+v,.154,3.53,.087)
        repeat(buses[0 if y==-505 else 1],-314.046,y+.61,.126,pi/2)
    b.done('公交 · 西梧桐路港湾与候车站台')


def _yard(site,frame,amber):
    b=Batch()
    # Upper surface above the site ground; the two short drives stop on the
    # nearside lane. Neither extends across the central road stripe.
    b.poly(tarmac,[(x,y,.126) for x,y in site])
    for p,q in zip(site[1:],site[2:]):
        b.strip(ash,p,q,.051,.306,.272)
        b.strip(cap(plant),p,q,.312,.747,.674)
    for a,d in [(-593,-567),(-551,-546.4),(-491,-487),(-473,-456)]:
        b.box(ash,-308.429,(a+d)/2,.062,1.007,d-a,.29)
        b.box(cap(plant),-308.429,(a+d)/2,.35,.931,d-a,.83)
    for y in (-480,-559):
        b.plane(tarmac,-305.287,y,.131,10.347,12.6)
        for t in grid(12,12,y):b.plane(paint,-306.125,t,.145,2.362,.459)
        b.plane(amber,-310,y,.143,10.153,.117)
        for s in (-1,1):
            for t in (-1,1):
                b.strip(paint,(-309+s*1.59,y+s*2.97),(-309+s*.627,y+s*2.97+t*.71),.152,.174)
            b.plane(paint,-309,y+s*2.97,.151,3.22,.21)
            b.box(frame,-308.649,y+6.468*s,.157,.358,.398,1.174)
            b.box(amber,-308.649,y+6.468*s,1.331,.344,.384,.173)
    for x,y in [(-321,-461),(-323,-491),(-323,-518),(-323,-547),(-318,-578),(-370,-470),(-374,-511),(-381,-547)]:
        b.pole(frame,x,y,.121,.117,7.867,.069,n=10)
        for s in (-1,1):
            b.line(frame,(x,y,7.383),(x+s*1.164,y,8.092),.074)
            b.box(frame,x+s*1.289,y,8.072,.781,.334,.107)
            b.box(bulb,x+s*1.289,y,8.005,.633,.294,.081)
    b.done('公交 · 回车场与两处出入口')


def build():
    from grounds import ways
    saved=random.getstate()
    previous=geometry.group.name
    try:
        site=next(p[:-1] for k,t,n,p in ways if k=='landuse' and n=='创新港公交调度站')
        # Recover long-axis azimuth and dimensions from surveyed corner points.
        def footprint(p):
            center=tuple(sum(t)/4 for t in zip(*p[:-1]))
            edges=[(hypot(u-x,v-y),atan2(v-y,u-x)) for (x,y),(u,v) in zip(p,p[1:])]
            w,a=max(edges)
            return center,(a+pi/2)%pi-pi/2,w,min(edges)[0]
        plots=sorted((footprint(p) for k,t,n,p in ways if k=='building' and len(p)==5
                      and t in ('commercial','transportation') and
                      all(-427<x<-307 and -600<y<-455 for x,y in p)),key=lambda f:-f[0][1])
        assert len(plots)==5
        _clear_previous()
        layer(NAME)
        frame=mat('调度站 · 氟碳钢','576669',.37,.53)
        wall=mat('调度站 · 细砂涂料','DAD8CF',.72,texture=.89,bump=.009)
        window=mat('调度站 · 青灰玻璃','304957',.146,.53,.051 if NIGHT else 0)
        rim=mat('公交 · 银灰轮毂','A2ACAF',.32,.65)
        amber=mat('公交 · 琥珀标记','F5AB36',.451,.051,.221*L)
        buses=[_coach(mat('公交漆面 · '+h,h,.264,.23),window,rim,amber) for h in ('7EBC4C','55A861','92C94B')]
        _yard(site,frame,amber)
        _office(*plots[0],3,wall,frame,window)
        _office(*plots[2],2,wall,frame,window)
        # Main racks flank the KML point. The narrow south strip follows the road bend.
        for j,idx in enumerate((1,3,4)):_shelter(j,*plots[idx],buses,frame,amber)
        _platform(buses,frame,window,amber)
    finally:
        layer(previous)
        random.setstate(saved)
