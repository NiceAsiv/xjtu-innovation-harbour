# SPDX-FileCopyrightText: 2026 NiceAsiv
# SPDX-License-Identifier: GPL-3.0-or-later
"""South residences. A zone follows the open footprints. The two outlying
groups combine the public plan, available footprints and photo references.
Dimensions away from these outlines and floor counts are estimates.
"""
from hall import *
from planting import tree

osm=json.loads((ROOT/'src/osm.json').read_text(encoding='utf8'))['features']
bluegrey=mat('畅园 · 窗间墙','42516C',.44,.22)
inset=mat('畅园 · 釉面陶板','C97443',.57)
kiln=mat('A 区 · 赭色面砖','AA7656',.77,texture=.647,bump=.003)
bay=mat('A 区 · 窗间棕铝板','785345',.55,.16)
buff=mat('A 区 · 屋面压顶','C59D83',.69,texture=.48)
sedum=mat('A 区 · 屋顶佛甲草','5C6737',.93,texture=.9)
zinc=mat('源居楼 · 深冷灰金属幕墙','657074',.52,.194,texture=.79,bump=.0016)
zinc_edge=mat('源居楼 · 折边铝板','485358',.44,.326)

def frame(x,y,a):
    c,s=cos(a),sin(a)
    return lambda u,v:(x+u*c-v*s,y+u*s+v*c)

def rect(f,u,v,w,d):
    return [f(u+dx*w*.5,v+dy*d*.5) for dx,dy in ((-1,-1),(1,-1),(1,1),(-1,1))]

def surface(b,m,p,z):
    v=[(x,y,z) for x,y in p]
    b.geom(m,v,tessellate_polygon([[Vector(t) for t in v]]))

