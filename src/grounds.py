# SPDX-FileCopyrightText: 2026 NiceAsiv
# SPDX-License-Identifier: GPL-3.0-or-later
from college import *
from planting import tree,grove
ways=json.loads((ROOT/'src/osm.json').read_text(encoding='utf8'))['features']
def lamps(x,y):
    global streetlight
    if 'streetlight' not in globals():
        b=Batch()
        b.pole(black,0,0,.12,.18,.76,.11)
        b.pole(slate,0,0,.86,.087,4.57,.062)
        b.pole(bulb,0,0,5.42,.155,.71,.23)
        b.pole(dark,0,0,6.13,.315,.19,.079)
        streetlight=b.mesh('路灯')
    repeat(streetlight,x,y)
    if NIGHT and y>-242:
        l=bpy.data.lights.new('路灯','POINT');l.energy=305;l.color=(1,.55,.26)
        l.shadow_soft_size=.46;l.use_shadow=False
        put('步道灯',l,(x,y,5.66))
def canopy(b,x,y,w,d):
    b.box(cap(pv),x,y,4.27,w,d,.18)
    for a in grid(round(w/2),w,x):b.box(cap(ivory),a,y,4.45,.09,d,.086)
    for a in grid(round(d/2),d,y):b.box(cap(ivory),x,a,4.45,w,.11,.086)
    for a in (-1,1):
        for c in (-1,1):b.box(slate,x+a*w*.4,y+c*d*.37,.21,.24,.24,4.14)
    b.box(light,x,y,4.24,w-.27,d-.15,.07)
def plaza():
    layer('06  西迁广场 / 西迁大道 / 风帆广场')
    b=Batch()
    b.plane(tile,0,-45.76,.158,143,92.32)
    for s in (-1,1):
        b.plane(pave,s*58.2,-45,.175,25.8,90)
        b.plane(cap(pave2),s*58.2,-67.2,.182,21,32.5)
        b.plane(cap(pave2),s*58.2,-88,.182,21,6.22)
        b.box(cream,s*54,-31.05,.185,16,34,.32)
        b.box(turf,s*54,-31.05,.511,15.35,33.25,.13)
        b.plane(cap(pave),s*54,-31,.66,1.61,33.09)
        b.plane(cap(pave),s*54,-29,.67,15.51,1.2)
        for j in range(5):
            y=-15.3-j*7.64
            b.box(ash,s*42,y,.18,3.14,3.23,.25)
            b.box(turf,s*42,y,.43,2.95,3.06,.17)
            tree(s*42,y,.64,.97,1+j%4)
        for y in (-14,-39,-64,-86):
            lamps(s*64.75,y)
        for j in range(6):
            y=-12.5-j*6.84
            for t in (-1,1):
                b.box(cap(plant),s*61+t*.23,y,.53,.92,6.3,.72)
            b.box(wood,s*39.9,y,.56,.68,2.38,.23)
            for yy in [y-.78,y+.78]:b.box(slate,s*39.9,yy,.19,.52,.28,.45)
        for j in range(10):tree((93+j*4.9)*s,-90,.15,.87,4)
    for i,x in enumerate(grid(13,79)):
        for y,d in [(-9,13.6),(-34.3,33.5),(-57,7.6),(-68,10.42),(-81,10.35),(-89.66,3.05)]:
            b.plane(pave2,x,y,.177,4.74,d)
            b.plane(pave if not SNOW or i%3==2 else snow,x,y,.186,4.12,d-.36)
            for j in grid(3,4.18,x):b.plane(pave2,j,y,.194,.018,d-.26)
    for y in grid(33,89,-46):b.plane(tile,0,y,.204,78.34,.025)
    for y in [-52,-62,-74.6,-87]:
        b.plane(pave,0,y,.21,91,.22)
    # Three flags are assembled with the south plaza.
    # Central greenway, rectangular fountains, alleys with covered walks.
    b.plane(pave,0,-427,.109,71.4,652)
    b.plane(tile,0,-738,.115,60,97)
    for s in (-1,1):
        for x in [12.8,14.6,22.5,26.7,28.75]:
            b.plane(tile,x*s,-432,.124,.42,661)
        for ay,ln in [(-168,133),(-393,273),(-618,122)]:
            if s==1 and ay==-393:
                for p,q in ((-529.5,-408),(-390,-256.5)):
                    b.box(turf,29.85,(p+q)*.5,.16,7.46,q-p,.27)
            else:b.box(turf,s*29.85,ay,.16,7.46,ln,.27)
            for yy in grid(round(ln/8.45),ln,ay):
                tree(s*30.5,yy,.42,1.05,3 if SNOW else 2)
                if not(s>0 and abs(yy+399)<12):b.box(cap(plant),s*27.66,yy,.41,1.2,6.17,.96)
                tree(s*33.8,yy,.44,.68,8)
            for yy in grid(round(ln/23),ln,ay):lamps(s*24.4,yy)
        for y in [-130,-212,-277,-322,-370,-427,-475,-516,-585,-637,-691,-728]:
            canopy(b,32*s,y,9.8,13)
        for y in grid(11,142,-622):
            b.box(stone,6.91*s,y,.124,2.4,2.4,.34)
            b.box(turf,6.91*s,y,.46,2.23,2.23,.2)
            tree(s*6.9,y,.64,.93,1 if int(y)%2 else 6)
        b.box(plant,s*24,-733,.26,3,21,.67)
    for s in (-1,1):
        for Y in (-608,-495,-396,-327,-212,-146):
            for q in (-1,1):
                b.box(ash,s*19,Y+q*4,.155,1,1,.25)
                b.box(white,s*19,Y+q*4,.31,.13,.13,3.6)
                b.box(seat if q>0 else red,s*19-.38,Y+q*4,1.86,.79,.09,1.79)
    for y,d in [(-198,24),(-230,18),(-281,44),(-337,46),(-371,9),(-433,21),(-478,47),(-520,21)]:
        b.box(cap(stone),0,y,.15,23.6,d,.24)
        b.box(turf,0,y,.395,22.7,d-.9,.25)
        if d>20:
            for s in [-1,1]:
                b.box(cap(plant),s*10,y,.48,.9,d*.52,.46)
    for y,w,d in [(-124,30.6,29.1),(-163,15.5,43.4),(-399,24,26)]:
        b.box(ash,0,y,.16,w+.78,d+.96,.44)
        b.plane(water,0,y,.618,w,d)
        for x in grid(7,w):
            b.box(bronze,x,y,.63,.14,d,.14)
            for v in grid(3,d,y):b.pole(light,x,v,.69,.14,.12,n=6)
        for v in grid(4,d,y):b.box(ash,0,v,.63,w,.15,.11)
    b.plane(tile,0,-399,.14,46,46)
    b.plane(pave2,0,-399,.15,43,43)
    for y in range(-762,-531,4):b.plane(tile,0,y,.14,47,.043)
    for x in grid(11,52):b.plane(pave2,x,-718,.145,.265,106)
    b.box(pave,0,-764,.036,62,53,.125)
    for x in grid(12,56):
        b.plane(tile,x,-764,.168,.93,52)
    b.done('灰白石材铺装 · 喷泉 · 风帆')
