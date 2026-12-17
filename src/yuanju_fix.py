# SPDX-FileCopyrightText: 2026 NiceAsiv
# SPDX-License-Identifier: GPL-3.0-or-later
"""7 号源居楼 · folded teaching block and courtyards.

Local metres agree with south_extra._yuanju_architecture. The school plan and
orbital view show a reverse Z with a large north court and a narrow south slot.
The ends of the angled bar, landings and core widths are fitted to the 00:22–25
aerial and north photos. No orthophoto or other map imagery is used as texture.
The narrow outdoor bridge on the west is separate from the internal route.
"""
from materials import *
from geometry import collections as scene_groups
from south_extra import frame, zinc, zinc_edge, sedum
from arbor import broadleaf
from planting import crown

ORIGIN = (-214.5, -235.7, 0)
STUDIO = frame(29.67, 45.46, .518)
# A single continuous Z section from the low south wing through the studio
# into the north hall. Its re-entrant edges leave both courtyards open.
SPINE = [(.56,.51),(35.46,.51),(35.46,15.11),(15.69,15.11),
         (15.69,27.85),(52.43,48.81),(56.68,48.81),(56.68,87.48),
         (.52,87.48),(.52,67.11),(39.92,67.11),(39.92,61.23),
         (6.97,42.36),(4.83,40.95),(4.83,28.69),(.56,28.69)]
SW = [(.04,14.91),(15.95,14.91),(15.95,27.99),(7.19,42.60),
      (4.68,41.03),(4.68,28.77),(.04,28.77)]
NE = [(39.75,60.98),(52.13,48.31),(56.91,48.31),(56.91,67.21),(39.75,67.21)]


def _slab(b, material, boundary, bottom, depth):
    """Closed mesh including the concave returns of the floor plate."""
    n = len(boundary)
    verts = [(x,y,z) for z in (bottom,bottom+depth) for x,y in boundary]
    tris = tessellate_polygon([[Vector(p) for p in verts[:n]]])
    faces = []
    for i,j,k in tris:
        x,y = boundary[i]
        u,v = boundary[j]
        a,c = boundary[k]
        if (u-x)*(c-y) < (v-y)*(a-x):
            j,k = k,j
        faces.extend(((k,j,i),(i+n,j+n,k+n)))
    for i in range(n):
        j = (i+1)%n
        faces.append((i,j,n+j,n+i))
    b.geom(material,verts,faces)


def _facade(b, p, q, floors, wall, *, narrow=False, base=.27):
    """CCW perimeter, exposed returns only. Deep vertical fins outside glazing."""
    a = atan2(q[1]-p[1],q[0]-p[0])
    f = frame(*p,a)
    span = hypot(q[0]-p[0],q[1]-p[1])
    bays = max(1,round(span/(2.15 if narrow else 3.84)))
    step = span/bays
    def rib(m,u,z,w,thick,h,v):
        b.box(m,*f(u,v),z,w,thick,h,a)
    levels = [base]+[4.60+4.32*i for i in range(floors)]
    for k,(z,h) in enumerate(zip(levels,levels[1:])):
        for i in range(bays):
            u = step*(i+.5)
            panes = 2 if step<3 else 3
            for j,t in enumerate(grid(panes,step,u)):
                window = pane(.46) if k and j!=0 else glasses[(k+i+2)%4]
                rib(window,t,z+.11,step/panes-.035,.11,h-z-.22,.05)
                rib(dark,t-step/(2*panes),z+.08,.063,.19,h-z-.12,-.014)
            rib(zinc_edge,u,h-.95,step,.18,.092,-.06)
            if k:
                rib(wall,u,z,step,.29,.78,-.088)
                rib(museum,u,z+.773,step,.39,.069,-.14)
                rib(wall,step*i+.14,z,.362,.54,h-z,-.158)
                rib(slate,step*i+.321,z,.025,.56,h-z,-.16)
            else:
                rib(zinc_edge,step*i+.067,z,.155,.33,h-z,-.101)
                rib(museum,u,2.98,step,.19,.062,-.041)
        rib(zinc_edge,span/2,h-.23,span,.412,.23,-.099)
    rib(wall,span-.14,4.6,.339,.55,levels[-1]-4.6,-.159)
    rib(wall,span/2,levels[-1]-.024,span,.51,1.01,-.117)
    rib(cap(museum),span/2,levels[-1]+.986,span+.067,.629,.092,-.11)