def facade(name,points,h,n,style,cores=()):
    b=Batch()
    p=list(points)
    if p[0]==p[-1]:p.pop()
    if sum(x*v-y*u for (x,y),(u,v) in zip(p,p[1:]+p[:1]))<0:p.reverse()
    surface(b,cap(ash),p,h)
    brown=style=='dorm'
    styleA=style=='A' or brown
    public=style in ('dining','court')
    wall=kiln if brown else brick2 if styleA else stone if public else white
    trim=buff if brown else ivory if styleA else cream if public else white
    if style=='court':wall,trim=zinc,zinc_edge
    step=h/n
    for i,((x,y),(u,v)) in enumerate(zip(p,p[1:]+p[:1])):
        a=atan2(v-y,u-x);L=hypot(u-x,v-y)
        def q(t,d,z):return (x+t*cos(a)+d*sin(a),y+t*sin(a)-d*cos(a),z)
        def panel(m,t,w,z,dz,d):
            b.poly(m,[q(t+t1*w,d,z+z1*dz) for t1,z1 in ((-.5,0),(.5,0),(.5,1),(-.5,1))])
        def box(m,t,w,z,dz,d,off):
            b.box(m,*q(t,off,z),w,d,dz,a)
        panel(wall,L*.5,L,0,h,0)
        box(cap(trim),L*.5,L+.11,h-.11,.68,.47,0)
        box(ash,L*.5,L,.08,.59,.25,0)
        if style=='court':
            # 00:16–19, above the Milan wing. The graphite cladding includes
            # staggered slit pairs, broad framed windows and a dark plinth.
            panel(zinc_edge,L*.5,L,.65,step-.7,.026)
            for k in range(1,n*2):
                panel(zinc_edge,L*.5,L,k*step*.5,.018,.023)
            for t in grid(max(1,round(L/1.36)),L,L*.5):
                panel(zinc_edge,t,.018,.72,h-.79,.029)
            if L<3.2:continue
            cnt=max(1,round(L/6.4))
            for k,t in enumerate(grid(cnt,L,L*.5)):
                # Leave the top wall behind the south-facing name plate clear.
                jambs=[(-.833,.769),(.833,.769)] if (k+i)%3==0 else [(0,2.67)] if (k+i)%3==1 else [(-.11,1.163)]
                for j in range(n):
                    if y<-232 and u>x and j==n-1:continue
                    z=j*step+.53
                    for offset,width in ([(0,min(L/cnt*.76,4.16))] if j==0 else jambs):
                        dz=step-(1.05 if j<n-1 else 1.77)
                        panel(dark,t+offset,width+.146,z-.066,dz+.128,.044)
                        panel(pane(.52),t+offset,width,z,dz,.066)
                        if width>2:panel(slate,t+offset,.096,z,dz,.098)
                        box(zinc_edge,t+offset,width+.178,z-.11,.088,.29,.087)
            continue
        if brown:
            box(kiln,L*.5,L,h-.89,1.26,.399,.024)
            box(ash,L*.5,L,.145,.59,.27,.045)
            if L<12:
                # Narrow double lights on the exposed gables.
                for t in (.404*L,.596*L):
                    for j in range(n):
                        panel(pane(.36),t,.598,step*(j+.244),step*.455,.091)
                continue
        elif styleA:
            panel(cream,L*.5,L,.25,step-.25,.021)
            panel(cream,L*.5,L,h-step*2,step*2-.1,.021)
            for k in (1,n-2,n-1):box(stone,L*.5,L,k*step-.1,.22,.45,.09)
        elif style=='chang':
            panel(bluegrey,L*.5,L,step*3,step,.032)
        if L<2:continue
        cnt=max(1,round(L/(4.05 if public else 3.67)))
        pitch=L/cnt
        for k,t in enumerate(grid(cnt,L,L*.5)):
            span=pitch*(.83 if public else .57 if styleA else .69)
            if k%4==1 and not public and not styleA:
                panel(bluegrey,t,span+.35,.6,h-.82,.048)
            if brown:
                # Staggered vertical reveals between groups of three windows.
                if k%4 in (0,3):
                    panel(bay,t,span+.38,.69,h-1.81,.039)
                if k%4==1:
                    box(kiln,t-pitch*.432,.628,.26,h-.256,.819,.281)
                if k%4==2:
                    box(bay,t+pitch*.42,.25,.22,h-.16,.612,.244)
            elif styleA:
                box(brick2,t-pitch*.448,.874,step,step*(n-3),.593,.194)
            elif public or k%3==0:
                box(trim,t-pitch*.45,.42 if public else .31,.15,h-.22,.55,.135)
            if style=='chang' and k%5==3:
                box(inset,t+pitch*.394,.265,step*3,step*(n-4),.365,.077)
            for j in range(n):
                z=step*(j+.215)
                dz=step*(.677 if public else .566)
                panel(pane(.76),t,span,z,dz,.078)
                if public or styleA:
                    panel(slate,t,.076,z,dz,.115)
                if brown and k%4 in (1,2):
                    box(buff,t,span+.27,z-.105,.123,.424,.147)
                elif style=='A' and 0<j<n-2:
                    panel(cream,t,span+.162,z-.667,.58,.079)
            if public:
                box(cream,t+pitch*.41,.215,.3,h-.57,.58,.088)
        for j in range(1,n):
            z=j*step-.18
            if public:
                box(topstone,L*.5,L+.085,z,.37,.62,.16)
                box(ash,L*.5,L+.065,z+.374,.083,.66,.167)
            elif not styleA:
                panel(white,L*.5,L,z,.33,.13)
    for x,y,a in cores:
        b.box(trim,x,y,h,6.28,4.17,2.35,a)
        b.box(cap(topstone),x,y,h+2.35,6.75,4.51,.295,a)
        b.box(slate,x+2.17*sin(a),y-2.17*cos(a),h+.61,3.2,.269,1.22,a)
        for i in grid(4,1.1,h+1.22):
            b.box(museum,x+2.36*sin(a),y-2.36*cos(a),i,3.26,.13,.079,a)
    obj=b.done(name)
    obj['依据']='OSM 外轮廓，层高估算' if styleA or name=='和鸣苑' else '据校图、照片与地块推定'
    obj['估计层数']=n

def juyuan():
    # 4K aerial at 00:22–00:25, looking north, and the supplied north
    # elevation. The 57 x 88 m site follows way 270. Internal wing depths
    # and the acute angle of the central studio are photo estimates.
    state=random.getstate()
    random.seed(84261)
    try:
        _yuanju_architecture()
    finally:
        random.setstate(state)


