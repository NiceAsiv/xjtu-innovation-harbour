# SPDX-FileCopyrightText: 2026 NiceAsiv
# SPDX-License-Identifier: GPL-3.0-or-later
"""Three additional entrances. Call build() after the base architecture.
All dimensions below are in the campus frame. Local +Y runs into each building.
"""
import bmesh
import geometry
from materials import *
from hall import _stone_panel


GATE_ANGLE = -.336-pi/2
GATE = (-596-184*cos(-.336)-14*sin(-.336), -1390-184*sin(-.336)+14*cos(-.336))
LIBRARY = (52., -207.5-4.47)
HONGLI = (0., 212.46)

silver = mat('西门 · 拉丝铝','A4B0B9',.31,.59)
graphite = mat('西门 · 深灰铝合金','22282C',.36,.64)
navy = mat('畅园 · 深蓝','193F65',.34,.39)
alabaster = mat('畅园 · 象牙白门廊','E1D4C1',.61,texture=.69,bump=.002)
bay = mat('西门 · 深色隔热玻璃','1C303D',.113,.62)
bay2 = mat('西门 · 高反射窗扇','304B5B',.11,.67)
glint = mat('西门 · 顶灯','DFE6DE',.27,.19,.41+L,'FFF7DD')
stonework = _stone_panel('泓理楼 · 门廊干挂石材','E8DBC7','DFD3C2','A89989')
darkstone = _stone_panel('泓理楼 · 门廊勒脚','C3B8A9','C0B4A1','948573')
rust = mat('阅览中心 · 坡道左侧红褐石','75463B',.49,texture=1.75,bump=.004)




