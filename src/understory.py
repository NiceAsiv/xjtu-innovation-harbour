# SPDX-FileCopyrightText: 2026 NiceAsiv
# SPDX-License-Identifier: GPL-3.0-or-later
"""Grass clumps, flowering perennial beds, planted tree pits and clipped roadside hedges."""
from planting import *
from options import procedural


def _hedges(name):
    """Four shared silhouettes per species, without consuming the layout RNG."""
    shapes = {
        'shrub_02': ((.77, 1.35), (.66, 1.01), (.92, 1.09), (.55, 1.02)),
        'shrub_03': ((.11, .44), (.08, .29), (.09, .36), (.07, .26)),
    }
    rng = random.Random(name)
    meshes = []
    for variant, (radius, height) in zip('abcd', shapes[name]):
        b = Batch()
        b.pole(trunk, 0, 0, 0, .09 * radius, .5 * height, .04 * radius, n=5)
        # One centre and three overlapping lobes keep the crowns rounded at low cost.
        for j in range(4):
            azimuth = j * tau / 3
            shift = .46 * radius if j else 0
            x, y = shift * cos(azimuth), shift * sin(azimuth)
            width = radius * (.57 if j else .77)
            top = height * (rng.uniform(.73, .94) if j else 1)
            count = 7
            rings = []
            for z, spread in ((.12, .46), (.44, 1), (.79, .86), (.95, .42)):
                ring = []
                for i in range(count):
                    a = (i + .32 * len(rings)) * tau / count
                    r0 = width * spread * rng.uniform(.85, 1.12)
                    ring.append((x + r0 * cos(a), y + r0 * sin(a), z * top))
                rings.append(ring)
            b.poly(plant, rings[0][::-1])
            for level, (lower, upper) in enumerate(zip(rings, rings[1:])):
                for i in range(count):
                    k = (i + 1) % count
                    face = leaves[rng.choice((1, 3, 4))] if level else plant
                    if SNOW and level == 2:
                        face = snow
                    b.poly(face, [lower[i], lower[k], upper[k], upper[i]])
            b.poly(cap(leaves[1]), rings[-1])
        meshes.append(b.mesh(f'绿篱 · {name}_{variant}_LOD0'))
    return meshes


def bushes(name):
    if procedural:
        return _hedges(name)
    file=ROOT/'assets'/(name+'.blend')
    with bpy.data.libraries.load(str(file),link=False) as (a,b):
        b.objects=[n for n in a.objects if n.endswith('_LOD0')]
    result=[]
    for ob in b.objects:
        mesh=ob.data
        mesh.name='绿篱 · '+ob.name
        result.append(mesh)
    return result
def patch(j,colors):
    b=Batch()
    for i in range(1610):
        x=r(-2,2);y=r(-2,2)
        wind=.5+.45*sin(x*2.2-y*3.7)+.13*sin(y*5)
        size=r(.043,.119)*(1+.32*sin(4*x+3*j)*sin(y*4))
        tint=choice(colors[:5] if r(0,1)>.12 else colors[5:])
        for t in range(8):
            a=r(0,tau);co=cos(a);si=sin(a)
            h=size*r(.5,1.3);w=r(.003,.009);d=h*r(.19,.93)
            X=x+d*.29*co;Y=y+d*.29*si
            dx=d*co+.043*wind;dy=d*si-.012*wind
            m=choice(colors) if t==7 else tint
            mx,my=X+.25*dx,Y+.24*dy
            b.poly(m,[(X+w*si,Y-w*co,-.008),(X-w*si,Y+w*co,-.008),(mx-.68*w*si,my+.68*w*co,h*.69),(X+dx,Y+dy,h),(mx+.68*w*si,my-.68*w*co,h*.69)])
    return b.mesh('4×4 m · 草簇 · '+str(j))
