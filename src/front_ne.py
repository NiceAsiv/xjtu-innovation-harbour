# SPDX-FileCopyrightText: 2026 NiceAsiv
# SPDX-License-Identifier: GPL-3.0-or-later
"""19/20 street elevations, local +X to the viewer's right, exterior at -Y.
The site datum and entrance transforms come from the original six-bay meshes.
"""
from materials import *
import geometry
from northeast_fix import A, H, panel, reveal, grille, duct, pipe

# Original mesh name, full wall length and outward orientation.
FRONTS=((19,'19 泓润楼 · 西院',69.5,-pi/2),(20,'20 泓德楼',70.6,pi/2))
MID=2.2
PITCH=6.6
PIERS=[MID+j*PITCH for j in range(-2,3)]
BAYS=grid(6,6*PITCH,MID)
TOP=18.51
SILL=6.02
ISLAND_X=-.25
face=mat('门厅 · 珍珠灰干挂板','DAD9D3',.52,texture=.38,bump=.002)
returnwall=mat('门厅 · 阴面石材','C7C9C8',.56,texture=.44,bump=.003)
gap=mat('门厅 · 灰缝','656769',.74)
frame=mat('门厅 · 隔热钢窗','222C37',.31,.42)
charcoal=mat('门厅 · 深灰铝雨篷','444D56',.37,.49)
glass=mat('门厅 · 蓝灰中空夹层','415462',.092,.70,.056 if NIGHT else 0)
low=mat('门厅 · 低透玻璃','18232C',.139,.49,.035 if NIGHT else 0)
spandrel=mat('门厅 · 镜面层间带','2A3741',.094,.71)
silver=mat('门厅 · 不锈钢拉杆','BDC2C5',.24,.71)


def _tile(b,x,y,z,w,h,n,m,surface=face):
    b.box(surface,x,y+.055,z,w,.11,h)
    for i in range(1,n):
        b.box(gap,x+w*(i/n-.5),y-.004,z,.014,.012,h)
    for j in range(1,m):
        b.box(gap,x,y-.005,z+j*h/m,w,.014,.015)


def _vents(b,left,right,num):
    # Real inset cells with deep reveals, in four bands. No flat black decals.
    ncol=12
    dx=(right-left)/ncol
    b.box(dark,(right+left)/2,.515,.135,right-left,.218,H-.14)
    for row in range(20):
        h=(H-4.87)/20
        z=4.87+h*row
        for j,x in enumerate(grid(ncol,right-left,(right+left)/2)):
            opened=(row%5!=4 and (num==19 or row%10<5 or j%3!=2))
            if opened:
                b.box(face,x,.136,z,dx,.378,h*.405)
                b.box(returnwall,x+.336*dx,.132,z+h*.405,dx*.328,.369,h*.595)
                b.box(grille,x-.164*dx,.355,z+.42*h,dx*.666,.076,.082)
            else:b.box(face,x,.136,z,dx,.378,h)
            b.box(gap,x+.5*dx,-.056,z,.011,.012,h)
        b.box(gap,(left+right)/2,-.057,z,right-left,.018,.014)
    for u in grid(ncol*2,right-left,(right+left)/2):
        b.box(returnwall,u,.146,.171,dx*.28,.392,4.697)