def _rail(b,p,q,z,height=1.09):
    length = hypot(q[0]-p[0],q[1]-p[1])
    n = max(1,round(length/1.45))
    for k in range(n+1):
        t = k/n
        b.box(zinc_edge,p[0]+t*(q[0]-p[0]),p[1]+t*(q[1]-p[1]),z,
              .055,.055,height)
    for h in (.13,.57,height):
        b.strip(cap(museum) if h==height else zinc_edge,p,q,z+h,.075,.062)


def _structure(b,stonework,terracotta):
    # Shared footings and three floors turn twice without a gap. The southern
    # roof at 13.24 m is the studio's third upper-level landing.
    _slab(b,ash,SPINE,.146,.234)
    for z in (4.60,8.92,13.24):
        _slab(b,zinc_edge,SPINE,z-.284,.263)
    for boundary,top in ((SW,13.24),(NE,17.56)):
        _slab(b,glasses[0],boundary,.258,top-.301)
        _slab(b,cap(terracotta),boundary,top-.027,.164)
    # Link south terrace to the southwest end face of the diagonal studio.
    _facade(b,(15.95,15.52),(15.95,27.51),3,zinc)
    _facade(b,(7.19,42.60),(4.68,41.03),3,stonework,narrow=True)
    _facade(b,(4.68,41.03),(4.68,29.1),3,zinc)
    # Lift landing and return of the four-storey gallery at the east road.
    _facade(b,(52.53,48.31),(56.91,48.31),4,stonework,narrow=True)
    _facade(b,(56.91,48.31),(56.91,66.69),4,stonework)
    _facade(b,(39.75,66.65),(39.75,61.25),4,stonework,narrow=True)
    for z in (4.6,8.92,13.24,17.56):
        _slab(b,zinc_edge,NE,z-.338,.24)
    # Stone piers unify the two transitions at the hinge. Keep the open
    # bridge visible to its orange door at x=2.99 in the western courtyard.
    for x,y,h in [(5.04,40.58,13.24),(15.45,27.5,13.24),
                  (40.11,65.11,17.56),(56.34,48.97,17.56),(56.28,66.03,17.56)]:
        b.box(ash,x,y,.203,.61,.67,4.397)
        b.box(stonework,x,y,4.6,1.28,1.35,h-3.58)
        b.box(cap(museum),x,y,h+1.02,1.32,1.389,.099)
    # A re-entrant passage under the southwest roof connects to the bridge.
    b.box(zinc_edge,3,29.41,4.259,3.75,2.18,.301)
    b.box(cap(terracotta),3,29.41,4.558,3.71,2.19,.097)
    for y in (28.91,30.48):
        b.box(slate,4.52,y,4.65,.26,.16,3.24)
    b.box(museum,4.54,29.68,7.81,.66,1.87,.21)
    _rail(b,(4.68,29.35),(4.68,40.42),13.45,.95)
    _rail(b,(39.81,61.66),(39.81,66.42),17.78,.89)


