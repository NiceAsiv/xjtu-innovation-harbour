# SPDX-FileCopyrightText: 2026 NiceAsiv
# SPDX-License-Identifier: GPL-3.0-or-later
"""Entrance courts at the School of Design and Human Settlements.
Coordinates from the user's northern and western oblique views and the 00:22 flight.
"""
from hall import *
from arbor import broadleaf,cedar
from sitework import path,ribbon
from functools import lru_cache
from details import figure
indigo=mat('停车棚 · 蓝灰色彩钢板','647D88',.38,.43)
steel=mat('车架 · 镀锌钢管','98A4A5',.36,.613)
tyre=mat('车胎 · 石墨黑','181C21',.81)
rust=mat('冬青 · 顶梢','643B30',.79)
lime=mat('共享单车 · 鹅黄','EAB62B',.31,.39)
teal=mat('共享单车 · 湖蓝','25AABC',.35,.44)
hedgemat=mat('冬青 · 背阴','253B1F',.79)
painted=mat('车棚 · 淡奶灰','DBD7C7',.499,.28)
@lru_cache(None)
def cycle(num):
    b=Batch()
    color=[lime,teal,teal,white,slate,red,black][num]
    elec=num>2;R=.231 if elec else .314
    front=.555
    # Two tyres, bright rims, radial spokes, central hubs.
    for x in (-.55,front):
        for i in range(14):
            a=tau*i/14;c=tau*(i+1)/14
            def point(q,d):return (x+cos(q)*d,0,R+sin(q)*d)
            b.line(tyre,point(a,R),point(c,R),.087 if elec else .046,.077 if elec else .041)
            b.line(steel,point(a,R*.878),point(c,R*.878),.02)
            if i%2==0:b.line(steel,(x,0,R),point(a,R*.89),.012)
        if elec:b.box(slate,x,0,R-.08,.16,.15,.186)
    for p,q in [((-.55,0,R),(-.235,0,.71)),((-.55,0,R),(-.035,0,.27)),
                ((-.035,0,.27),(-.235,0,.71)),((-.035,0,.27),(.4,0,.68)),
                ((front,0,R),(.36,0,1.05)),((-.205,0,.85),(-.235,0,.667))]:
        b.line(color,p,q,.053 if not elec else .083)
    b.box(tyre,-.25,0,.826,.298,.163,.078)
    b.box(steel,.374,0,1,.04,.554,.043)
    for s in [-1,1]:b.box(black,.372,s*.228,1,.062,.139,.058)
    b.box(color,.61,0,.728,.322,.31,.048)
    for x in (.46,.76):b.box(color,x,0,.769,.021,.31,.183)
    for y in (-.15,.15):
        for z in (.81,.89,.95):b.box(color,.61,y,z,.31,.017,.018)
    if elec:
        b.box(color,-.36,0,.485,.571,.354,.293)
        b.box(tyre,-.39,0,.756,.56,.354,.098)
        b.box(color,.374,0,.373,.127,.297,.426)
        b.box(paint,.447,0,.942,.074,.17,.125)
        for s in (-1,1):
            b.line(slate,(.376,s*.16,1),(.426,s*.294,1.188),.015)
            b.box(black,.43,s*.298,1.173,.052,.127,.099)
    else:
        b.box(slate,-.043,0,.245,.063,.31,.048)
        b.box(color,-.577,0,.71,.386,.169,.037)
    return b.mesh('停车区 · '+('电动车' if elec else '共享单车')+str(num))