def _wall(b,w,num):
    x0=MID-3*PITCH
    x1=MID+3*PITCH
    la=-w/2
    v0,v1=la+3.6,x0-2.79
    # Short glazed stair return beside the recessed screen.
    b.box(low,la+1.8,.331,.082,3.6,.865,H-.085)
    for u in grid(5,3.52,la+1.8):b.box(frame,u,-.16,.113,.075,.18,H-.12)
    for z in grid(12,H,.5*H):b.box(frame,la+1.8,-.155,z,3.61,.148,.081)
    _vents(b,v0,v1,num)
    for l,r in ((v1,x0),(x1,w/2)):
        centre=(l+r)/2
        b.box(panel,centre,.498,.091,r-l,.985,H-.094)
        _tile(b,centre,-.059,.176,r-l,H-.176,round((r-l)/.713),28)
        b.box(reveal,centre,-.116,.143,r-l,.243,.556)
        b.box(cap(white),centre,-.158,5.837,r-l,.351,.174)
    # Tiled lintel, the soffit and a 4.7 m deep recessed glazed wall.
    b.box(panel,MID,2.397,TOP,39.6,4.8,H-TOP)
    _tile(b,MID,-.059,TOP,39.6,H-TOP,54,7)
    for k in range(55):
        b.box(gap,x0+k*39.6/54,2.346,TOP-.018,.021,4.82,.021)
    for t in (-1,1):
        x=MID+t*(3*PITCH-.48)
        b.box(returnwall,x,2.044,.162,.96,5.52,TOP-.162)
        _tile(b,x,-.734,.237,.94,TOP-.237,2,19)
        for v in grid(7,5.33,2.04):
            b.box(gap,x-.48*t,v,.218,.015,.015,TOP-.217)
        for z in grid(18,17.75,9.3):
            b.box(gap,x-.48*t,2.044,z,.015,5.51,.015)
    # Narrow horizontal dark louvres, seen above both parapets.
    b.box(grille,0,.052,H-.169,w,.523,.235)
    run=w-5.7
    for z in grid(7,1.085,H+.553):b.box(grille,-.42,.22,z,run,.163,.062)
    for u in grid(round(run/3.04),run,-.42):
        b.box(frame,u,.22,H,.091,.164,1.18)
        b.line(grille,(u,.241,H+1.075),(u,1.26,H+.081),.061)
    for y in (1.37,2.18):b.box(pipe,0,y,H+.147,w,.118,.107)


def _door(b,x):
    b.box(low,x,3.96,.496,6.598,.19,5.512)
    for u in grid(6,5.88,x):
        b.box(frame,u-.47,3.756,.499,.076,.196,5.51)
        b.box(glass,u,3.843,3.35,.883,.033,1.157)
        b.box(frame,u,3.799,.502,.914,.142,.171)
        b.box(silver,u,3.788,1.537,.869,.018,.051)
    b.box(frame,x,3.793,3.201,6.42,.192,.154)
    b.box(black,x,3.775,4.51,6.424,.294,.178)
    b.box(light,x,3.557,4.519,4.19,.142,.044)
    for s in (-1,1):
        for k in (0,1):
            u=x+s*(.148+1.664*k)
            b.pole(silver,u,3.572,1.409,.032,1.052,n=9)
            for h in (1.5,2.37):b.box(silver,u,3.699,h,.061,.268,.066)


def _hood(b,x):
    # Folded aluminium fascia. Small radii at each exposed end catch the sky.
    def tray(m,z,h,w,offset):
        r=.269
        pts=[]
        for s in (-1,1):
            for j in range(7):
                a=-pi+(s+1)*pi/4+j*pi/12
                pts.append((x+s*(w*.5-r)+r*cos(a),-3.115+offset+r*sin(a)))
        pts.extend([(x+w*.5,3.824),(x-w*.5,3.824)])
        b.geom(m,[(u,v,zz) for zz in (z,z+h) for u,v in pts],prism(len(pts)))
    tray(charcoal,4.623,.899,4.973,0)
    tray(black,5.518,.043,4.94,.01)
    tray(charcoal,5.561,.423,4.973,0)
    tray(cap(slate),5.984,.067,5.015,-.016)
    for u in grid(4,4.717,x):b.box(dark,u,.183,4.601,.026,6.91,.033)
    for v in (-2.517,2.846):b.box(light,x,v,4.562,3.817,.118,.051)


