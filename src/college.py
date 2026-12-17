# SPDX-FileCopyrightText: 2026 NiceAsiv
# SPDX-License-Identifier: GPL-3.0-or-later
"""Terracotta courtyard complexes and the central cultural buildings."""
from hall import *
from functools import lru_cache
from hall import _stone_panel

_academic_stone=_stone_panel('院楼 · 浅砂岩','E5D4BF','DCCDAD','9A8F82')
_academic_base=_stone_panel('院楼 · 基座','C7B7A8','DACABA','9D8B7C')
_wainscot=mat('窗间墙 · 素陶','D1C5B3',.51,texture=.88)
_sill=mat('窗框压条','4F4B47',.37,.39)
_blueglass=mat('门厅落地玻璃','2F5669',.085,.74)

def _surface(b,m,x,y,z,w,h):
    x0=x-w/2;x1=x+w/2
    b.poly(m,[(x0,y,z),(x1,y,z),(x1,y,z+h),(x0,y,z+h)])

def _arcaded_base(b,x,width,h):
    # Segmental stone arches spanning two upper storey window modules.
    u=width*.408
    b.box(_academic_stone,x-width*.5,-.43,.078,width*.184,.88,h-.063)
    b.box(_academic_base,x-width*.5,-.48,.095,width*.204,.94,.47)
    b.box(ivory,x-width*.5,-.47,h*.608,width*.202,.98,.132)
    b.box(_academic_stone,x,-.33,h*.87,width,.72,h*.13)
    b.box(cream,x,-.47,h*.92,width,.94,.13)
    for j in range(8):
        t0=-1+j*.25;t1=t0+.25
        x0=x+u*t0;x1=x+u*t1
        z0=h*(.797-.149*t0*t0);z1=h*(.797-.149*t1*t1)
        b.poly(_academic_stone,[(x0,-.82,z0),(x1,-.82,z1),(x1,-.82,h*.926),(x0,-.82,h*.926)])
        b.poly(cream,[(x0,-.82,z0),(x0,-.13,z0),(x1,-.13,z1),(x1,-.82,z1)])
        b.line(ivory,(x0,-.85,z0+.069),(x1,-.85,z1+.069),.115,.136)
    b.box(_academic_stone,x,-.851,h*.769,.31,.235,h*.145)
    b.box(black,x,-.107,.27,2*u,.049,h*.769)
    for xk in grid(4,2*u,x):
        _surface(b,pane(.56),xk,-.14,.32,u*.5-.086,h*.742)
    _surface(b,slate,x,-.15,h*.55,2*u,.107)
    b.box(cap(_academic_base),x,-.431,.136,2*u,.767,.142)