def _roof(b,stonework,terracotta,fin,ice):
    # East service core rises continuously from the dark base. The roof is
    # set back from the facade with a glazed stair monitor and exhaust grille.
    b.box(stonework,53.66,59.97,.227,6.32,9.43,20.48)
    b.box(cap(museum),53.66,59.97,20.702,6.46,9.71,.19)
    b.box(zinc_edge,57.002,60.19,.265,.613,3.206,19.67)
    for j in range(4):
        z=1.09+j*4.32
        b.box(glasses[2],57.318,60.19,z,.15,2.92,3.23)
        for y in grid(4,3.21,60.18):
            b.box(museum,57.391,y,z,.13,.081,3.27)
        b.box(stonework,57.28,60.19,z+3.249,.33,3.38,1.045)
    for y in (58.59,61.79):
        b.box(stonework,57.07,y,.34,.941,.402,19.51)
    b.box(glasses[0],57.02,60.21,17.71,.383,3.51,2.06)
    for i in range(9):
        b.box(zinc,57.353,60.21,17.824+i*.216,.362,3.33,.121)
    b.box(cap(museum),57.11,60.16,19.84,1.133,3.79,.153)
    # Overlapping short corner returns let daylight through the recessed
    # roof edge while maintaining the outline of the white concrete crown.
    for p,q in [((39.76,66.31),(49.46,66.31)),((49.46,66.31),(49.46,61.26)),
                ((49.46,61.26),(46.22,61.26)),((50.52,54.15),(56.54,54.15)),
                ((5.66,31.62),(5.66,38.41))]:
        z = 17.66 if p[0]>20 else 13.34
        b.strip(stonework,p,q,z,.339,.947)
        b.strip(cap(museum),p,q,z+.937,.399,.085)
    # A small roof lantern, vents and a lintel over the stair door.
    for x,y,z in [(44.45,64.74,17.697),(52.98,52.08,17.697),(8.1,31.31,13.377)]:
        b.box(zinc_edge,x,y,z,3.37,1.76,.46)
        for t in grid(5,3.22,x):
            b.box(cap(ice),t,y,z+.459,.603,1.592,.067)
    for x in (52.01,53.66,55.31):
        b.box(slate,x,60.13,20.891,1.44,2.19,.49)
        for y in (59.64,60.64):
            b.pole(zinc_edge,x,y,21.38,.459,.109,n=16)
            for k in range(6):
                phi=k*tau/6
                b.box(museum,x+.211*cos(phi),y+.211*sin(phi),21.49,.341,.131,.035,phi+.18)
    # Tall terminal on the south bar and the two lift heads on the north.
    for x,y,z,h in [(30.41,8.67,13.334,10.75),(12.049,75.16,17.654,4.96),
                    (44.951,75.16,17.654,4.96)]:
        for s in (-1,1):
            b.box(ice,x,y+1.484*s,z,3.33,.117,h-1.658)
            for u in grid(6,3.52,x):
                b.box(zinc_edge,u,y+s*1.547,z,.067,.103,h-1.641)
            b.box(zinc_edge,x,y+s*1.672,z+h-1.603,3.96,.359,.176)
        b.box(cap(museum),x,y,z+h+.16,4.069,3.59,.125)
    # Shear wall around the service lift, visible above south-facing screen.
    b.box(zinc,30.41,8.67,.22,4.021,3.316,13.17)
    b.box(cap(terracotta),10.36,27.41,13.379,7.92,2.107,.045)
    for t in (8.02,9.27,10.49,11.72,12.95):
        b.box(ash,t,27.41,13.423,.025,2.06,.016)
    for x,y in ((11.34,30.62),(9.12,33.2)):
        b.box(ash,x,y,13.377,2.69,1.115,.26)
        b.box(cap(sedum),x,y,13.631,2.535,.98,.236)
    # Horizontal reveals, tall orange anodised shutters and guard rails.
    for a,p,bays in [
        (pi,(57,88),[(13.62,3.51,0),(18.19,3.61,0),(37.13,3.69,2),(41.86,3.68,2)]),
        (0,(0,0),[(7.78,3.83,0),(12.8,3.63,0)]),
        (.518,STUDIO(-21.735,-8.78),[(.67+4.213*(k+.5),3.172,0 if k<3 else 2)
                                        for k in (1,2,7,8)])]:
        f=frame(*p,a)
        for t,w,row in bays:
            z=5.6+row*4.32
            for u in grid(2,w,t):
                for k in grid(6,1.047,u):
                    b.box(fin,*f(k,-.471),z,.093,.072,2.831,a-.24)
            b.box(museum,*f(t,-.639),z+.924,w,.061,.065,a)
            b.box(zinc_edge,*f(t,-.586),z-.081,w+.087,.29,.093,a)


