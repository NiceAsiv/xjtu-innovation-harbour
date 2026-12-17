# SPDX-FileCopyrightText: 2026 NiceAsiv
# SPDX-License-Identifier: GPL-3.0-or-later
from college import *
from planting import tree,grove
_sand=[mat("惠园朗园 · 金砂石","CEA476",.59,texture=1.17,bump=.011,wet=True),
       mat("惠园朗园 · 陶板","C59B74",.54,texture=1.04,bump=.009,wet=True)]
_reveal=mat("宿舍 · 遮阳板","443D3B",.46,.37)
_dormglass=mat("宿舍 · 楼梯间蓝玻","1F455B",.143,.56)
_paver=mat("宿舍 · 屋面分格","BFB3A3",.7,texture=.71,wet=True)


def _garden_residence(w,d,h,fl,j):
    """B/C façades and compartmented planted roofs, visible in the 00:46 aerial."""
    b=Batch()
    stonework=_sand[j]
    hz=h/fl
    # Keep exactly the old sequence of pane choices, including the two ends.
    panes=[[[pane(.79) for i in range(fl)] for u in range(max(2,round(W/3.72)))] for W in (w,d,w,d)]
    b.box(stonework,0,0,.086,w,d,h-.086)
    b.box(ash,0,0,.077,w+.2,d+.2,.58)
    b.box(cap(_paver),0,0,h,w+.12,d+.12,.084)
    for s in (-1,1):
        b.box(stonework,0,s*(d*.5-.08),h,w,.28,.96)
        b.box(cap(ash),0,s*(d*.5-.08),h+.96,w+.09,.35,.104)
        b.box(stonework,s*(w*.5-.11),0,h,.27,d-.49,.96)
        b.box(cap(ash),s*(w*.5-.11),0,h+.96,.353,d-.57,.092)
    # Long blocks show seven narrow rooftop stairs distributed over three bays.
    count=7 if w>77 else 5 if w>54 else 4
    stair=grid(count,w-1.14)
    interval=(w-1.14)/count
    for i,x in enumerate(stair):
        b.box(stonework,x,0,h,2.76,d*.84,3.87)
        b.box(slate,x,0,h+3.87,2.94,d*.85,.15)
        b.box(cap(_paver),x,0,h+4.02,2.72,d*.834,.081)
        for s in (-1,1):
            b.box(_reveal,x,s*d*.421,h+1.18,1.6,.117,1.91)
            b.box(_dormglass,x,s*(d*.421+.065),h+1.27,1.43,.031,1.72)
            b.box(ash,x,s*(d*.421+.09),h+2.47,1.43,.04,.067)
        if i==count-1:continue
        mid=x+interval*.5
        width=interval-3.38
        b.box(ash,mid,0,h+.08,width,d-4.13,.18)
        b.box(turf,mid,0,h+.26,width-.39,d-4.52,.07)
        for t in (-1,1):
            b.pole(cream,mid+t*1.27,t*1.81,h+.32,.123,1.12,n=6)
            b.pole(cap(white),mid+t*1.27,t*1.81,h+1.44,.158,.104,n=6)
            b.box(cap(_paver),mid,t*(d*.5-1.06),h+.09,width+.44,1.35,.071)
            for m in grid(5,width):
                b.box(ash,mid+m,t*(d*.5-1.06),h+.164,.048,1.34,.018)
        if i%2==1:
            b.box(slate,mid-1.8,2.27,h+.33,2.39,2.63,.57)
            b.box(cap(ash),mid-1.8,2.27,h+.9,2.51,2.78,.167)
            for t in (-1,1):b.pole(dark,mid-1.8+t*.54,2.27,h+1.07,.48,.089,n=10)
    # Recessed gallery side, blue stair glazing and dark louvred equipment screens.
    for k in range(4):
        W,D=(w,d) if k%2==0 else (d,w)
        a=k*pi/2;C=round(cos(a));S=round(sin(a))
        def part(mat,x,y,z,u,v,H):
            b.box(mat,x*C+y*S,x*S-y*C,z,u,v,H,a)
        def surface(mat,x,y,z,width,H):
            b.poly(mat,[((x+t)*C+y*S,(x+t)*S-y*C,z+q) for t,q in
                        ((-width*.5,0),(width*.5,0),(width*.5,H),(-width*.5,H))])
        end=D*.5
        cols=panes[k]
        step=W/len(cols)
        for u,x in enumerate(grid(len(cols),W)):
            balcony=k==2 and (u%8 in (2,3,4) and u<len(cols)-2)
            blue=(k==2 and u%8 in (1,5)) or (k==0 and u%7==2)
            if blue:
                part(stonework,x,end+.17,.14,step*.89,.51,h+.81)
                part(_reveal,x,end+.44,.71,2.11,.11,h-1.04)
            if balcony:part(_reveal,x,end+.042,.31,step-.006,.097,h-.38)
            for i,glass in enumerate(cols[u]):
                z=i*hz
                if balcony:
                    surface(glass,x,end+.11,z+.23,step-.36,hz-.47)
                    part(stonework,x,end+.579,z+.11,step,1.206,.39)
                    part(slate,x,end+1.151,z+1.37,step,.079,.075)
                    for v in grid(10,step):
                        surface(slate,x+v,end+1.151,z+.49,.056,.91)
                elif blue:
                    surface(_dormglass if glass in glasses else glass,x,end+.503,z+.38,1.924,hz-.47)
                    surface(slate,x,end+.52,z+.38,.066,hz-.47)
                    surface(slate,x,end+.52,z+1.62,1.93,.071)
                else:
                    width=2.06 if k%2==0 else 1.16
                    surface(_reveal,x,end+.038,z+.75,width+.18,1.79)
                    surface(glass,x,end+.059,z+.84,width,1.61)
                    surface(slate,x,end+.076,z+.84,.071,1.61)
            if k==0 and u%4==0 and u<len(cols)-1:
                m=x+step*.5
                part(_reveal,m,end+.22,.5,1.064,.62,h-.64)
                for i in range(fl):
                    part(stonework,m,end+.27,hz*i+.31,1.21,.67,.49)
                    for t in range(5):
                        surface(slate,m,end+.547,hz*i+1.03+t*.361,1.04,.123)
            elif not balcony:
                part(stonework,x+step*.43,end+.12,.09,.21,.33,h-.1)
    return b.mesh("学生公寓 · 惠园朗园")