def _yuanju_architecture():
    layer('24  源居楼 · 西梧桐路')
    b=Batch()
    base=(-214.5,-235.7,0)
    alabaster=mat('源居楼 · 预制浅灰墙板','C2C0B9',.657,texture=.83,bump=.002)
    seam=mat('源居楼 · 板缝','827F77',.75)
    ochre=mat('源居楼 · 橘色遮阳百叶','DA7229',.374,.277,.041*L,'F39842')
    darkpane=mat('源居楼 · 首层夹胶玻璃','21343B',.109,.448)
    clerestory=mat('源居楼 · 外挑玻璃','87AAA8',.217,.317)
    deck=mat('源居楼 · 屋面地砖','875E54',.705,texture=1.37,wet=True)
    solar=mat('源居楼 · 光伏玻璃','40556E',.204,.43)
    sheen=mat('源居楼 · 中空铝框','A8B0AD',.355,.505)
    def finish(label):
        ob=b.done('源居楼 · '+label,base)
        ob['依据']='校园航拍约 00:22–00:25 与北立面照片，内部尺寸估算'
    def glazing(p,q,z,h,n):
        b.strip(darkpane,p,q,z,.102,h)
        for k in range(n+1):
            t=k/n
            x=p[0]*(1-t)+q[0]*t
            y=p[1]*(1-t)+q[1]*t
            b.box(dark,x,y,z,.10,.171,h)
        for u in (.02,.72,.963):
            b.strip(slate,p,q,z+h*u,.162,.066)
    def face(p,q,rows,skin,pattern=None,colour=(),gate=False):
        # Recessed glass with projecting piers, transoms and staggered screens.
        x,y=p
        a=atan2(q[1]-y,q[0]-x)
        length=hypot(q[0]-x,q[1]-y)
        f=frame(x,y,a)
        step=4.32
        z0=4.6
        top=z0+step*rows
        def part(m,u,w,z,h,th,v=0):
            if w>.001:
                b.box(m,*f(u,v),z,w,th,h,a)
        trim=zinc_edge if skin==zinc else seam
        glazing(f(.06,.17),f(length-.06,.17),.23,z0-.231,round(length/1.46))
        part(ash,length/2,length,.18,.29,.79)
        part(trim,length/2,length,z0-.15,.148,.936)
        part(skin,length/2,length,top,.98,.73)
        part(cap(sheen),length/2,length+.065,top+.981,.084,.861)
        if pattern is None:
            n=max(3,round(length/4.212))
            pitch0=(length-1.34)/n
            pattern=[(.67+pitch0*(i+.5),pitch0*(.27 if i in (0,n-1) else .753)) for i in range(n)]
        edge=0
        for index,(t,w) in enumerate(pattern+[(length,0)]):
            left=t-w/2
            span=left-edge
            u=edge+span*.5
            part(skin,u,span,z0,top-z0,.757)
            for v in grid(round(span/1.37),span,u) if span>.9 else ():
                part(trim,v,.015,z0,top-z0,.028,-.373)
            for k in range(rows*3):
                part(trim,u,span,z0+k*step/3,.018,.026,-.373)
            edge=t+w*.5
            if not w:break
            for k in range(rows):
                z=z0+k*step
                part(trim,t,w,z,step,.114,.21)
                part(sheen,t,w,z,.96,.148,.057)
                part(dark,t,w,z+.962,3.022,.12,.083)
                if gate and index==3 and k==1:
                    # Top of the entrance loggia, seen above the hanging glass roof.
                    part(zinc_edge,t,w,z+.45,.391,.495)
                    part(cap(plant),t,w-.32,z+.854,.516,.712)
                    part(clerestory,t,w,z+1.377,.125,.126,-.276)
                    continue
                panel_count=max(1,round(w/1.39))
                for v in grid(panel_count,w,t):
                    part(pane(.43),v,w/panel_count-.088,z+1.078,2.79,.069,-.018)
                    part(dark,v+w/panel_count*.5-.035,.074,z+.96,2.987,.218,-.103)
                for dz in (.975,3.107,3.873):
                    part(zinc_edge,t,w,z+dz,.097,.214,-.112)
                part(cap(sheen),t,w+.019,z+.841,.086,.541,-.121)
                if (index,k) in colour:
                    # Orange anodised blades are intermittent, never a solid stripe.
                    for v in grid(2 if w>3.1 else 1,w,t):
                        width=min(1.095,w*.567)
                        part(ochre,v,width,z+1,2.853,.153,-.38)
                        part(ochre,v-width*.46,.128,z+1,2.861,.473,-.286)
                    for dz in (1.31,1.809):
                        part(sheen,t,w,z+dz,.045,.059,-.596)
                if k==rows-1:
                    part(sheen,t,w,z+3.964,.355,.209,-.044)
        for v in grid(round(length/1.55),length,length/2):
            part(trim,v,.018,top,.97,.043,-.36)
    def wing(x,y,w,d,a,rows,skin,front=None,rear=None,highlights=(),backlights=(),entry=False):
        f=frame(x,y,a)
        h=4.6+rows*4.32
        b.box(darkpane,x,y,.27,w-.581,d-.577,4.401,a)
        b.box(skin,x,y,4.592,w-.427,d-.428,h-4.592,a)
        b.box(cap(deck),x,y,h-.007,w-.392,d-.395,.096,a)
        corners=rect(f,0,0,w,d)
        for i,p in enumerate(corners):
            face(p,corners[(i+1)%4],rows,skin,front if i==0 else rear if i==2 else None,
                 highlights if i==0 else backlights if i==2 else (),entry and i==0)
        return f,h+.094
    def planter(x,y,z,w,d,a=0):
        b.box(cap(ash),x,y,z,w,d,.233,a)
        b.box(cap(sedum),x,y,z+.229,w-.39,d-.39,.098,a)
        for p in grid(max(1,int(w/2.57)),w-1.03):
            u,v=frame(x,y,a)(p,r(-.204,.204))
            b.pole(cap(choice([plant,leaves[3],leaves[4]])),u,v,z+.322,r(.51,.74),r(.21,.58),.43,n=9)
    def solar_terrace(x,y,z,w,d,a):
        f=frame(x,y,a)
        for u in grid(4,w-1.08):
            for v in (-d*.409,d*.409):
                b.box(sheen,*f(u,v),z,.281,.28,2.547,a)
        b.box(zinc_edge,x,y,z+2.51,w+.22,d+.21,.315,a)
        n=round(w/1.24)
        for u in grid(n,w):
            for v in grid(4,d):
                b.box(cap(solar),*f(u,v),z+2.826,w/n-.043,d/4-.044,.103,a)
    def shaft(x,y,z,h,a=0):
        f=frame(x,y,a)
        b.box(zinc,x,y,z,3.619,2.86,h,a)
        for s in (-1,1):
            b.box(slate,*f(0,1.461*s),z+h-1.627,3.82,.14,1.53,a)
            for v in grid(8,1.394):
                b.box(zinc_edge,*f(0,1.593*s),z+h-.858+v,3.946,.34,.094,a)
            for u in grid(6,2.61):
                b.box(sheen,*f(1.89*s,u),z+.033,.21,.137,h-.25,a)
        b.box(cap(sheen),x,y,z+h,3.863,3.043,.163,a)
    # North wing. From the plaza the door sits roughly one third from the left.
    north=[(6.54,3.66),(10.08,1.03),(13.62,3.51),(18.19,3.61),(22.95,3.64),
           (27.67,3.62),(32.39,3.62),(37.13,3.69),(41.86,3.68),(45.22,1.08),
           (48.6,3.28),(51.85,1.05),(54.65,1.96)]
    _,hn=wing(28.5,77.33,57,21.34,0,3,alabaster,rear=north,backlights=((2,0),(3,0),(7,2),(8,2)))
    for s in (-1,1):
        x=28.5+s*23.411
        b.box(alabaster,x,77.33,hn,8.27,21.42,1.76)
        b.box(cap(ash),x,77.33,hn+1.76,7.71,20.8,.084)
        shaft(x-s*6.96,75.16,hn,4.96)
        planter(x-s*7.5,83.41,hn,4.2,3.11)
    solar_terrace(28.5,76.16,hn,24.28,8.23,0)
    for i in range(5):
        b.box(cap(pave),39.5,88.68,.172+i*.154,9.99,4.22-i*.683,.159)
    glazing((35.19,88.138),(43.81,88.138),.937,3.51,6)
    for x in (37.96,39.5,41.04):
        b.box(sheen,x,88.291,1.567,.064,.128,.862)
    b.box(slate,39.5,88.392,4.188,8.67,.891,.181)
    b.box(light,39.5,88.714,4.133,8.37,.083,.062)
    finish('北翼 · 玻璃门厅、橘色遮阳与屋顶露台')
    # A diagonal studio separates the two courts. It is a distinct, rotated
    # bar with two open roof terraces, a solar pergola and three planted beds.
    a=.518
    f,h=wing(29.67,45.46,43.47,17.56,a,3,alabaster,highlights=((1,0),(2,0),(7,2),(8,2)))
    for s in (-1,1):
        b.box(alabaster,*f(s*18.04,0),h,7.7,17.75,1.92,a)
        b.box(cap(ash),*f(s*18.04,0),h+1.919,7.23,17.32,.124,a)
        b.box(cap(sheen),*f(s*20.98,0),h+2.041,1.24,3.67,.084,a)
    solar_terrace(*f(-.64,3.89),h,25.9,6.49,a)
    shaft(*f(-10.865,-4.58),h,5.48,a)
    for u in (-5.46,1.69,8.86):
        planter(*f(u,-4.71),h,5.58,3.44,a)
        b.box(cap(pv),*f(u,-4.84),h+1.021,2.65,1.03,.244,a)
        for t in (-1,1):b.box(sheen,*f(u+t,-4.84),h,.13,.17,1.089,a)
    finish('斜向工作室 · 空中花园与设备间')
    # Low dark wing facing the south walk. The large opening above the
    # entrance has two stays carrying a glazed canopy from the balcony beam.
    front=[(3.33,1.13),(7.78,3.83),(12.8,3.63),(20.55,8.67),(28.22,3.91),(33,1.08)]
    _,hs=wing(17.97,7.76,35.94,15.52,0,2,zinc,front=front,highlights=((1,0),(2,0)),entry=True)
    wing(7.01,22.36,14.02,13.24,0,2,zinc)
    b.box(zinc,2.86,15.263,hs,5.87,19.08,2.76)
    b.box(cap(ash),2.86,15.263,hs+2.76,5.64,18.87,.187)
    planter(9.98,7.54,hs,6.022,4.719)
    planter(20.55,3.48,hs,8.43,4.27)
    shaft(30.41,8.67,hs,10.75)
    b.box(cap(zinc_edge),20.55,-.229,8.616,9.15,.726,.732)
    b.box(cap(clerestory),20.55,-1.856,4.245,8.94,3.79,.102)
    for t in grid(6,8.83,20.55):b.box(sheen,t,-1.856,4.163,.081,3.842,.082)
    for s in (-1,1):
        x=20.55+s*2.89
        b.line(sheen,(x,-.49,8.718),(x,-3.547,4.27),.079)
        b.box(sheen,20.55+4.46*s,-1.861,4.201,.112,3.84,.169)
    b.box(sheen,20.55,-3.774,4.177,9.04,.128,.156)
    b.box(light,20.55,-3.688,4.128,8.816,.093,.061)
    for i in range(3):
        b.box(cap(pave2),20.55,-1.43,.146+i*.158,10.29,5.576-i*.658,.163)
    glazing((16.29,-.08),(24.81,-.08),.639,3.476,6)
    for x in (18.89,20.55,22.21):
        b.box(sheen,x,-.191,1.222,.064,.121,.954)
    finish('南翼 · 阳台与吊挂玻璃雨棚')
    # East gallery, a wedge, follows the court diagonal on the inside and
    # the site boundary outside. Blue roof panels are clipped to the triangle.
    p,q,r0=(35.96,.31),(56.87,.31),(56.87,40.58)
    for A,B in ((p,q),(q,r0),(r0,p)):
        glazing(A,B,.201,5.135,round(hypot(B[0]-A[0],B[1]-A[1])/1.31))
        b.strip(zinc_edge,A,B,5.138,.528,.424)
        b.strip(cap(sheen),A,B,5.56,.37,.082)
    b.poly(cap(solar),[(x,y,5.47) for x,y in (p,q,r0)])
    for j in range(1,16):
        t=j/16
        x=p[0]+t*(q[0]-p[0])
        b.strip(sheen,(x,.4),(x,.31+t*40.27),5.479,.058,.047)
    for j in range(1,27):
        t=j/27
        y=p[1]+t*(r0[1]-p[1])
        b.strip(sheen,(p[0]+t*20.91,y),(56.8,y),5.485,.047,.032)
    # Wooden raised walk to an orange-framed doorway on the north wing.
    b.box(sheen,2.99,47.77,4.306,2.49,38.52,.259)
    b.box(cap(deck),2.99,47.77,4.561,2.483,38.53,.108)
    for v in grid(5,36.145,47.79):
        b.pole(white,2.99,v,.179,.197,4.185,n=10)
    for s in (-1,1):
        x=2.99+1.19*s
        b.box(sheen,x,47.77,5.68,.082,38.52,.076)
        b.box(slate,x,47.77,5.157,.043,38.52,.049)
        for v in grid(26,38,47.78):b.box(zinc_edge,x,v,4.628,.071,.069,1.109)
        b.box(ochre,2.99+s*1.37,66.058,4.658,.254,.542,3.388)
    b.box(ochre,2.99,66.058,7.906,2.876,.544,.246)
    b.box(darkpane,2.99,66.257,4.644,2.59,.368,3.327)
    b.box(cap(pave),28.49,43.84,.144,57.28,88.32,.041)
    for x,y,w,d in [(12,54.79,11.9,5.6),(25.2,60.18,9.09,4.17),
                     (22.4,20.26,9.61,4.94),(33.5,26.35,4.493,5.26)]:
        planter(x,y,.19,w,d)
        for u in (-.285,.285):
            tree(base[0]+x+u*w,base[1]+y,.532,.572,-1)
    finish('东侧三角光伏廊、庭院与西侧连桥')