def _solar_and_trusses(b,cell,ice):
    """Long dark arrays, notched around existing lift heads. Local +v is north."""
    def band(f,a,width,depth,n,m,cores):
        def box(material,x,y,z,w,d,h):
            b.box(material,*f(x,y),z,w,d,h,a)
        def cut(x,y,hw,hd):
            return any(abs(x-u)<2.08+hw and abs(y-v)<1.87+hd for u,v in cores)
        # The central steel table is already present. Extend its two ends
        # on short roof stools rather than resting panels on the parapet.
        for s in (-1,1):
            for x in (width*.337,width*.474):
                for y in (-depth*.39,depth*.39):
                    if cut(s*x,y,.13,.13):
                        continue
                    box(museum,s*x,y,17.61,.191,.192,2.886)
                    box(zinc_edge,s*x,y,20.463,.422,.433,.174)
            box(zinc_edge,0,s*depth*.5,20.36,width+.18,.164,.413)
            box(cap(museum),0,s*depth*.5,20.77,width+.21,.19,.061)
            box(zinc_edge,s*width*.5,0,20.37,.181,depth,.414)
        dx,dy=width/n,depth/m
        for j,y in enumerate(grid(m,depth)):
            for i,x in enumerate(grid(n,width)):
                if cut(x,y,dx*.5,dy*.5):
                    continue
                box(zinc_edge,x,y,20.618,dx,dy,.099)
                box(cap(cell[(i+j)%3]),x,y,20.714,dx-.037,dy-.047,.067)
            box(museum,0,y-dy/2,20.527,width,.098,.102)
    band(frame(28.5,76.16,0),0,51.46,10.13,39,8,[(-16.451,-1),(16.451,-1)])
    band(frame(*STUDIO(0,3.98),.518),.518,39.56,6.92,31,5,[])
    # Southern half of the diagonal bar. Three square roof lights have
    # pyramid glazing, low flashed curbs and visible cross mullions. Short
    # triangular steel trusses occupy the bays between the glazed openings.
    def beam(p,q,w,material=white):
        b.line(cap(material),(*STUDIO(*p[:2]),p[2]),(*STUDIO(*q[:2]),q[2]),w)
    for u in (-5.46,1.69,8.86):
        b.box(zinc_edge,*STUDIO(u,-4.71),17.659,3.72,3.72,1.297,.518)
        b.box(cap(museum),*STUDIO(u,-4.71),18.944,3.845,3.845,.134,.518)
        ring=[(u+dx,-4.71+dy,19.081) for dx,dy in
              ((-1.73,-1.73),(1.73,-1.73),(1.73,1.73),(-1.73,1.73))]
        peak=(u,-4.71,19.475)
        for p,q in zip(ring,ring[1:]+ring[:1]):
            b.poly(cap(ice),[(*STUDIO(x,y),z) for x,y,z in (p,q,peak)])
            beam(p,peak,.062,museum)
            beam(((p[0]+q[0])*.5,(p[1]+q[1])*.5,p[2]),peak,.049)
    for lo,hi in ((-8.71,-7.59),(-3.27,-.53),(3.91,6.64),(11.07,13.84)):
        for y,z in [(-7.53,18.26),(-4.13,19.82),(-.73,18.26)]:
            beam((lo,y,z),(hi,y,z),.113,museum)
        for u in grid(2 if hi-lo<2 else 3,hi-lo,(lo+hi)/2):
            ridge=(u,-4.13,19.82)
            beam((u,-7.53,18.26),(u,-.73,18.26),.131)
            beam((u,-4.13,18.26),ridge,.087)
            for s in (-1,1):
                v=-4.13+s*3.4
                beam((u,v,17.63),(u,v,18.26),.16,museum)
                beam((u,v,18.26),ridge,.155)
                beam((u,-4.13,18.26),(u,-4.13+s*1.70,19.04),.092)