def residence(w,d,h,fl,j):
    b=Batch()
    c=[peach,pale,brick,brick2][j%4]
    b.box(c,0,0,.12,w,d,h)
    b.box(stone,0,0,.09,w+.12,d+.12,h*.09)
    b.box(stone,0,0,h*.84,w+.28,d+.28,h*.16)
    b.box(cap(ivory),0,0,h,w+.42,d+.42,.45)
    b.box(cap(ash),0,0,h+.45,w-.83,d-.84,.23)
    for x in grid(max(1,round(w/24)),w):
        b.box(cream,x,0,h+.51,7,d*.7,2.46)
        b.box(cap(stone),x,0,h+2.97,7.4,d*.74,.31)
    for a in range(4):
        W,D=(w,d) if a%2==0 else (d,w)
        C=round(cos(a*pi/2));S=round(sin(a*pi/2))
        pitch=3.72 if fl<14 else 4.29
        for u,x in enumerate(grid(max(2,round(W/pitch)),W)):
            o=x*C+S*(D/2+.21);v=x*S-C*(D/2+.21)
            for i in range(fl):
                H=h/fl
                b.poly(pane(.79),[(o+t*C,v+t*S,(i+.21+q)*H) for t,q in [(-1.02,0),(1.02,0),(1.02,.56),(-1.02,.56)]])
            if u%3==0:
                b.box(cream if j%2==0 else brick2,o+1.49*C,v+1.49*S,.33,.59,.6,h*.91,a*pi/2)
            if u%5==2:
                b.box(ash,o+.28*S,v-.28*C,.15,2.52,.71,h+.2,a*pi/2)
                for i in range(fl):
                    b.box(dark,o+.71*S,v-.71*C,(i+.19)*(h/fl),1.84,.14,1.96,a*pi/2)
    return b.mesh("学生公寓" if fl<13 else "学镇住宅")