def _a1_roof(b,p,h):
    # The long bent wing, 00:10–12. Planted terraces, open white equipment
    # screens, an elevated square cap at the west end and one at the north.
    surface(b,cap(sedum),p,h+.042)
    for x,y,a in [(-43.32,-592,pi/2+.0095),(-42.66,-649,pi/2+.0095),
                  (-60.53,-701,pi/2+.0095),(-71.4,-725.78,0),(-109,-711.39,-.535)]:
        f=frame(x,y,a)
        b.box(ash,x,y,h+.07,15.31,4.08,.115,a)
        for s in [-1,1]:
            b.box(ivory,*f(7.09*s,0),h+.178,1.039,3.63,3.37,a)
            b.box(stone,*f(0,1.631*s),h+3.173,14.23,.392,.433,a)
        for t in grid(5,13.14):
            b.box(museum,*f(t,0),h+.188,1.723,1.359,1.772,a)
            b.box(slate,*f(t,-.73),h+.43,1.211,.118,1.36,a)
            b.box(ivory,*f(t,0),h+3.187,.184,3.267,.292,a)
            b.pole(white,*f(t,1.13),h+.04,.138,2.943,n=6)
    for x,y,a in [(-135.6,-695.45,-.535),(-43.47,-567.31,0)]:
        f=frame(x,y,a)
        b.box(stone,x,y,h-.05,7.27,7.25,4.384,a)
        b.box(ivory,x,y,h+4.329,7.47,7.45,.33,a)
        b.box(cream,x,y,h+4.66,5.899,5.91,2.856,a)
        b.box(cap(ivory),x,y,h+7.513,6.044,6.065,.251,a)
        b.box(cap(ash),x,y,h+7.766,5.29,5.29,.085,a)
        for s in (-1,1):
            b.box(brick2,*f(0,3.693*s),.33,7.23,.751,h-.549,a)
            for t in (-1.53,0,1.53):
                b.box(cream,*f(t,4.107*s),.32,.963,.216,h-.255,a)
                b.box(glasses[0],*f(t,4.245*s),2,.247,.143,h-3,a)