@lru_cache(None)
def _academic_strip(w,h,floors):
    # Dark brick spines, paired transoms, pale spandrels and a continuous attic cornice.
    b=Batch()
    n=max(4,2*round(w/7.62))
    pitch=w/n;base=h/floors*1.28;hz=(h-base)/(floors-1)
    for x in grid(n//2,w):_arcaded_base(b,x,2*pitch,base)
    b.box(_academic_stone,w*.5,-.43,.084,pitch*.368,.88,base-.073)
    for i,x in enumerate(grid(n,w)):
        b.box(brick2,x+pitch*.5,-.123,base,pitch*.25,.55,h-base-hz)
        b.box(brick,x+pitch*.5,-.344,base,pitch*.203,.162,h-base-hz)
        for j in range(floors-1):
            attic=j==floors-2
            ww=pitch*(.626 if attic else .67)
            z=base+j*hz+(.39 if attic else .118)
            wh=hz*(.63 if attic else .724)
            b.box(dark,x,-.135,z,ww+.17,.15,wh+.064)
            _surface(b,pane(),x,-.218,z+.074,ww,wh-.093)
            _surface(b,slate,x,-.233,z+.766*wh,ww,.083)
            for s in (-1,1):
                _surface(b,slate,x+s*.276*ww,-.239,z,.067,wh)
                b.box(_academic_stone if attic else brick,x+s*(ww*.5+.122),-.283,
                      z-.042,.133,.26,wh+.1)
            if attic:
                b.box(cap(ivory),x,-.35,z-.058,ww+.47,.49,.155)
                b.box(_academic_stone,x,-.309,z+wh+.039,ww+.51,.433,.168)
                _surface(b,cream,x+pitch*.5,-.27,z,.24,wh)
            else:
                apron_h=hz-wh-.07
                b.box(_wainscot,x,-.207,z+wh+.047,ww+.17,.17,apron_h)
                if apron_h>.43:
                    _surface(b,ash,x,-.299,z+wh+.111,ww-.084,apron_h-.114)
                    _surface(b,_wainscot,x,-.306,z+wh+.175,ww-.23,apron_h-.252)
                b.box(_sill,x,-.275,z+wh,ww+.225,.18,.082)
                if j==floors-3:b.box(cap(ivory),x,-.336,z+wh+.081,ww+.28,.37,.097)
    for z,d,h1,m in [(base-.36,1.1,.38,_academic_stone),(base-.03,1.17,.19,ivory),
                     (h-hz,.98,.31,ivory),(h-hz-.18,.87,.17,ash),
                     (h-.5,.76,.25,ivory),(h-.21,1.6,.28,cap(_academic_stone))]:
        b.box(m,0,-.29,z,w+.12,d,h1)
    if NIGHT or GOLD:
        b.box(light,0,-.81,base-.391,w-.41,.053,.06)
    return b.mesh('院楼 · 拱廊、三分窗与窗裙墙')

@lru_cache(None)
def facade_strip(w,h,floors,kind):
    if kind=='red':return _academic_strip(w,h,floors)
    b=Batch()
    n=max(3,round(w/3.7))
    pitch=w/n;hz=h/floors
    for i in range(n):
        x=-w*.5+pitch*(i+.5)
        b.box(stone,x+pitch*.5,-.13,hz,pitch*.24,.55,h-2*hz)
        b.box(white,x+pitch*.5,-.18,.1,pitch*.26,.84,hz-.12)
        for j in range(floors):
            ww=pitch*(.57 if j>0 else .73);wh=hz*(.60 if j>0 else .83)
            z=j*hz+(.25 if j==0 else .84)
            b.box(dark,x,-.146,z,ww+.18,.16,wh+.16)
            b.poly(pane(),[(x+a*ww,-.244,z+.09+c*wh) for a,c in ((-.5,0),(.5,0),(.5,1),(-.5,1))])
            if j==floors-1 or not j:
                b.box(cap(stone),x,-.28,z-.09,ww+.35,.52,.18)
    for z,d,h1,m in [(0,.78,.37,ash),(hz-.3,.74,.38,stone),(h-hz,.98,.46,ivory),(h-hz-.23,.54,.22,ash),(h-.5,.76,.25,ivory),(h-.21,1.6,.28,stone)]:
        b.box(m,0,-.1,z,w+.12,d,h1)
    return b.mesh('窗列 · '+kind)
@lru_cache(None)
def pitched(w,d,h,rise):
    b=Batch(); W=w/2+1.12;D=d/2+1.1;R=max(.06,W-D*.79)
    b.geom(cap(roof),[(-W,-D,h),(W,-D,h),(W,D,h),(-W,D,h),(-R,0,h+rise),(R,0,h+rise)],[(0,1,5,4),(1,2,5),(2,3,4,5),(3,0,4)])
    b.box(cream,0,0,h-.43,W*2,D*2,.42)
    # Courses of roof tiles, eave gutter and ridge rolls.
    for s in (-1,1):
        b.box(bronze,0,s*D,h-.25,W*2+.08,.23,.27)
        for j in range(1,round(D/.43)):
            t=j*.43/D
            b.box(cap(dormerroof),0,s*D*(1-t),h+rise*t-.014,2*W-2*(W-R)*t,.048,.053)
        for j in grid(round((W*2-.3)/.47),2*W-.3):
            f=min(1,(W-abs(j))/(W-R))
            b.line(cap(roof),(j,s*D,h+.03),(j,s*D*(1-f),h+rise*f+.02),.068,.057)
    b.box(cap(ridge),0,0,h+rise,R*2+.3,.35,.21)
    for s in (-1,1):
        for t in (-1,1):b.line(cap(ridge),(s*W,t*D,h+.04),(s*R,0,h+rise+.05),.32)
        for x in grid(max(1,round((w-d)/7.15)),max(.1,w-d)):
            y=s*D*.766;z=h+rise*.23
            b.box(cream,x,y-s*1.42,z,2.62,3.06,1.48)
            b.box(black,x,y+.18*s,z+.22,2.19,.23,1.1)
            b.box(_sill,x,y+.31*s,z+.16,.075,.07,1.26)
            b.geom(cap(dormerroof),[(x+u,y-s*v,z+t) for u,v,t in ((-1.62,-.43,1.49),(0,-.43,2.31),(1.62,-.43,1.49),(-1.62,3.8,1.49),(0,5.17,2.31),(1.62,3.8,1.49))],[(0,1,4,3),(1,2,5,4)])
            # Recessed dark fanlight and pale gable fascia beneath the overhang.
            b.poly(cream,[(x+u,y+s*.20,z+t) for u,t in ((-1.45,1.47),(0,2.24),(1.45,1.47))])
            b.poly(black,[(x+u,y+s*.33,z+t) for u,t in ((-1.095,1.27),(-1.095,1.49),(0,2.02),(1.095,1.49),(1.095,1.27))])
            for t in (-1,1):
                b.line(cap(ivory),(x+t*1.51,y+s*.39,z+1.44),(x,y+s*.39,z+2.22),.17,.13)
                b.box(ivory,x+t*1.22,y+s*.29,z+.05,.218,.21,1.48)
            b.box(cap(stone),x,y+s*.24,z+.04,2.76,.48,.18)
    return b.mesh('四坡红瓦顶 · 老虎窗')
def block(x,y,w,d,h=27.5,f=7,tiles=False,ang=0,kind='red',garden=True,rise=4.4):
    b=Batch()
    b.box(brick if kind=='red' else museum,0,0,.18,w,d,h-.23)
    b.box(stone if kind=='red' else white,0,0,.16,w+.15,d+.15,h/f)
    b.box(stone if kind=='red' else white,0,0,h-h/f,w+.19,d+.19,h/f)
    b.box(cap(topstone),0,0,h,w+.64,d+.68,.23)
    C=cos(ang);S=sin(ang)
    for i in range(4):
        a=ang+i*pi/2
        W,D=(w,d) if not i%2 else (d,w)
        repeat(facade_strip(W,h,f,kind),x+D/2*sin(a),y-D/2*cos(a),0,a)
        if not tiles:
            b.box(cap(ivory),sin(i*pi/2)*(D/2-.2),-cos(i*pi/2)*(D/2-.2),h,W,.42,.89,i*pi/2)
    if tiles: repeat(pitched(w,d,h+.33,rise),x,y,0,ang)
    elif garden:
        b.plane(turf,0,0,h+.25,w-3.5,d-4.5)
        b.plane(pave,0,0,h+.28,w-2.1,1.8)
        for j,u in enumerate(grid(max(1,int(w/20)),w-3)):
            b.plane(pave,u,0,h+.29,1.15,d-3)
            for v in (-1,1):
                b.box(cap(plant),u+3.2,v*d*.31,h+.25,5.7,2.3,r(.62,1.2))
                if d>13:
                    for t in [0,2,4]:
                        from planting import tree
                        sx=u+2+t
                        sy=v*.215*d
                        tree(x+sx*C-sy*S,y+sx*S+sy*C,h+.28,.397,-1)
            if j%4==3:
                b.box(stone,u,0,h+.35,8,7,3.14);b.box(cap(pv),u,0,h+3.51,9,8,.3)
    else:
        for t in grid(max(2,int(w/10)),w-7):
            b.box(ash,t,0,h+.3,4,d/2,1.8)
            b.box(cap(white),t,0,h+2.1,3.88,d/2-.11,.1)
    b.done('砖石院楼' if kind=='red' else '实验楼',(x,y,0),ang)
def turret(b,x,y,h):
    b.box(brick,x,y,.26,10,10,h+.2)
    b.box(stone,x,y,h-3.74,10.45,10.45,5.5)
    b.box(ivory,x,y,h+1.7,11.45,11.45,.52)
    b.box(stone,x,y,h+2.21,8.4,8.4,3.8)
    b.box(cap(ivory),x,y,h+5.97,8.97,8.97,.65)
    b.box(cap(stone),x,y,h+6.62,6.8,6.8,.93)
    for i in [-1,1]:
        for j in [-1,1]:b.box(cream,x+i*4.34,y+j*4.34,0,1.67,1.67,h+2)
        for u in (-2,0,2):
            b.box(dark,x+u,y+i*4.25,h+2.69,.96,.19,2.42)
            b.box(dark,x+i*4.25,y+u,h+2.69,.19,.96,2.42)
        for u in (-2,2):
            b.box(glasses[0],x+u,y+i*5.04,1,1.48,.22,h-5.45)
            b.box(glasses[0],x+i*5.04,y+u,1,.22,1.48,h-5.45)
def _lixing_entry(x,y,a):
    """2 号楼 · 依新增航拍 16.0–19.8 秒与地面近景还原方柱和石材分缝。"""
    m=Batch()
    ivory2=mat('力行楼 · 浅米色细砂岩','E4D9C7',.735,texture=1.7,bump=.0019)
    joints=mat('力行楼 · 退进阴缝','746C62',.82)
    glazing=mat('力行楼 · 深青玻璃','324553',.105,.568)
    top=17.84
    width=24.68
    # Square ashlar piers. The faces are flush and have no classical capitals.
    for i,px in enumerate((-11.24,-3.755,3.755,11.24)):
        m.box(joints,px,-1.749,.4,1.728,1.93,top-.4)
        for z0,z1,n in ((1.065,top-.10,26),(.645,1.061,1)):
            h=(z1-z0)/n
            for k in range(n):
                m.box(ivory2,px,-1.749,z0+h*k+.011,1.796,2.026,h-.022)
        m.box(_academic_base,px,-1.749,.185,2.08,2.27,.469)
        m.box(cream,px,-1.749,1.034,1.922,2.163,.115)
        m.box(cream,px,-1.749,top-.143,1.901,2.128,.171)
    # Fascia face with staggered panels, unornamented projecting cap and soffit.
    m.box(joints,0,.06,top,width-.09,6.44,2.248)
    for j in range(2):
        for px in grid(19,width):
            m.box(ivory2,px,.058,top+.055+1.077*j,width/19-.021,6.509,1.056)
    for z,w,d,h0,mat0 in [(top-.114,width+.052,6.57,.174,cream),(top+2.204,width+.08,6.64,.118,_academic_base),
                       (top+2.331,width+.15,6.77,.075,slate),(top+2.426,width+.27,6.98,.182,cap(cream))]:
        m.box(mat0,0,.06,z,w,d,h0)
    for px in grid(19,width-.15):
        for py in grid(5,6.31,.048):m.box(cream,px,py,top-.125,(width-.15)/19-.022,1.24,.046)
    for t in (-7.5,0,7.5):
        m.box(light if NIGHT or GOLD else white,t,-1.46,top-.147,1.32,.28,.064)
    # Deep hall frame and individual vertical window reveals.
    m.box(_academic_stone,0,2.56,.11,33.49,3.08,25.88)
    m.box(_academic_base,0,.846,.191,33.57,.412,25.47)
    for px in grid(28,33.56):
        for pz in grid(32,25.09,13.056):
            m.box(ivory2,px,.604,pz-.382,1.179,.116,.764)
    def window(px,z0,w,h0,nx,ny):
        m.box(_sill,px,.446,z0,w+.171,.211,h0+.112)
        m.box(_academic_base,px,.263,z0-.066,w+.31,.557,.104)
        for xx in grid(nx,w,px):
            for zz in grid(ny,h0,z0+h0/2):
                _surface(m,glazing,xx,.33,zz-h0/(2*ny)+.039,w/nx-.081,h0/ny-.078)
        for q in range(1,nx):m.box(dark,px-w/2+q*w/nx,.294,z0,.079,.115,h0)
        for q in range(1,ny):m.box(dark,px,.302,z0+q*h0/ny,w,.103,.086)
    window(0,5.15,5.312,12.56,6,8)
    for s in (-1,1):
        for px in (6.08,9.06):
            window(px*s,5.18,1.78,12.045,2,5)
            for z in (9.16,13.27):m.box(bronze,px*s,.249,z,1.864,.217,.393)
        for px in (7.6,13.84):
            window(px*s,.68,1.517,3.671,2,2)
        for px in (4.253,10.881,14.427):
            window(px*s,20.39,1.602,2.501,2,2)
        for px in (4.49,6.42,8.35,10.28,12.21):
            window(px*s,23.94,.941,2.02,1,2)
    window(0,20.43,2.316,2.388,2,2)
    window(0,23.94,6.131,2.046,6,2)
    for z in (4.56,23.14,25.91):
        m.box(cap(cream),0,.48,z,34.031,1.13,.253)
    for px in (-3.58,3.58):
        m.box(bronze,px,.341,2.24,.52,.21,.786)
    m.box(black,0,.101,.635,5.61,.249,3.928)
    for px in grid(4,5.48):
        _surface(m,glasses[0],px,-.042,.714,1.262,3.413)
        m.box(bronze,px+.49,-.104,1.58,.044,.082,1.017)
    for k in range(4):
        m.box(cap(pave2),0,-1.68-.323*k,.161,25.385+.51*k,5.65+.639*k,.48-.12*k)
    m.plane(red,0,-1.56,.646,2.08,3.293)
    m.done('力行楼 · 四方柱、26 道石材拼接与门厅',(x,y,0),a)

def portico(b,x,y,width,h,a=0,name=None):
    if not name:
        for t in grid(6,width):
            b.box(_academic_stone,x+t*cos(a),y+t*sin(a),.24,1.37,1.37,h,a)
            b.box(cream,x+t*cos(a),y+t*sin(a),.24,1.62,1.62,.71,a)
        b.box(_academic_stone,x,y,h,width+1.4,5,1.6,a)
        b.box(cap(ivory),x,y,h+1.6,width+2.55,6.1,.46,a)
        b.box(light if NIGHT else ivory,x,y,h-.21,width,4,.15,a)
        return
    if name=='力行楼':
        return _lixing_entry(x,y,a)
    m=Batch();W=width*.91
    top=17.33 if name=='敏行楼' else 18.12
    offsets=[-.462*W,-.161*W,.161*W,.462*W]
    # Four faceted stone piers with tapered footings and cornice blocks.
    for i,px in enumerate(offsets):
        m.box(_academic_stone,px,-1.79,.51,1.61,1.82,top-.53)
        for k in (-1,1):m.box(_academic_base,px+.76*k,-2.69,1.07,.084,.106,top-1.43)
        for h0,w,d,t,mat0 in ((.17,2.17,2.19,.44,_academic_base),(.61,1.94,2.04,.61,stone),
                               (1.24,2.03,2.13,.16,ivory),(1.42,1.77,1.92,.16,cream),
                               (top-.58,1.84,2.08,.22,cream),(top-.35,2.04,2.34,.19,ivory),
                               (top-.158,2.21,2.46,.19,_academic_base)):
            m.box(mat0,px,-1.79,h0,w,d,t)
    m.box(_academic_stone,0,.07,top,W,6.49,2.36)
    for z,w,d,t,m0 in [(top-.16,W+.22,6.66,.21,_academic_base),(top+2.29,W+.16,6.74,.19,ivory),
                       (top+2.48,W+.24,6.94,.096,ash),(top+2.59,W+.36,7.08,.23,cap(cream))]:
        m.box(m0,0,.07,z,w,d,t)
    for px in grid(6,W-.49):m.box(ash,px,-.146,top-.18,.038,6.21,.048)
    for t in (-2,-1,0,1,2):
        m.box(light if NIGHT or GOLD else stone,t*W*.168,-1.6,top-.184,1.36,.39,.089)
    # Reflections from adjacent buildings are carried by the continuous blue glazing.
    m.box(_academic_stone,0,2.47,.18,W+.86,4.15,top+3.16)
    m.box(glasses[1],0,.286,.63,W-.39,.369,top-.24)
    for i,px in enumerate(grid(17,W-.85)):
        for j,pz in enumerate(grid(10,top-4.44,4.76+(top-4.44)*.5)):
            mat0=_blueglass if (i*7+j*17)%13 else glasses[3]
            _surface(m,mat0,px,.096,pz-(top-4.44)/20,(W-.96)/17-.067,(top-4.44)/10-.058)
        m.box(dark,px+W*.028,.062,4.52,.078,.19,top-4.41)
    for z in grid(10,top-4.47,4.55+(top-4.47)*.5):
        m.box(dark,0,.079,z,W-.81,.17,.083)
    m.box(_academic_stone,0,-.011,4.13,W+.24,.83,.66)
    m.box(cream,0,-.147,4.77,W+.21,.77,.14)
    for t in (-1,1):
        for j in (3.74,8.71,11.68):
            m.box(_academic_stone,t*j*W/24,-.1,.51,1.12,.98,top-.49)
            m.box(ivory,t*(j+.48)*W/24,-.57,.75,.124,.19,top-.62)
        for k in (8.76,13.29):m.box(bronze,t*W*.342,-.03,k,W*.277,.286,.5)
    for t in grid(4,W*.267):
        m.box(black,t,-.053,.66,W*.067,.147,3.55)
        _surface(m,glasses[0],t,-.144,.69,W*.067-.176,3.39)
        m.box(bronze,t+.4,-.172,1.46,.067,.107,1.22)
    if name!='敏行楼':
        # Stone attic with a ribbon of small punched windows.
        m.box(_academic_stone,0,2.49,top+2.83,W+1.21,3.99,4.75)
        m.box(cap(ivory),0,2.49,top+7.48,W+1.36,4.32,.31)
        for px in grid(13,W-.75):
            m.box(ash,px,.378,top+3.1,1.23,.265,1.63)
            _surface(m,glasses[0],px,.239,top+3.16,1.1,1.51)
            _surface(m,slate,px,.214,top+4.27,1.13,.085)
    for j in range(3):
        m.box(cap(_academic_base),0,-1.2-.55*j,.17,W+.11+j*.94,5.61,.47-.143*j)
    for px in grid(5,14.77):
        m.pole(ash,px,-5.9,.181,.24,.123,n=10)
        m.pole(stone,px,-5.9,.304,.143,.12,.25,n=10)
        m.pole(stone,px,-5.9,.424,.25,.22,.099,n=10)
    m.done(name+' · 四柱门廊与玻璃大厅',(x,y,0),a)
def hallgym(b,x,y,d):
    b.box(brick,x,y,.22,48,d,14.5)
    b.box(cream,x,y,.3,48.46,d+.6,4.15)
    b.box(cap(stone),x,y,14.39,49,d+.95,.87)
    b.box(cap(pave2),x,y,15.25,46,d-2.42,.39)
    for k in grid(9,d-5):
        b.box(cap(white),x,y+k,15.63,43,.36,.18)
        for s in [-1,1]:
            b.box(glasses[0],x+s*24.04,y+k,5.21,.31,4.5,6.83)
            b.box(slate,x+s*24.14,y+k,9,.33,4.57,.27)
    for t in grid(9,44):
        for s in [-1,1]:b.box(glasses[1],x+t,y+s*d*.5,5,.46*6,.23,7)
    for s in [-1,1]:
        for j in grid(4,d*.65):b.box(cap(pv),x+9*s,y+j,15.85,9,d*.13,.21)
def colleges():
    b=Batch()
    for s,name in [(-1,'躬行楼'),(1,'力行楼')]:
        layer('02  '+name+' · Academic Courts')
        # 116 m square inner court, twin detached halls at the outside edge.
        x=121*s
        for t in (-1,1):
            block(x,-399+46*t,126,26,tiles=True)
            block(x+51*s*t,-399,66,24,tiles=True,ang=pi/2)
            block(117*s,-399+t*115,78,27,tiles=True)
            block(58*s,-399+t*115,42,18,25.6,6)
            block(189*s,-399+t*115,66,18,25.6,6)
            block(48*s,-399+t*75,62,17,25.6,6,ang=pi/2)
            block(173*s,-399+t*79,38,18,25.6,6,ang=pi/2)
            hallgym(b,s*256,-399+t*57,76)
            turret(b,44*s,-399+t*118,25.55)
            turret(b,214*s,-399+t*115,25.6)
            b.plane(turf,x,-399+t*81,.128,80,35)
            b.plane(pave,x,-399+t*81,.146,6,39)
            for k in (-1,1):
                b.box(cap(plant),x+k*23,-399+t*81,.15,31,10,1.1)
        block(66*s,-399,36,32,31,7,True,pi/2,rise=5)
        portico(b,s*48,-399,26,12,-s*pi/2,name)
        portico(b,x,-531,27,12)
        b.plane(turf,x,-399,.13,75,63);b.plane(pave,x,-399,.15,66,5)
        b.pole(water,x,-399,.175,16,.12,n=40)
        b.done(name+' · 院心与场馆')
    layer("03  敏行楼 · Minxing")
    from minxing_fix import build_minxing
    build_minxing()
def culture():
    layer("05  博物馆 / 阅读中心 / 米兰楼 / 同和苑")
    b=Batch()
    # Two fluid glass volumes edged in limestone.
    for x,y,rx,ry,h in [(197,-168,39,24,13),(196,-208,38,21,15)]:
        def edge(i,f,z):
            a=tau*i/72; t=1+.16*cos(3*a+.5)+.10*sin(5*a)
            return (x+rx*f*t*cos(a),y+ry*f*t*sin(a),z)
        for j in range(72):
            for a,c,f,m in [(.25,h*.49,1,glasses[0]),(h*.52,h,.985,glasses[1]),(h*.46,h*.55,1.026,ivory),(h-.87,h+.6,1.04,white)]:
                b.poly(m,[edge(j,f,a),edge(j+1,f,a),edge(j+1,f,c),edge(j,f,c)])
            b.line(slate,edge(j,1,.3),edge(j,1,h),.22)
            for ad,cd,Z,m in [(0,.9,h+.53,cap(grass)),(.9,1.04,h+.6,cap(white)),(0,.52,h+.68,cap(pv))]:
                b.poly(m,[edge(j,ad,Z),edge(j,cd,Z),edge(j+1,cd,Z),edge(j+1,ad,Z)])
    b.done('文化场馆 · 金属格栅与玻璃曲面')