wood=mat('木坐凳','956745')
def roads():
    layer("07  道路与轨交 · OSM")
    b=Batch();b.plane(turf,0,0,-.10,8500,8500)
    b.plane(cap(grass),0,-240,.006,610,1194)
    for k,t,n,p in ways:
        if k=='highway' and t in ('primary','secondary','tertiary','unclassified','residential','service','motorway','trunk','primary_link','living_street'):
            w=17 if t in ('primary','motorway','trunk') else 11 if t in ('secondary','tertiary') else 7.7 if t!='service' else 4.9
            for a,c in zip(p,p[1:]):
                x,y=[(u+v)/2 for u,v in zip(a,c)]
                if abs(x)>2130 or abs(y)>1800:continue
                bias=.004 if abs(c[1]-a[1])>abs(c[0]-a[0]) else 0
                b.strip(pave,a,c,.041+bias,w+3)
                b.strip(tarmac,a,c,.062+bias,w)
                if w>7:
                    D=hypot(a[0]-c[0],a[1]-c[1])
                    if D<1:continue
                    angle=atan2(c[1]-a[1],c[0]-a[0])
                    for s in [-1,1]:b.plane(paint,x-s*sin(angle)*(w/2-.41),y+s*cos(angle)*(w/2-.41),.079,D,.13,angle)
                    for i in grid(max(1,int(D/8)),D):b.plane(paint,x+i*cos(angle),y+i*sin(angle),.082,min(D/2,3.8),.14,angle)
    for x in [-300,300,-150,150]:
        for y in [-98,-247,52,203,-546]:
            if abs(x)==150 and y<-250:continue
            for j in [-1,1]:
                for t in grid(9,10):b.plane(paint,x+t,y+10*j,.098,.54,3.43)
    b.strip(tarmac,(-297,52),(299,52),.07,10)
    for x in [-300,300,-150,150]:
        for y in [-98,-247,52,203,-546]:
            if abs(x)==150 and y<-250:continue
            b.plane(tarmac,x,y,.088,10.76,12.12)
    b.done('校园路网与地铁五号线')
    for s in [-1,1]:
        for y in grid(89,888,-109):
            if s<0 and -270<y<-123:continue
            tree(s*310,y,s=.95,variant=-1)
            tree(s*291,y,s=.98,variant=-1)
        for x in grid(59,575):
            for y in (-256,-537,42,335):
                if abs(x)>36:tree(x,y,s=.94,variant=-1)
        for y in grid(31,164,127):
            tree(s*144,y,s=.80,variant=-1)
        for x in (192,209):
            for y in grid(21,194,-399):tree(s*x,y,s=.74,variant=-1)
        for y in grid(19,183,-399):
            tree(s*116,y,s=.64,variant=-1) if abs(y+399)<28 else None
        for x in (46,117):
            for y in (19,22) if x==46 else (39,12,-29):
                if y>0 and x==46:
                    for t in grid(6,18,x*s):tree(t,y,46.5,.52,2)
        grove(s*224,-23,111,112,128,1.26)
        for y in (151,11,-129,-292,-445):
            if s<0 and y<-241:continue
            if y==-445:
                for x1 in [323,380]:grove(x1,y,8,86,19,1.06)
                continue
            grove(s*354,y,59,98,62,1.12)
        for y in (212,293,77,151):
            for x in grid(16,121,219*s):tree(x,y-8,s=.63,variant=-1)
    for j in range(10):
        x=r(-1230,1230)
        grove(x,r(404,521),280,72,70,1.36)
    for i in range(58):tree(-45-i*4,-745+i*2.33,s=.87,variant=-1)
def landscape():
    roads();plaza()
    if (ROOT/'src/details.py').exists():
        from details import accents
        accents()
    if (ROOT/'src/outer.py').exists():
        from outer import outskirts
        outskirts(ways)
        from sitework import sitework
        sitework()