_tower_red=[mat("梧桐西舍 · 砖红 "+c,c,.59,texture=.61,bump=.008)
            for c in ('AA4D42','9A4239','AE564D')]
_tower_pale=mat('梧桐西舍 · 米白石材','E0D9C8',.59,texture=.62)
_tower_trim=mat('梧桐西舍 · 暗红转角','82392F',.61,texture=.96)

def _wutong(w,d,h,fl,j):
    # Preserve the placement and pane random sequence of the original site.
    # Single 29 m towers and joined 47–67 m façades share the vertical order.
    b=Batch();body=_tower_red[(j-1)%3];pale=_tower_pale
    H=h/fl;cores=2 if w>42 else 1
    b.box(body,0,0,.063,w-.2,d-.16,h-.07)
    b.box(pale,0,0,.07,w+.11,d+.13,3*H)
    b.box(ash,0,0,.083,w+.21,d+.22,.54)
    b.box(pale,0,0,h-3*H,w+.38,d+.41,3*H+.39)
    for z in (3*H,h-3*H-.2,h-.42):
        b.box(ivory,0,0,z,w+.63,d+.69,.27)
    b.box(cap(topstone),0,0,h+.39,w-.54,d-.58,.11)
    for s in (-1,1):
        b.box(cap(pale),0,s*(d*.5-.17),h+.392,w,.48,.88)
        b.box(cap(pale),s*(w*.5-.17),0,h+.39,.48,d-.86,.88)
    for dx in grid(cores,w):
        b.box(pale,dx,1.1,h+.49,7.65,6.26,2.61)
        b.box(cap(ivory),dx,1.1,h+3.1,8.08,6.61,.31)
        for u in grid(3,6.4,dx):
            b.box(ash,u,-3.23,h+.5,1.55,1.4,1.07)
            b.pole(cap(slate),u,-3.23,h+1.57,.495,.128,n=8)
    for a in range(4):
        W,D=(w,d) if a%2==0 else (d,w)
        C=round(cos(a*pi/2));S=round(sin(a*pi/2))
        def part(m,x,y,z,width,depth,height):
            b.box(m,x*C+y*S,x*S-y*C,z,width,depth,height,a*pi/2)
        def rect(m,x,y,z,width,height):
            b.poly(m,[((x+i)*C+y*S,(x+i)*S-y*C,z+t) for i,t in
                   [(-width/2,0),(width/2,0),(width/2,height),(-width/2,height)]])
        n=max(2,round(W/4.29));end=D*.5
        for u,x in enumerate(grid(n,W)):
            core=(a%2==0 and any(abs(x-x0)<=W/n*.51 for x0 in grid(cores,W)))
            if core:
                part(body,x,end+.65,.16,3.97,1.78,h+.22)
                for z in (.16,h-2.97*H):
                    part(pale,x,end+.75,z,4.22,1.83,H*3.03)
                for f in (3,6,9,12,15):
                    part(ivory,x,end+.94,f*H-.08,4.61,1.76,.47)
                part(cap(pale),x,end+.61,h+.36,4.68,2.47,1.34)
            else:
                if a%2==0 and u in (0,n-1):
                    part(_tower_trim,x,end+.035,3*H,3.33,.4,h-6*H)
                    part(ivory,x,end+.19,h-3*H,3.82,.87,.48)
                if u%3==1 and a%2==0:
                    part(pale,x+1.41,end+.29,h-2.91*H,.31,.72,2.91*H)
            for i in range(fl):
                m=pane(.79)
                z=(i+.21)*H
                y=end+(1.694 if core else .28)
                ww=.96 if core else 1.17 if a%2 else 1.79
                rect(dark,x,y,z,ww+.16,H*.623)
                rect(m,x,y+.021,z+.084,ww,H*.554)
                if not core:rect(slate,x,y+.038,z+.085,.064,H*.554)
        if a%2==0:
            for x in grid(cores,w):
                part(glasses[0],x,end+1.74,.147,4.74,.44,H*.996)
                part(cap(pale),x,end+1.56,H+.12,6.82,3.45,.56)
                for s in (-1,1):part(pale,x+s*2.97,end+2.83,.12,.39,.43,H)
    return b.mesh('梧桐西舍 · 住宅')