def _atrium(b,cell):
    """Continuous east roof from the south entrance to the northeast hinge."""
    # The south-side aerial shows a wedge of blue glass running right up
    # to the rotated facade. The blue glass joins both arms of the south wing.
    # A single folded roof butting both legs of the L. The long edge follows
    # the studio with about 3.6 m of open daylight between the two facades.
    xl,xr = 15.71,57.015
    xstep,ystep = 35.73,15.31
    y0 = .179
    def limit(x):
        return .57*x+14.34
    y1=limit(xr)
    def top(x,y):
        return 6.21+.019*(xr-x)+.031*(y-y0)
    def pt(x,y):
        return x,y,top(x,y)
    outline=[(xstep,y0),(xr,y0),(xr,y1),(xl,limit(xl)),(xl,ystep),(xstep,ystep)]
    for i,p in enumerate(outline):
        q=outline[(i+1)%len(outline)]
        b.line(cap(zinc_edge),pt(*p),pt(*q),.28,.19)
        if i>=3:
            continue
        L=hypot(q[0]-p[0],q[1]-p[1])
        count=round(L/1.34)
        for j in range(count):
            def point(t):
                return (p[0]+t*(q[0]-p[0]),p[1]+t*(q[1]-p[1]))
            a,c=point(j/count),point((j+1)/count)
            b.poly(glasses[2 if j%4 else 0],[(*a,.214),(*c,.214),pt(*c),pt(*a)])
            b.line(zinc_edge,(*a,.185),pt(*a),.133,.146)
        for z in (.29,3.61,5.136):
            b.strip(zinc_edge,p,q,z,.192,.109)
    # Clip each rectangular panel to the long oblique edge. The narrow ribs
    # follow the same plane as the glass and avoid coplanar floating strips.
    for start,end,bottom,n in ((xl,xstep,ystep,16),(xstep,xr,y0,17)):
        dy=(ystep-y0)/10
        for k in range(n):
            x=start+(end-start)*k/n
            u=start+(end-start)*(k+1)/n
            b.line(cap(museum),pt(x,bottom),pt(x,limit(x)),.058,.063)
            for j in range(math.ceil((limit(u)-bottom)/dy)):
                v,w=bottom+j*dy,bottom+(j+1)*dy
                if limit(u)-v<.002:
                    continue
                left=max(x,(v-14.34)/.57)
                points=[pt(left,v),pt(u,v),pt(u,min(w,limit(u)))]
                if limit(x)<w<limit(u):
                    points.append(pt((w-14.34)/.57,w))
                if limit(x)>v:
                    points.append(pt(x,min(w,limit(x))))
                b.poly(cap(cell[(k*7+j)%len(cell)]),points)
                if j:
                    b.line(cap(museum),pt(left,v),pt(u,v),.052,.062)
    # The four original ground-level trees now form a shaded indoor garden.
    # Limit only these instances, not their shared mesh or any exterior tree.
    for ob in scene_groups['24  源居楼 · 西梧桐路'].objects:
        if ob.type!='MESH' or not ob.data.name.startswith(('乔木 ·','冬枝 ·')):
            continue
        x,y,z=ob.location
        if abs(z-.532)<.01 and 19<x-ORIGIN[0]<36 and 19<y-ORIGIN[1]<27:
            ob.scale=(.34,.34,.384)
    b.strip(zinc_edge,(49.47,44.72),(53.45,49.99),4.24,4.47,.378)
    # A short landing below the studio windows overlooks the southern court.
    _rail(b,(48.12,45.96),(50.77,49.55),4.618)