def _dorm_roof(b,f,w,d,h,a):
    # The 2021 aerial shows repeated rectangular lift houses on a flat roof.
    b.plane(cap(sedum),*f(0,0),h+.052,w-1.58,d-1.87,a)
    count=5 if w>60 else 3 if w>40 else 2
    for i in range(count):
        t=(w-8.88)*(i/(count-1)-.5)
        b.box(kiln,*f(t,.709),h+.03,5.91,d*.55,3.585,a)
        b.box(cap(buff),*f(t,.709),h+3.612,6.164,d*.592,.243,a)
        b.box(cap(ash),*f(t,.709),h+3.856,5.569,d*.524,.094,a)
        b.box(bay,*f(t,.575-d*.275),h+.171,2.112,.27,2.396,a)
        b.box(buff,*f(t,.185-d*.275),h+2.537,2.337,1.194,.163,a)
        for s in (-1,1):
            b.box(cream,*f(t+1.044*s,-.241-d*.275),h+.059,.141,.144,2.5,a)
        b.box(museum,*f(t+1.92,-2.653),h+.058,1.252,.967,.867,a)
        b.pole(white,*f(t-1.61,-2.816),h+.05,.112,1.446,n=7)
        if i:
            v=t-(w-8.88)/(count-1)*.5
            b.pole(white,*f(v,-1.24),h+.05,.081,1.331,n=6)
            b.pole(white,*f(v+.85,-1.24),h+.05,.081,1.12,n=6)