def _glazing(b):
    b.box(dark,MID,4.91,SILL,39.57,.179,TOP-SILL)
    heights=[6.02,7.214,8.229,9.116,10.026,12.58,13.51,14.43,15.352,17.78,18.5]
    for bay,x in enumerate(BAYS):
        _door(b,x)
        _hood(b,x)
        for j,(z,end) in enumerate(zip(heights,heights[1:])):
            b.box(frame,x,4.612,z,6.6,.218,.097)
            for i,u in enumerate(grid(5,PITCH,x)):
                m=spandrel if j in (1,5,9) else glass
                if (NIGHT or GOLD) and j in (4,8) and (i+3*bay+j)%7==0:m=lit[(i+j)%5]
                b.box(m,u,4.753,z+.046,1.301,.051,end-z-.064)
        for u in grid(4,PITCH*.8,x):
            b.box(frame,u,4.613,SILL,.071,.173,TOP-SILL)
        for s in (-1,1):
            b.box(frame,x+s*2.768,4.547,SILL,.101,.245,TOP-SILL)
            b.box(light,x+s*1.8,4.494,16.73,.363,.086,.045)
        b.box(frame,x,4.269,5.979,PITCH,.923,.178)
        b.box(grille,x,.906,17.929,PITCH,.316,.338)
    for x in PIERS:
        b.box(returnwall,x,1.994,SILL,.977,5.47,TOP-SILL)
        _tile(b,x,-.754,SILL,.979,TOP-SILL,2,14)
        for s in (-1,1):
            for u in grid(6,5.407,1.994):
                b.box(gap,x+s*.49,u,SILL,.014,.017,TOP-SILL)
            for j in range(1,14):b.box(gap,x+s*.49,1.994,SILL+j*(TOP-SILL)/14,.015,5.472,.014)
        b.box(returnwall,x,1.484,.493,1.556,5.088,SILL-.49)
        _tile(b,x,-1.071,.501,1.556,SILL-.501,3,6)
        b.box(cap(white),x,-.445,.493,1.886,1.652,.419)
    for j in range(3):
        b.box(pave2,MID,-1.079+j*.236,.135+j*.121,40.24-j*.276,10.276-j*.479,.122)
        b.box(cap(ash),MID,-6.215+j*.475,.212+j*.121,40.269-j*.276,.048,.042)
    for x in (MID-16.4,MID+16.4):
        for y,z in [(-6.126,.241),(-5.063,.483),(-3.95,.492)]:
            b.pole(silver,x,y,z,.035,.91,n=8)
        b.line(silver,(x,-6.237,1.121),(x,-5.031,1.405),.061)
        b.line(silver,(x,-5.063,1.401),(x,-3.88,1.401),.061)

def _forecourt(b,num):
    if num==19:
        b.box(ash,ISLAND_X,-15.074,.142,7.38,9.338,.142)
        b.box(turf,ISLAND_X,-15.074,.283,7.167,9.087,.063)
        for s in (-1,1):
            b.box(cap(plant),ISLAND_X+s*3.112,-15.074,.341,.705,8.93,.48)
            for j,y in enumerate(grid(7,14.87,-15.528)):
                x=ISLAND_X+s*5.283
                b.box(dark,x,y,.152,.425,.433,.072)
                b.pole(black,x,y,.223,.16,.788,.068,n=8)
                for n in range(3):b.pole(gold,x,y,.278+n*.225,.162-n*.025,.101,.146-n*.025,n=8)
                if j:
                    def q(t):return (x,y+(t-1)*14.87/7,.946-.298*4*t*(1-t))
                    for k in range(8):b.line(frame,q(k/8),q((k+1)/8),.026)
        b.box(cap(plant),ISLAND_X,-18.804,.337,6.147,1.684,.441)


def build():
    previous=geometry.group.name
    try:
        for num,name,w,delta in FRONTS:
            old=scene.objects[name+' · 六跨门厅']
            if old.get('front_complete'):continue
            layer(old.users_collection[0].name)
            a=old.rotation_euler.z
            assert abs(cos(a-A-delta)-1)<1e-5
            b=Batch()
            _wall(b,w,num)
            _glazing(b)
            _forecourt(b,num)
            # Preserve the original mesh object and its stable scene ID.
            old.data=b.mesh(name+' · 深窗六跨门厅')
            if num==19:
                from planting import tree
                state=random.getstate()
                random.seed(190542)
                try:
                    for x,y,size in ((-1.932,-14.091,.585),(1.491,-13.361,.628)):
                        tree(old.location.x+x*cos(a)-y*sin(a),old.location.y+x*sin(a)+y*cos(a),.333,size,6)
                finally:
                    random.setstate(state)
            old['front_complete']=True
            old['入口外向']='西' if num==19 else '东'
    finally:
        layer(previous)