def _gardens(b,terracotta):
    # Ground level in local coordinates. The existing four tree beds, north
    # cycle shelter and gate steps are kept, leaving the central walks clear.
    rng=random.Random(9231)
    def bed(x,y,w,d,angle=0):
        b.box(ash,x,y,.172,w,d,.151,angle)
        b.box(turf,x,y,.319,w-.204,d-.19,.074,angle)
    def hedge(p,q,spacing=.61):
        n=max(1,round(hypot(q[0]-p[0],q[1]-p[1])/spacing))
        for t in grid(n,1,.5):
            x=p[0]+t*(q[0]-p[0])
            y=p[1]+t*(q[1]-p[1])
            h=rng.uniform(.31,.56)
            crown(b,rng.choice(leaves[:5]),x,y,.404+h*.49,.403,.39,h,7,.171)
    def specimen(x,y,scale,i,street=False):
        px,py=x+ORIGIN[0],y+ORIGIN[1]
        width=scale*(.68 if street else .91)
        repeat(broadleaf(i),px,py,.365,rng.uniform(0,tau),(width,width,scale))
    def bench(x,y,a):
        f=frame(x,y,a)
        for t in (-1,1):
            b.box(ash,*f(.969*t,0),.187,.167,.558,.384,a)
        for v in grid(4,.577):
            b.box(cap(terracotta),*f(0,v),.57,2.642,.122,.078,a)
    # North triangle, with the south slot kept clear for the paved walk.
    for x,y,w,d in [(10.83,49.12,7.45,3.31),(32.69,62.18,3.76,2.92),
                    (23.87,55.17,3.79,2.79),(14.15,61.48,7.92,2.77)]:
        bed(x,y,w,d)
        hedge((x-w*.419,y-d*.28),(x+w*.419,y-d*.28))
    specimen(10.37,49.17,.823,4)
    specimen(32.88,61.9,.669,1)
    specimen(23.97,55.37,.667,7)
    specimen(14.12,61.48,.84,2)
    for i in range(24):
        x=17.21+i*1.304
        b.box(cap(terracotta),x,16.38+.57*x,.186,1.485,2.235,.058,.518)
    for x,y,a in [(12.7,51.37,0),(19.28,55.63,pi/2),(23.22,57.35,0),
                  (19.11,28.23,.518),(32.21,35.69,.518),(40.07,40.19,.518)]:
        bench(x,y,a)
    for u in grid(23,31.57,23.45):
        b.box(cap(terracotta),u,64.79,.185,1.354,2.389,.061)
    # Eastern tree row at the edge of the pavement. Stop short of the cycle
    # parking approach and two pedestrian entries at the corners.
    for lo,hi in ((3.3,38.9),(43.32,63.47),(68.71,86.4)):
        bed(58.93,(lo+hi)*.5,1.52,hi-lo)
        hedge((58.54,lo+.28),(58.54,hi-.28),.79)
        for k,v in enumerate(grid(round((hi-lo)/6.03),hi-lo,(lo+hi)/2)):
            specimen(59.08,v,rng.uniform(.628,.923),[20,0,3,7][k%4],True)
            b.pole(cream,59.08,v,.381,.106,1.171,.082,9)
    for x,w in [(7.37,13.63),(31.29,9.63),(46.61,16.38)]:
        bed(x,-2.18,w,2.14)
        hedge((x-w*.459,-2.51),(x+w*.459,-2.51))
    for a,c in ((4.28,9.99),(29.58,35.27),(38.26,43.53),(46.63,52.09)):
        bed((a+c)*.5,-5.86,c-a,1.751)
        hedge((a+.23,-5.84),(c-.23,-5.84))
    # Slim trees along the west service lane, setback between the blocks.
    for x,a,c in ((-1.06,2.11,25.55),(.39,31.54,62.91),(-1.06,68.72,86.54)):
        bed(x,(a+c)*.5,.984,c-a)
        for y in grid(round((c-a)/7.35),c-a,(a+c)*.5):
            s=rng.uniform(.53,.67)
            repeat(broadleaf(20),ORIGIN[0]+x,ORIGIN[1]+y,.367,rng.uniform(0,tau),
                   (.212,.226,s))
    for x,y in [(17.69,52.17),(32,58.67),(26.96,30.69),(38.51,37.27),
                (57.99,40.51),(58.39,67.22),(14.28,-2.79),(25.96,-2.79)]:
        b.pole(zinc_edge,x,y,.18,.083,.827,n=8)
        b.pole(light,x,y,1.007,.088,.109,n=8)
        b.pole(cap(zinc_edge),x,y,1.116,.101,.034,n=8)


def connect_yuanju():
    """Build after south_extra.housing without disturbing later random streams."""
    state=random.getstate()
    try:
        random.seed(72104)
        layer('24  源居楼 · 西梧桐路')
        stonework=mat('源居楼 · 夹心预制混凝土','C4C2BA',.65,texture=.83,bump=.002)
        terracotta=mat('源居楼 · 通廊红褐铺面','926D62',.72,texture=1.6,wet=True)
        fin=mat('源居楼 · 橘红铝翅片','E17C2F',.389,.28,.04*L,'FF9545')
        ice=mat('源居楼 · 玻璃井道','49727B',.134,.39,.077*L,'BDD7D9')
        cell=[mat('源居楼 · 层压光伏板 '+c,c,.186,.41) for c in ('273C55','304762','2B425A')]
        b=Batch()
        _structure(b,stonework,terracotta)
        ob=b.done('源居楼 · 7号楼连续折板与双院联廊',ORIGIN)
        ob['依据']='校图与卫星视图的反Z形、南侧航拍、北侧实景和 OSM 270 外轮廓。连接进深和各层位置据图估计'
        _roof(b,stonework,terracotta,fin,ice)
        b.done('源居楼 · 屋面交通核与折边百叶',ORIGIN)
        _solar_and_trusses(b,cell,ice)
        b.done('源居楼 · 长条光伏与三角桁架方天窗',ORIGIN)
        _atrium(b,cell)
        b.done('源居楼 · 东南斜向光伏采光廊',ORIGIN)
        layer('38  源居楼 · 庭院与沿街种植')
        _gardens(b,terracotta)
        b.done('源居楼 · 双庭树池、长凳与街道绿带',ORIGIN)
    finally:
        random.setstate(state)