def adjust_parts(name,action):
    """Only touch detached solids in one named base mesh. Ground meshes also
    contain large slabs, so select components, never a spatial vertex crop.
    action returns None to keep, False to remove, or a displacement to apply.
    """
    ob=geometry.group.objects.get(name)
    if not ob or ob.type!='MESH':return
    bm=bmesh.new()
    try:
        bm.from_mesh(ob.data)
        seen=set()
        discard=[]
        moved=0
        for v in bm.verts:
            if v in seen:continue
            group=[v]
            seen.add(v)
            for point in group:
                for e in point.link_edges:
                    other=e.other_vert(point)
                    if other not in seen:
                        seen.add(other)
                        group.append(other)
            if len(group)!=8:continue
            centre=sum((v.co for v in group),Vector((0,0,0)))/8
            effect=action(*centre)
            if effect is False:
                discard.extend(group)
            elif effect is not None:
                for point in group:point.co+=Vector(effect)
                moved+=1
        if discard:bmesh.ops.delete(bm,geom=discard,context='VERTS')
        if moved or discard:
            bm.to_mesh(ob.data)
            ob.data.update()
        print('FRONT',name,'replace',len(discard)//8,'offset',moved,flush=True)
    finally:
        bm.free()


def library():
    # facades._volume(k=2) uses a 5.52 m radius at local +4.47 m; for the
    # west face this moves the entrance south. Keep its actual circular cut.
    layer('20  学术文化区 · 博物馆 / 阅览中心')
    def stair(x,y,z):
        # The old foreground stair enclosure crossed the left of the access
        # ramp. Set only that enclosure and its four treads to the north.
        if 39.25<x<43.88 and -212.64<y<-201.36 and .25<z<4.12:
            return (0,4.73,0)
    adjust_parts('阅览中心 · 天井与入口',stair)
    b=Batch()
    a=-pi/2
    center=1.84
    radius=5.317
    angle=-math.asin((center-.467)/radius)
    disc(b,silver,0,-.169,center,5.328,5.479,angle,pi-2*angle,128,True)
    # The primary frame and glass are behind the metal skin. Clip each
    # individual transom and mullion to the circular glass line.
    for k in range(16):
        u0=-radius+2*radius*k/16
        u1=-radius+2*radius*(k+1)/16
        def top(u):return center+sqrt(max(0,radius**2-u**2))
        poly=[(u0,.617,.461),(u1,.617,.461)]
        poly.extend((u,.617,top(u)) for u in (u1,(u1+u0)*.5,u0))
        b.poly(bay if k%5 else bay2,poly)
    for u in grid(9,11.21,.14):
        if abs(u)>=radius:continue
        h=center+sqrt(radius**2-u**2)
        b.box(graphite,u,.545,.472,.083,.118,h-.535)
    for z in (1.28,2.49,3.22,4.04,4.86,6.12):
        length=2*sqrt(radius**2-(z-center)**2)-.04
        b.box(graphite,0,.523,z,length,.135,.079)
    # Reflected interior arch and recessed ceiling strip lights.
    disc(b,grille,0,.468,2.225,3.797,3.874,-.348,pi+.696,84,True)
    for t in (-1,0,1):
        for j in range(7):
            b.box(glint,t*(1.49-.025*j),.433,6.02-j*.117,1.034-.045*j,.031,.022)
    for s in (-1,1):
        b.box(graphite,s*3.254,.246,.456,.28,.636,3.69)
        b.box(black,s*3.115,.057,.547,.087,.262,3.08)
        # Card readers and gate-control plinths.
        b.box(graphite,s*1.616,-.268,.482,.239,.41,1.06)
        b.box(silver,s*1.616,-.285,1.55,.287,.442,.11)
        b.box(glint,s*1.616,-.511,1.53,.171,.027,.051)
    b.box(graphite,0,.149,3.786,6.795,.72,.49)
    b.box(black,0,.074,3.188,6.423,.514,.612)
    for j,u in enumerate(grid(8,6.17)):
        b.box(bay if j in (1,2,5,6) else glasses[0],u,.249,.48,.739,.108,2.692)
        b.box(graphite,u-.381,.159,.472,.066,.143,2.715)
        if j in (2,3,4,5):
            x=u+.309*(1 if j%2==0 else -1)
            b.box(silver,x,.041,1.18,.034,.067,.986)
    # Ramp aligns to the existing .478 m threshold at the entrance. Its
    # landing clears the original shallow front plinth (top z=.359).
    b.box(cap(pave2),0,-3.27,.358,6.25,6.77,.128)
    b.poly(cap(pave),[(-3.125,-14.11,.158),(3.125,-14.11,.158),
                       (3.125,-6.65,.486),(-3.125,-6.65,.486)])
    for s,m in [(-1,rust),(1,darkstone)]:
        x=3.423*s
        b.box(m,x,-3.306,.159,.602,6.387,1.097)
        b.box(cap(m),x,-3.306,1.247,.631,6.48,.089)
        b.box(silver,x,-3.306,1.594,.087,6.51,.084)
        for y in grid(7,6.61,-3.306):b.pole(silver,x,y,1.31,.034,.301,n=7)
        b.box(m,5.514*s,-6.183,.162,3.65,.574,1.101)
        b.box(cap(m),5.514*s,-6.183,1.261,3.71,.619,.073)
        b.box(silver,5.378*s,-6.183,1.594,3.89,.082,.084)
        for u in grid(4,3.71,5.514):b.pole(silver,u*s,-6.18,1.31,.034,.301,n=7)
    b.done('阅览中心 · 西侧月洞玻璃门与坡道',(*LIBRARY,0),a)


grille=mat('阅览中心 · 内拱镜面不锈钢','4D5B60',.24,.72)


def chang():
    layer('26  创新港南区公寓 · 畅园')
    a=GATE_ANGLE
    def old(x,y,z):
        u=(x-GATE[0])*cos(a)+(y-GATE[1])*sin(a)
        v=(y-GATE[1])*cos(a)-(x-GATE[0])*sin(a)
        if abs(v)<.023 and z>.24 and min(abs(abs(u)-k) for k in (0,10,14,20))<.014:
            return False
    adjust_parts('畅园 · 入口、楼间通道和绿地',old)
    b=Batch()
    def fascia(x):return -1.382-.0185*max(0,abs(x)-6.1)**2
    for i in range(34):
        x0=-17+i
        x1=x0+1
        for z,w,h,m in [(5.876,2.61,.21,bronze),(6.072,2.587,1.472,alabaster),
                        (7.53,2.733,.171,graphite),(7.693,2.724,.087,cap(silver))]:
            verts=[(x,fascia(x)+1.286+t*w*.5,Z) for Z in (z,z+h)
                   for x,t in ((x0,-1),(x1,-1),(x1,1),(x0,1))]
            b.geom(m,verts,CF)
    b.box(glint,0,-1.197,5.831,11.64,.077,.063)
    for s in (-1,1):
        for x in (4.31,5.335):
            b.box(alabaster,s*x,.098,.167,.698,2.458,5.782)
            b.box(darkstone,s*x,.084,.173,.736,2.491,.457)
        # Doorways on either side of a retractable vehicle barrier.
        for j,x in enumerate(grid(7,6.207,8.978)):
            b.box(silver,s*x,-.476,.196,.211,1.603,1.05)
            b.box(navy,s*x,-.47,1.149,.242,1.616,.17)
            b.box(glint,s*x,-1.284,1.147,.131,.04,.107)
            if j!=6:
                b.box(navy,s*(x+.443),-.75,.355,.644,.061,.723)
                b.box(white,s*(x+.443),-.796,.875,.408,.028,.037)
        b.box(cap(pave2),s*8.96,-4.701,.171,6.131,8.514,.035)
        b.box(cap(brick2),s*8.96,-5.34,.207,1.073,7.28,.029)
        b.box(alabaster,s*14.763,-.98,.158,5.774,4.383,5.94)
        b.box(cap(cream),s*14.763,-.983,6.096,5.859,4.497,.106)
        b.box(graphite,s*12.314,-3.187,1.38,.887,.11,1.748)
        b.box(bay2,s*12.314,-3.254,1.435,.749,.073,1.634)
        for u in (13.23,14.11,14.99):
            b.box(graphite,s*u,-3.197,.245,.372,.09,2.992)
            b.box(bay,s*u,-3.253,.335,.276,.053,2.789)
        b.box(bronze,s*15.54,-3.181,.24,.072,.076,5.121)
        b.box(darkstone,s*20.93,-1.01,.157,6.81,.751,.811)
        b.box(cap(plant),s*20.93,-1.01,.951,6.58,.843,.423)
        for u in grid(13,6.87,20.93):
            b.box(graphite,s*u,-.983,1.081,.06,.106,2.343)
        b.box(graphite,s*20.93,-.983,3.31,6.9,.096,.105)
    b.box(grille,3.648,-.461,.213,.662,.682,1.332)
    for i in range(8):
        x=3.178-.231*i
        b.box(slate,x,-.456,.259,.082,.572,1.27)
        b.line(silver,(x,-.761,.369),(x-.231,-.761,1.504),.051)
        b.line(silver,(x,-.768,1.504),(x-.231,-.768,.369),.051)
    b.done('畅园 · 西门弧形门廊与闸机',(*GATE,0),a)

    # Low oval flower island and sago palms just outside the vehicle lanes.
    flower=mat('畅园 · 朱红花带','BC2928',.72)
    for i in range(72):
        p=i*tau/72
        q=(i+1)*tau/72
        def border(t):return (5.087*cos(t),-7.451+1.186*sin(t))
        b.strip(cap(white),border(p),border(q),.169,.166,.24)
        b.poly(turf,[(0,-7.451,.363),(*border(p),.363),(*border(q),.363)])
        for j in range(3):
            r=(.553,.764,.931)[j]
            x=5.06*r*cos(p)
            y=-7.451+1.163*r*sin(p)
            b.pole(plant,x,y,.358,.142,.259,.19,n=5)
            b.pole(cap(flower if (i+j)%4 else gold),x,y,.613,.099,.115,.077,n=5)
    for s in (-1,1):
        x=s*2.96
        b.pole(trunk,x,-7.45,.37,.239,.438,.144,n=8)
        for i in range(18):
            t=tau*i/18
            sec=Vector((-sin(t),cos(t),0))*.107
            root=Vector((x,-7.45,.793))
            mid=root+Vector((.352*cos(t),.352*sin(t),.394))
            tip=root+Vector((.839*cos(t),.839*sin(t),.23+.486*(i%3)/2))
            b.poly(cap(leaves[(i%3)+1]),[root,mid-sec,tip,mid+sec])
    b.done('畅园 · 西门花池与苏铁',(*GATE,0),a)




def hongli():
    layer('04  泓理楼 · Hongli')
    # north.central put the original cap and side piers in the same mesh
    # as both courts. Preserve the entrance steps and existing inner doors.
    def old(x,y,z):
        if abs(x)<7.54 and 212.49<y<216.06 and .94<z<12.84:return False
    adjust_parts('泓理楼 · 拱廊及三庭院',old)
    b=Batch()
    # The south doorway has square returns framing a full-width recessed
    # second-storey window, not a projecting pediment.
    for s in (-1,1):
        b.box(stonework,5.629*s,2.323,.64,4.281,5.21,11.84)
        b.box(darkstone,5.629*s,2.201,.387,4.373,5.076,.785)
        b.box(cream,3.564*s,1.052,1.024,.212,2.598,8.61)
        b.box(silver,5.691*s,-.331,1.123,.094,.099,8.856)
        for z in (2.08,4.94,7.823,9.82):
            b.box(bronze,5.691*s,-.389,z,.126,.04,.092)
    b.box(stonework,0,2.323,9.616,7.03,5.21,2.864)
    b.box(stonework,0,.042,9.161,7.017,.628,.543)
    b.box(cap(ivory),0,-.324,9.605,7.249,.279,.186)
    b.box(cap(cream),0,2.296,12.468,15.888,5.438,.233)
    b.box(cap(ivory),0,2.306,12.699,16.14,5.617,.219)
    b.box(stonework,0,2.52,4.721,7.053,3.316,1.549)
    b.box(cap(ivory),0,2.483,6.235,7.094,3.856,.262)
    b.box(black,0,3.636,6.32,6.992,.239,2.945)
    for j,x in enumerate(grid(6,6.861)):
        b.box(bay2 if j in (1,4) else bay,x,3.495,6.456,1.081,.118,2.72)
        b.box(graphite,x,3.379,7.74,1.112,.154,.076)
    for x in grid(5,6.217):
        b.box(graphite,x,2.641,4.674,.117,2.14,.056)
        b.box(glint,x,2.62,4.635,.076,1.994,.048)
    b.done('泓理楼 · 南门石材门框与内凹玻璃窗',(*HONGLI,0))


def build():
    previous=geometry.group.name
    try:
        library()
        chang()
        hongli()
    finally:
        layer(previous)