def studios():
    old=random.getstate()
    random.seed(40019)
    g=random.Random(22679)
    b=Batch()
    layer('38  米兰楼北草地 · 西梧桐路街角 / 力行楼及源居楼门前')
    # Restore the wide accessible crossing opposite the portico.
    for ob in list(scene.objects):
        if ob.type!='MESH' or ob.parent:continue
        x,y,z=ob.location
        if 25<x<37.7 and -408<y<-390 and 0<z<2.2 and ob.data.name.startswith(('行道树','林地','乔木','绿篱','雪松','冬枝')):
            bpy.data.objects.remove(ob,do_unlink=True)
    shrubs=[m for m in bpy.data.meshes if m.name.startswith('绿篱 · ') and len(m.polygons)>60]
    grasspatch=[m for m in bpy.data.meshes if '草簇 ·' in m.name and '4×4' in m.name]
    def plantbed(x,y,w,d,z=.247,detail=False):
        b.box(ash,x,y,.097,w+.24,d+.24,z-.089)
        b.box(turf,x,y,z-.031,w,d,.042)
        if detail and grasspatch and not SNOW:
            u,v=math.ceil(w/4),math.ceil(d/4)
            for X in grid(u,w,x):
                for Y in grid(v,d,y):
                    repeat(g.choice(grasspatch),X,Y,z+.009,g.choice([0,pi]),(w/(4*u),d/(4*v),g.uniform(.55,1.075)))
    def plants(x,y,n,dx,dy,sz):
        if not shrubs or SNOW:return
        for j in range(n):
            s=sz*g.uniform(.69,1.22)
            repeat(g.choice(shrubs),x+j*dx+g.uniform(-.14,.14),y+j*dy+g.uniform(-.14,.14),.24,g.uniform(0,tau),(s,s,s*.96))
    def park(x,y,n,offset,angle,z=.182):
        for k in range(n):
            if g.random()<.066:continue
            spacing=offset*k
            repeat(cycle(g.randrange(7)),x-spacing*sin(angle)+g.uniform(-.082,.082),y+spacing*cos(angle)+g.uniform(-.082,.082),z,angle+g.uniform(-.24,.24))
    def lightpole(x,y,a=0):
        b.pole(ash,x,y,.169,.264,.58,.202,10)
        b.pole(steel,x,y,.66,.127,7.523,.064,10)
        for s in (-1,1):
            v=1.45*s*cos(a);u=1.45*s*sin(a)
            b.line(steel,(x,y,7.54),(x+v,y+u,8.4),.085)
            b.box(slate,x+v,y+u,8.32,.74,.311,.14,a)
            b.box(bulb if NIGHT else ivory,x+v,y+u,8.30,.673,.252,.038,a)
        b.box(red,x+.071,y+.45,4.97,.058,.87,1.73)
    def lid(x,y):
        b.pole(ash,x,y,.251,.436,.046,n=20)
        b.pole(pave2,x,y,.294,.39,.016,n=20)
        for i in grid(7,.529):
            b.plane(ash,x+i,y,.312,.024,.422)
    # West wall: door, continuous grass border, clipped hedge, young trees and bicycles.
    b.plane(cap(pave2),-288.16,-187.67,.151,10.87,109.572)
    b.plane(tile,-293.32,-185,.154,.282,103.41)
    for u,v in [(-227.4,-161.13),(-155.91,-138.14)]:
        plantbed(-287.72,(u+v)/2,8.49,v-u,.215)
        b.box(cap(hedgemat),-291.358,(u+v)*.5,.195,1.206,v-u,.714)
        plants(-291.181,u+.6,int((v-u)/.76),0,.76,1.2)
        for y in grid(max(1,int((v-u)/6.3)),v-u,(u+v)/2):
            if abs(y+208)>3:
                repeat(broadleaf(g.choice([3,4,7])), -284.455,y,.23,g.uniform(0,tau),(.28,.28,.419))
        for y in grid(max(1,round((v-u)/17.5)),v-u,(u+v)/2):lid(-286.3,y)
    for y in (-195.1,-144.92,-222.85):
        repeat(broadleaf(20),-287.61,y,.234,g.uniform(0,tau),(.99,.99,1.048))
    for y in grid(7,5.04,-158.58):b.plane(ash,-288.127,y,.159,10.781,.033)
    for x in grid(11,10.58,-288.119):b.plane(ash,x,-158.58,.161,.036,5.014)
    for y in (-230,-186.3,-139.17):lightpole(-292.91,y)
    park(-288.71,-236.77,11,.721,.22,.171)
    park(-285.78,-228.96,5,.711,pi,.171)
    for i in grid(6,6.08,-238.613):b.plane(paint,-299.568,i,.138,12.091,.493)
    for i,x in enumerate([-255.5,-244.8,-235.48,-224.33]):
        plantbed(x,-241.41,2.19,2.035,.191)
        repeat(broadleaf(i+1),x,-241.41,.214,i*.673,(.71,.71,.825))
    b.box(slate,-280.24,-240.93,.173,.932,.777,1.48)
    b.box(ash,-280.24,-240.93,1.651,.995,.803,.085)
    repeat(figure(3),-279.54,-236.815,.218,1.13)
    # Northern lawn, mature plane, utility covers and two single-file paving paths.
    b.box(cap(pave),-219.43,-130.195,.069,149,5.37,.129)
    b.strip(pave2,(-217.374,-131.696),(-217.374,-238.44),.189,3.69)
    b.strip(pave,(-226.8,-136.082),(-226.8,-132.042),.208,10.957)
    plantbed(-241.91,-135.029,17.635,5.057,.248,True)
    plantbed(-245.698,-140.185,10.062,5.27,.247,True)
    plantbed(-256.394,-134.889,8.207,3.912,.224,True)
    plantbed(-275.41,-136.19,8.244,5.931,.245,True)
    for x,y in [(-234.86,-134.19),(-237.5,-136.51),(-248.19,-135.38),(-255.12,-134.6),(-271.53,-135.58),(-272.1,-137.76),(-241.84,-138.44)]:lid(x,y)
    for x,n in [(-242.47,12),(-250.04,13)]:
        for i in range(n):
            b.box(cap(ash),x+.07*sin(i*.49),-132.64-.743*i,.254,.61,.449,.052,g.uniform(-.028,.029))
    repeat(broadleaf(4),-237.15,-134.87,.251,2.12,(1.227,1.231,1.631))
    b.pole(trunk,-237.15,-134.87,.245,.31,3.517,.165,14)
    b.pole(cream,-237.15,-134.87,.258,.319,1.267,.226,14)
    b.box(ash,-234.75,-136.01,.224,1.057,.896,1.134)
    repeat(figure(2),-233.14,-136.57,.232,2.77)
    for x,y in [(-211,-120.86),(-166,-121.32),(-274.16,-113.3),(-231,-117.4)]:
        repeat(broadleaf(3),x,y,.11,g.uniform(0,tau),(.76,.76,.815))
    # Sheltered bicycle racks below the north windows of the Human Settlements school.
    b.box(cap(pave2),-186.74,-138.097,.051,57.69,12.31,.112)
    for x,w in [(-196.83,31.44),(-163.43,11.96)]:
        plantbed(x,-143.04,w,5.049,.221)
        plants(x-w/2+.64,-144.02,int(w/1.137),1.13,0,.815)
        for u in grid(max(1,int(w/7)),w,x):repeat(broadleaf(7),u,-142.21,.231,u,(.56,.56,.61))
    b.plane(cap(pave),-175,-141.142,.188,9.46,8.91)
    b.box(cap(painted),-198.174,-138,.13,19.368,2.232,.081)
    b.box(cap(painted),-198.174,-137.91,2.774,19.37,2.589,.119)
    for x in grid(9,20.64,-198.17):
        b.box(painted,x,-138.761,.221,.082,.117,2.616)
        b.line(painted,(x,-138.762,2.052),(x,-137.03,2.759),.07)
    for x in grid(9,19.21,-198.17):b.box(indigo,x,-137.911,2.88,2.053,2.435,.052)
    park(-207.28,-137.782,25,.744,-pi/2,.215)
    park(-211.71,-133.548,32,.756,-pi/2)
    # The street across the gallery looks into a tree-filled linear park, not high rises.
    for track0 in [[(-318,-252),(-345,-210),(-329,-183),(-351,-158),(-319,-109)],
                   [(-361,-247),(-388,-211),(-352,-199),(-331,-149),(-370,-107)],
                   [(-313,-240),(-350,-229),(-389,-219),(-401,-166),(-392,-119)]]:
        ribbon(b,cap(pave),path(track0),.145,2.66)
    for i in range(63):
        x,y=g.uniform(-391,-315),g.uniform(-243,-183)
        if abs(x+355)<3:continue
        f=g.uniform(.7,1.23)
        repeat(broadleaf(i%6),x,y,.066,g.uniform(0,tau),(f,f,f))
    for i in range(3):
        x=-347.4-i*5.81
        disc(b,bronze,x,-222.51,2.45,2.034,2.163,.01,tau,32,True)
    # Frame the opening of Lixing with planting, exposed granite joints and bike rows.
    b.box(cap(pave2),34.21,-399,.045,20.96,17.93,.157)
    for x in grid(18,20.72,34.206):b.plane(ash,x,-399,.205,.021,17.603)
    for y in grid(16,17.606,-399):b.plane(ash,34.199,y,.205,20.63,.021)
    for s in [-1,1]:
        y=-399+s*13.651
        plantbed(38.02,y,7.055,8.811,.286,True)
        plants(35.62,y-3.58,9,0,.863,1.065)
        for k in (-1,1):
            repeat(cedar(2),38.25,y+k*2.218,.29,k,(.681,.681,.827))
        park(29.21,-399+s*9.972,15,.702,0 if s>0 else pi,.443)
        park(26.18,-399+s*9.42,12,.73,0 if s>0 else pi,.22)
    repeat(figure(1),41.96,-396.63,.223,1.04)
    repeat(figure(4),39.74,-402.27,.223,3.8)
    b.done('设计学院 · 北草坪、树带、石径、单车棚及力行楼铺装')
    random.setstate(old)