def apartments(ways):
    layer('08  A / B / C 区与学镇公寓')
    for k,t,n,p in ways:
        if k!='building' or t!='residential' or len(p)>8:continue
        x=sum(x for x,y in p[:-1])/(len(p)-1);y=sum(y for x,y in p[:-1])/(len(p)-1)
        if not (-320<x<1180 and -900<y<420): continue
        if -305<x<-32 and -740<y<-550:continue  # Full A1–A10 footprints in south_extra.
        edges=[(hypot(a[0]-c[0],a[1]-c[1]),atan2(a[1]-c[1],a[0]-c[0])) for a,c in zip(p,p[1:])]
        w,angle=max(edges)
        local=x<325
        if local:
            me=_garden_residence(w,min(edges)[0]+2.5,31.84,11,random.choice([0,1]))
        else:
            model=_wutong if y<0 else residence
            me=model(w,16.1,random.choice([43,48,54]),15,random.choice([1,2,3]))
        repeat(me,x,y,0,angle)
        if local and abs(y)>230:
            for m in grid(max(2,int(w/10)),w):
                tree(x+m*cos(angle)-10*sin(angle),y+m*sin(angle)+10*cos(angle),s=.89,variant=-1)
    # OSM outlines of 朗清苑 / 惠风苑. north_extra adds only exterior detail.
    for x,y,w,d in [(184.82,182.77,52.86,34.10),(-186.75,177.88,51.00,35.11)]:
        block(x,y,w,d,16.7,3,False,0,'white',False)
    b=Batch()
    # 19–21 have distinct footprints and elevated links over the two streets.
    from northeast_fix import build as medical_district
    medical_district()
    # Keep the original lighting sequence for 18 and the remaining districts.
    # The old facade_strip cache consumed one pane sample per 3.7 m bay/floor
    # on the first occurrence of these unique widths.
    def previous_windows(widths):
        for length in widths:
            for _ in range(5*max(3,round(length/3.7))):pane()
    previous_windows((90,59,109,114))
    for x,y,w,d in [(477,-5,110,108)]:
        a=.242;C=cos(a);S=sin(a)
        for s in [-1,1]:
            u=(d-23)*.5*s
            block(x-S*u,y+C*u,w,23,23.7,5,False,a,'white',False)
            v=(w-20)*s*.5
            block(x+C*v,y+S*v,d-46,20,23.7,5,False,a+pi/2,'white',False)
        b.plane(pave,x,y,.112,w+6,d+7,a)
        b.plane(turf,x,y,.117,w-45,d-57,a)
    previous_windows((103,71,96,66))
    # The northwestern plots already have the three-wing office blocks below.
    # Flight 00:22: the opposite frontage is a planted park and low work sites.
    for x,y,z in [(-408,25,33),(841,-55,69),(917,-81,76),(893,21,49),(793,-111,39),(830,-171,23),(850,-286,37)]:
        b.box(glasses[1],x,y,.1,55,40,z)
        b.box(cap(white),x,y,z,56,41,1.18)
        b.box(museum,x,y,z+1,23,11,4)
        for i in range(1,round(z/4.1)):b.box(slate,x,y,i*4.1,55.9,40.9,.41)
        for i in grid(12,55,x):
            b.box(white,i,y,0,.58,40.63,z+.51)
        b.plane(pave,x,y,.08,82,64)
    # Rotate the outlying buildings to the local secondary street grid.
    for j in range(4):
        for k in range(4):
            X=-447-147*j-28*k;Y=285+28*j-147*k
            if Y>310 or X<-942:continue
            H=r(17,34)
            for t in [-1,1]:
                x=X+12*t;y=Y+32*t
                b.box(choice(glasses),x,y,0,80,25,H,-.19)
                b.box(cap(white),x,y,H,81,26,1.12,-.19)
                b.box(cap(ash),x,y,H+1.1,44,12,2.1,-.19)
                for i in range(1,int(H/4)):b.box(museum,x,y,i*4,80.71,25.91,.79,-.19)
            b.box(museum,X-29,Y+5,0,17,55,H*.67,-.19)
            for u in grid(11,101):tree(X+u,Y-60-u*.19,s=1.04,variant=-1)
    for x,y,w in [(-531,-383,90),(-501,-282,86),(-679,-253,72),(-783,-191,86),(-367,-492,58)]:
        b.box(ash,x,y,.08,w,52,13,-.19)
        b.box(cap(white),x,y,13,w+1,53,.76,-.19)
        for i in range(5):
            b.box(cap(pv),x-29+14*i,y+5.6-2.68*i,13.81,9,30,.31,-.19)
        grove(x,y+41,w,12,25,1.0)
    b.done('实验组团 · 科创街区')