def zone_a():
    layer('25  A 区 · 和鸣苑与学生公寓')
    b=Batch()
    for i,j in enumerate([204,207,208,209,210,211,212,213,214,205],1):
        p=osm[j][3][:-1]
        x,y=[sum(v)/len(p) for v in zip(*p)]
        if i==1:
            h=24.89
            facade('A1 · 折线公寓',p,h,8,'A')
            _a1_roof(b,p,h)
            continue
        a=atan2(p[2][1]-p[1][1],p[2][0]-p[1][0])%pi
        w=hypot(p[2][0]-p[1][0],p[2][1]-p[1][1])
        d=hypot(p[1][0]-p[0][0],p[1][1]-p[0][1])
        h=33.13;f=frame(x,y,a)
        facade('A%d · 学生公寓'%i,p,h,11,'dorm')
        _dorm_roof(b,f,w,d,h,a)
        for t in grid(2 if w>55 else 1,w):
            b.box(slate,*f(t,-d*.5-.39),.23,4.47,.42,3.45,a)
            b.box(cap(cream),*f(t,-d*.5-1.1),3.128,5.4,2.68,.325,a)
        if i<10:
            b.plane(cap(pave),*f(0,0),.143,w+3,d+4.9,a)
            for t in grid(round(w/9),w):
                tree(*f(t,9.275),.139,.792,-1)
    facade('和鸣苑',osm[66][3],16.68,3,'dining',[(-220,-636,-.535),(-186,-629,0)])
    f=frame(-238,-639.68,-.536)
    b.box(stone,*f(0,-.574),12.26,17.71,.55,3.97,-.536)
    for t in grid(6,22,-183):
        b.box(cap(pv),t,-622,17.17,3.33,6.38,.19)
    b.done('A 区 · 机房、屋顶绿化、入口与和鸣苑')