def blossom(mats):
    b=Batch()
    for i in range(90):
        x=r(-.49,.49);y=r(-.4,.4);h=r(.13,.36)
        a=r(0,tau)
        for j in range(4):
            t=a+j*pi/2
            co,si=cos(t),sin(t)
            b.poly(choice(leaves),[(x,y,0),(x+.065*co-.04*si,y+.065*si+.04*co,.65*h),(x+.12*co,y+.12*si,.83*h),(x+.065*co+.04*si,y+.065*si-.04*co,.65*h)])
        height=h*.93
        m=choice(mats)
        b.pole(leaves[1],x,y,0,.0041,height,.0027,n=5)
        for k in range(6):
            t=k*pi/3+a;d=cos(t);v=sin(t)
            b.poly(m,[(x,y,height-.014),(x+.022*d-.017*v,y+.022*v+.017*d,height+.006),(x+.052*d,y+.052*v,height+.018),(x+.022*d+.017*v,y+.022*v-.017*d,height+.013)])
        b.pole(mats[-1],x,y,height-.003,.012,.013,.008,n=6)
    return b.mesh('花坛 · 月季与草花')
def undergrowth():
    layer('17  草叶 / 低灌 / 路缘 / 林下花境')
    random.seed(45622)
    b=Batch()
    shrubs=bushes('shrub_02');small=bushes('shrub_03')
    colors=[mat("草叶 · "+v,v,.77,0,.071) for v in ["5A792E","546F32","819B47","3B5722","637F36","A2864F","9B9A45"]]
    flowers=[mat('草花 · '+v,v,.49,0,.105) for v in ["CE3446","E6937C","A42140","FDDEB6","F1A52E","EA5F3C"]]
    pink=blossom(flowers[:3]);orange=blossom(flowers[3:])
    if not SNOW:
        patches=[patch(i,colors) for i in range(3)]
    def lawn(x,y,z,w,d):
        if SNOW:return
        a=math.ceil(w/4);c=math.ceil(d/4)
        for X in grid(a,w,x):
            for Y in grid(c,d,y):repeat(choice(patches),X,Y,z,choice([0,pi]),(w/(4*a),d/(4*c),r(.81,1.12)))
    def shrub(x,y,z,scale,small_type=False):
        h=scale*r(.8,1.07)
        repeat(choice(small if small_type else shrubs),x,y,z,r(0,tau),(scale,scale,h))
    def flowerbed(x,y,z,d,m):
        b.box(cap(plant),x,y,z,1,d,.14)
        if SNOW:return
        for i in grid(round(d/.78),d,y):
            repeat(m,x,i,z+.138,choice([pi/2,-pi/2]),(1.01,1.16,r(.73,1.02)))
    # The island in front of the gate and continuous planters along the central axis.
    if not SNOW:
        # Fan-shaped patches follow the actual circular kerb, with irregular mowing heights.
        rng=random.Random(7884)
        wedges=[]
        for typ in range(2):
            fan=Batch()
            for n in range(1595):
                angle=rng.random()*tau/26
                radius=12.392*sqrt(rng.random())
                x=radius*cos(angle);y=radius*sin(angle)
                base=rng.uniform(.035,.088)*(1+.126*sin(radius*3.11+angle*6))
                tint=rng.choice(colors[:5]) if rng.random()>.107 else colors[5]
                for k in range(8):
                    a=k*2.399+x*3.153+y*8.86
                    c=cos(a);s=sin(a)
                    X=x+c*.024;Y=y+s*.024;h=base*rng.uniform(.62,1.31)
                    fan.poly(tint,[(X+.008*s,Y-.008*c,-.003),(X-.008*s,Y+.008*c,-.003),(X+c*h*.52,Y+s*h*.52,h)])
            wedges.append(fan.mesh('风帆 · 圆弧草坪'))
        for j in range(26):
            repeat(rng.choice(wedges),0,-777,.691,j*tau/26,(1,1,rng.uniform(.94,1.07)))
    for center,depth in [(-198,24),(-230,18),(-281,44),(-337,46),(-371,9),(-433,21),(-478,47),(-520,21)]:
        lawn(0,center,.645,22.47,depth-1.12)
        if depth>=17:
            for s in [-1,1]:
                flowerbed(9.83*s,center,.646,depth*.84,pink if center<-400 else orange)
                for t in grid(round(depth*.8),depth*.82,center):
                    shrub(10.74*s,t,.648,.47)
            for t in grid(5,19):b.pole(ash,t,center+depth*.5-.74,.645,.055,.12,.084,7)
    for s in (-1,1):
        for y in grid(11,142,-622):
            x=6.91*s
            b.box(ash,x,y,.57,2.49,2.49,.122)
            b.box(turf,x,y,.693,2.36,2.36,.082)
            lawn(x,y,.776,2.24,2.24)
            for dx in (-1,1):
                b.box(stone,x+dx*1.17,y,.68,.13,2.49,.173)
                b.box(stone,x,y+dx*1.17,.68,2.31,.13,.173)
            for j in range(12):
                a=j*tau/12
                shrub(x+.765*cos(a),y+.765*sin(a),.771,r(.24,.42))
            for j in range(5):
                a=j*tau/5
                shrub(x+.41*cos(a),y+.41*sin(a),.779,r(.81,1.14),True)
        # Trees and mixed planting drape over the rigid edges of the strip.
        for cy,d in [(-168,133),(-393,273),(-618,122)]:
            for y in grid(round(d/1.05),d,cy):
                shrub(s*r(27,28),y,1.06,r(.56,1.04))
                shrub(s*r(28.63,31.83),y,.43,r(.63,1.82))
            for y in grid(round(d/1.45),d,cy):shrub(s*r(32.2,34.72),y,.44,r(.75,1.53))
            for y in grid(round(d/3.96),d,cy):
                b.box(stone,s*26.14,y,.138,.32,3.85,.41)
                b.box(pave2,s*26.14,y,.546,.36,3.89,.053)
            for y in grid(round(d/25),d,cy):
                flowerbed(s*28.68,y,.45,9.6,pink)
        for y in grid(27,62,-726):
            shrub(s*r(29,32),y,.21,r(.74,1.48))
        for y in grid(19,63,-757):
            for x in (32,36,38):shrub(x*s,y,.15,r(.84,2.18))
        for y in grid(23,31,-29):
            shrub(46.95*s,y,.628,.78)
            shrub(59.82*s,y,.633,.76)
        for x in [49,58]:
            for y in (-21,-37):lawn(s*x,y,.645,5.17,11.85)
        for y in grid(7,35,-30):
            shrub(48*s,y,.635,1.18)
            shrub(57*s,y,.635,1.04)
        for y in [-82,-69,-53]:
            b.box(cream,s*51.51,y,.2,8,2.32,.56)
            b.box(plant,s*51.51,y,.765,7.78,2.19,.23)
            for x in grid(8,7.66,51.51*s):shrub(x,y,.963,.89)
        for x,y,w,d in [(122*s,-399,72,51),(120*s,-485,74,17),(120*s,-312,74,14),(223*s,-31,127,103),(330*s,-286,37,133),(197*s,40,69,16)]:
            for j in range(31):
                X=x+r(-w*.4,w*.4);Y=y+r(-d*.4,d*.4)
                if abs(Y+399)<21 and abs(abs(X)-121)<24:continue
                shrub(X,Y,.16,r(.92,2.32))
    # Perimeter of stadium including tree line behind the eastern stand.
    for x in grid(42,198,412):
        for i in range(2):tree(x,-796-.27*(x-385)+r(-18,7),.07,r(.89,1.52),-1)
    for x in [492,506,592]:
        for y in grid(24,167,-673):tree(x+r(-3,3),y,.11,r(.98,1.48),-1)
    for y in grid(19,106,-695):
        tree(322,y,.18,.96,-1)
    b.done("树池压顶 · 宿根花境")