def sports():
    layer("09  创新港体育中心 · 体育场与球场")
    b=Batch()
    # The separate central grounds, their loop and courts are built by north.py.
    b.plane(track,350,-453,.1,42,59)
    b.plane(pitch,350,-453,.134,35,60)
    for s in [-1,1]:
        disc(b,track,350,-453+29.5*s,.114,.01,21,0 if s>0 else pi,pi)
        disc(b,pitch,350,-453+29.5*s,.135,.01,17.5,0 if s>0 else pi,pi)
        b.plane(paint,350+s*15,-453,.147,.21,56)
        b.plane(paint,350,-453+s*28,.147,30,.21)
    disc(b,paint,350,-453,.15,5,5.2)
    b.plane(paint,350,-453,.15,30,.17)
    # West Wutong Road's surveyed courts are now in courtyard_courts.build_courts.
    b.done('中心运动场及网球场')
    _athletics(b)
    grove(340,-284,44,68,38)


def _athletics(b):
    from stadium_fix import build_stadium
    build_stadium(b)


def horizon():
    layer('10  城市远景与田野')
    b=Batch()
    from district import district
    district()
    layer('10  城市远景与田野')
    # Farmland follows the strip between the viaduct and the expressway.
    for x in grid(32,2224,-60):
        y0=-534-.586*(x+535) if x<125 else -966+.31*(x-191)
        if x<-582:y0=-616
        if 125<=x<445:y0=-965
        y0=min(y0,-612)
        for j in range(4):
            yy=y0-191*j-85
            b.plane(cap(choice([grass,plant,leaves[1],leaves[3],leaves[2]])),x,yy,-.063,63,172,.015)
        for k in grid(5,64):tree(x+k,y0-8,.03,1.26,-1)
    for rad,m in [(2650,back),(3140,haze)]:
        def point(j):
            a=tau*j/330
            H=66+39*sin(5*a)+15*cos(17*a)+25*cos(9*a)+r(-10,10)
            if rad>3000:H+=52
            return (cos(a)*rad,sin(a)*rad,H)
        top=[point(j) for j in range(330)]
        for a,c in zip(top,top[1:]+top[:1]):
            b.poly(m,[(a[0],a[1],-4),a,c,(c[0],c[1],-4)])
    b.done('关中远景 · 示意')
def outskirts(ways):
    apartments(ways);sports();horizon()