def chang():
    layer('26  创新港南区公寓 · 畅园')
    a=-.336;f=frame(-596,-1390,a);b=Batch()
    polygon=osm[359][3]
    surface(b,turf,polygon[:-1],.104)
    for p,q in zip(polygon,polygon[1:]):
        b.strip(tarmac,p,q,.133,6.22)
        b.strip(paint,p,q,.137,.116)
    for u,v,w,d in [(-16,67,289,4),(9,-10,256,6),(30,-96,251,4),(28,32,4,132),
                    (-113,-60,4,47),(164,-18,4,106),(-176,14,45,8)]:
        b.plane(cap(pave),*f(u,v),.162,w,d,a)
    for u,v,w in [(-30,61,213),(-10,-17,183),(8,-92,172),(-28,110,252)]:
        for t in grid(round(w/8),w,u):
            if v==-92 and (-47<t<-14 or 52<t<84):continue
            if v==61 and (-80<t<-56 or -23<t<-3):continue
            tree(*f(t,v),.155,r(.86,1.26),-1)
    # The official plan labels 1–13 and 15–18. Do not fill the number gap.
    for num,u,v,w in [(1,56,90,74),(2,-42,90,68),(16,-14,-115,73),(17,83,-115,73)]:
        p=rect(f,u,v,w,16)
        facade('畅园 %d 栋 · 板式'%num,p,45.45,15,'chang',[(*f(u+t,v),a) for t in [-16,16]])
        b.plane(cap(pave),*f(u,v),.16,w+4,21,a)
    for num,u,v,dx,dy in [(3,-164,90,70,-61),(4,-121,-28,30,40),(15,-92,-100,25,31),(18,155,-47,-31,-36)]:
        p=[f(u+(1 if dx>0 else -1)*i,v+(1 if dy>0 else -1)*j)
           for i,j in [(-8,-8),(abs(dx),-8),(abs(dx),8),(8,8),(8,abs(dy)),(-8,abs(dy))]]
        facade('畅园 %d 栋 · L 形'%num,p,45.45,15,'chang',[(*f(u,v),a)])
    for num,u,v in [(5,-98,16),(6,-70,48),(7,-43,18),(8,-13,48),
                    (9,100,-37),(10,68,-75),(11,0,-39),(12,-31,-80),(13,-67,-39)]:
        p=[]
        for k in range(3):
            phi=(pi/2 if num in (6,8,9,11,13) else -pi/2)+tau*k/3
            g=frame(u,v,phi)
            p.extend(f(*g(x,y)) for x,y in [(16.7,-5.6),(16.7,5.6),(5.6/sqrt(3),5.6)])
        facade('畅园 %d 栋 · Y 形'%num,p,46.53,15,'chang',[(*f(u,v),a)])
    facade('畅欣苑',rect(f,82,33,79,48),16.84,3,'dining',[(*f(73,33),a),(*f(99,39),a)])
    b.plane(cap(pave),*f(82,33),.166,88,57,a)
    b.box(cream,*f(82,8.4),12.12,18,.5,3.87,a)
    g=frame(*f(-184,14),a-pi/2)
    m=a-pi/2
    b.plane(cap(pave),*g(0,0),.175,48,18,m)
    for s in (-1,1):
        b.box(white,*g(14*s,0),.18,3.56,4.51,8.81,m)
        b.box(white,*g(20*s,0),.18,8.58,1.42,3.21,m)
        b.box(glasses[2],*g(10*s,0),.18,4.52,2.92,3.67,m)
        b.box(cap(white),*g(10*s,0),3.85,5,3.62,.327,m)
    b.box(white,*g(0,0),6.83,30.27,2.78,2.12,m)
    b.done('畅园 · 入口、楼间通道和绿地')

def west():
    layer('27  西北三路 · 南区公寓')
    a=-.698;f=frame(-1498,-718,a);b=Batch()
    # Four dormitory polygons in the source data. Short ways are omitted
    # in the project's reduced osm.json, so keep their projected corners.
    known={
        9:[(-1533.2,-632.6),(-1541.2,-641.6),(-1515.2,-664.3),(-1507.2,-655.3)],
        10:[(-1555.9,-672.5),(-1563.9,-681.5),(-1537.9,-704.2),(-1530,-695.2)],
        11:[(-1579.9,-710.8),(-1587.9,-719.9),(-1561.9,-742.6),(-1554,-733.5)],
        12:osm[372][3][:-1]}
    for u,v,w,d in [(-171,-135,164,117),(-2,-140,174,117),(-4,-7,189,154)]:
        b.plane(turf,*f(u,v),.111,w,d,a)
        for s in (-1,1):
            b.plane(tarmac,*f(u,v+s*d*.5),.128,w,6.24,a)
            b.plane(tarmac,*f(u+s*w*.5,v),.131,6.24,d,a)
            for t in grid(round(w/8),w-11):
                tree(*f(u+t,v+s*(d*.5-7.65)),.12,.94,-1)
    centres=[(-210,-112),(-210,-155),(-133,-112),(-133,-155),(-37,-115),(-37,-162),(40,-115),(40,-162),
             (-65,37),(-57,-9),(-50,-54),(23,38),(33,-32)]
    for i,(u,v) in enumerate(centres,1):
        p=known.get(i,rect(f,u,v,57 if i==13 else 48,13.5))
        x,y=[sum(t)/len(p) for t in zip(*p)]
        facade('西北三路公寓 %d 栋'%i,p,32.94,11,'west',[(x,y,a)])
        b.plane(cap(pave),x,y,.147,hypot(p[2][0]-p[1][0],p[2][1]-p[1][1])+5 if i in known else 62,18.6,a)
    b.done('西北三路 · 公寓步道与道路')

def housing():
    juyuan()
    zone_a()
    chang()
    west()
