# SPDX-FileCopyrightText: 2026 NiceAsiv
# SPDX-License-Identifier: GPL-3.0-or-later
"""Photo-based entrance details for the three red-roofed colleges.

The door datum is the same as college.portico. X is viewer-right, negative
Y is outside. All dimensions are model estimates, in metres. Call build()
once after site planting. Existing four-column frames and fasciae stay put.
"""
from math import cos, sin, pi
from functools import lru_cache
import geometry
from geometry import Batch, grid, layer, scene
from materials import (mat, cap, ivory, cream, stone, ash, slate, black, bronze,
                       dark, light, NIGHT, GOLD, SNOW)


# All attachment transforms are taken from the actual entrance object.
GATES = (
    ('敏行楼', '四柱门廊与玻璃大厅', 17.33, 26.39),
    ('力行楼', '四方柱、26 道石材拼接与门厅', 17.84, 24.68),
    ('躬行楼', '四柱门廊与玻璃大厅', 18.12, 23.66),
)


@lru_cache(None)
def _finish():
    return (
        mat('门厅 · 浅砂岩分缝板','D8CABB',.67,texture=1.57,bump=.0014),
        mat('门厅 · 暖灰阴缝','796D61',.77),
        mat('门厅 · 静蓝反射玻璃','365768',.087,.69),
        mat('门厅 · 深色门玻璃','162631',.14,.48),
        mat('门厅 · 氟碳铝型材','283137',.39,.54),
        mat('门厅 · 拉丝铜把手','B49060',.23,.67),
        mat('门厅 · 灰米色火烧面','A99D8D',.71,texture=2.9,wet=True,bump=.003),
        mat('门厅 · 反光腰带','9CADAD',.34,.28),
    )


def _frame_only(ob):
    # Batch.box emits the lower face first. In both V4 porticos the very
    # first wide box extending beyond local Y=4 is the old lobby backing.
    # Keep the preceding piers, plaques, fascia and soffit. No face numbers
    # are hardcoded: the anonymised version has fewer vertices.
    me=ob.data
    assert me.users==1 and not me.shape_keys,ob.name
    verts=[tuple(v.co) for v in me.vertices]
    faces=[];indices=[]
    for p in me.polygons:
        face=tuple(p.vertices)
        if len(face)==4:
            x,y,z=zip(*(verts[k] for k in face))
            if min(y)>0 and max(y)>4 and max(x)-min(x)>23 and max(z)<.21:
                cut=min(face)
                break
        faces.append(face);indices.append(p.material_index)
    else:
        raise ValueError('未识别旧门厅边界 '+ob.name)
    assert faces and max(max(f) for f in faces)==cut-1 and .1<min(z)<.19
    mats=list(me.materials)
    me.clear_geometry()
    me.from_pydata(verts[:cut],[],faces)
    if not me.materials:
        for m in mats:me.materials.append(m)
    assert len(me.materials)==len(mats)
    me.polygons.foreach_set('material_index',indices)
    me.update()


def _facing(b,m,x,y,z,w,h):
    b.poly(m,[(x-w/2,y,z),(x+w/2,y,z),(x+w/2,y,z+h),(x-w/2,y,z+h)])


def _window(b,x,bottom,w,h,cols,rows,depth=.48,bands=False):
    stone0,joint,glass,_,metal,*_=_finish()
    # Three levels of reveal and a real sill casting a shadow down the wall.
    b.box(metal,x,depth+.063,bottom,w+.17,.116,h)
    for u in (-1,1):
        b.box(stone0,x+u*(w/2+.107),depth-.121,bottom,.124,.446,h)
        b.box(joint,x+u*(w/2+.028),depth-.038,bottom,.048,.125,h)
    for i in range(cols):
        X=x-w/2+w*(i+.5)/cols
        for j in range(rows):
            z=bottom+h*j/rows
            _facing(b,glass,X,depth,z+.026,w/cols-.051,h/rows-.052)
    for i in range(1,cols):
        b.box(metal,x-w/2+w*i/cols,depth-.043,bottom,.061,.111,h)
    for j in range(1,rows):
        b.box(metal,x,depth-.055,bottom+h*j/rows-.034,w,.139,.068)
    b.box(cap(stone0),x,depth-.138,bottom-.156,w+.39,.594,.154)
    b.box(ash,x,depth-.32,bottom-.211,w+.29,.121,.048)
    if bands:
        for z in (bottom+h/3,bottom+2*h/3):
            b.box(bronze,x,depth-.114,z-.35,w+.17,.256,.69)
            b.box(dark,x,depth-.25,z-.29,w+.13,.031,.063)
            b.box(cap(slate),x,depth-.25,z+.28,w+.16,.068,.092)


def _doors(b,x,width,z,y,top,n):
    """Paired leaves, fixed transom, recessed jambs, pulls and kick plates."""
    stone0,joint,_,glass,metal,handle,_,safety=_finish()
    b.box(black,x,y+.09,z,width+.083,.141,top-z)
    for side in (-1,1):
        b.box(metal,x+side*(width/2+.064),y-.219,z,.14,.542,top-z)
        b.box(joint,x+side*(width/2+.17),y-.236,z,.064,.608,top-z)
    b.box(metal,x,y-.221,top-.12,width+.20,.579,.12)
    b.box(light if NIGHT or GOLD else ivory,x,y-.251,top-.143,width*.83,.091,.022)
    w=width/n
    for i,u in enumerate(grid(n,width,x)):
        _facing(b,glass,u,y,z+.17,w-.105,2.62)
        _facing(b,glass,u,y,z+2.91,w-.105,top-z-3.06)
        b.box(metal,u,y-.067,z,w-.018,.139,.176)
        b.box(metal,u,y-.057,z+2.79,w-.012,.114,.12)
        for t in (-1,1):
            b.box(metal,u+t*(w/2-.031),y-.058,z+.178,.054,.129,top-z-.30)
        _facing(b,safety,u,y-.008,z+1.066,w-.139,.059)
        j=u+(1 if i%2==0 else -1)*(w/2-.17)
        b.pole(handle,j,y-.212,z+.65,.027,1.3,n=10)
        for h in (.765,1.835):
            b.box(handle,j,y-.126,z+h,.06,.165,.06)
    for t in (-1,1):
        X=x+t*(width/2+.312)
        b.box(metal,X,y-.574,z+1.21,.186,.089,.296)
        b.box(handle,X,y-.629,z+1.244,.137,.032,.207)


def _arch(b,x,w,centre):
    # Three shallow segmental soffits behind the freestanding piers, as in
    # the snowy courtyard photograph. The arch ends sit on dressed jambs.
    stone0,joint,*_=_finish()
    for i in range(18):
        def end(j):
            u=j/9-1
            return x+u*w/2,3.38+.68*(1-u*u)
        x0,z0=end(i);x1,z1=end(i+1)
        b.poly(stone0,[(x0,-.202,z0),(x1,-.202,z1),(x1,-.202,4.82),(x0,-.202,4.82)])
        b.poly(cream,[(x0,-.202,z0),(x0,.57,z0),(x1,.57,z1),(x1,-.202,z1)])
        b.line(ash,(x0,-.223,z0+.077),(x1,-.223,z1+.077),.056,.105)
        if i%3==0:b.box(joint,x0,-.211,z0+.145,.023,.029,4.68-z0)
    b.box(stone,x,-.255,3.97,.372,.237,.795)
    for t in (-1,1):
        u=x+t*(w/2+.272)
        b.box(stone0,u,.166,.272,.544,.766,4.61)
        b.box(cream,u,.136,3.284,.693,.829,.137)
        b.box(ash,u,.125,.26,.664,.84,.406)
    _doors(b,x,5.06 if centre else 3.87,.282,.541,3.48,4 if centre else 2)
    if not centre:
        for t in (-1,1):
            _window(b,x+t*2.56,.584,.59,2.58,1,2,.516)


def _minxing(b):
    facing,joint,*_=_finish()
    b.box(joint,0,.792,.19,27.23,.313,20.09)
    for x in (-8.56,0,8.56):
        _arch(b,x,6.96,not x)
    for x in (-12.91,-4.28,4.28,12.91):
        b.box(facing,x,.222,.253,1.09,.881,17.17)
        for t in (-1,1):b.box(cream,x+t*.531,-.235,.49,.09,.103,16.74)
        b.box(cap(cream),x,.239,16.8,1.31,1.044,.24)
    for x in (-8.56,0,8.56):
        _window(b,x,5.16,6.91,11.94,3,6,.436,True)
    b.box(facing,0,.041,4.82,27.14,.641,.267)
    b.box(cap(ivory),0,-.092,5.06,27.2,.783,.12)


def _tall_hall(b,number,top):
    facing,joint,glass,_,metal,*_=_finish()
    front=number==2
    width=33.49 if front else 27.06
    high=26.07 if front else 25.65
    # Sunk glass is in front of the pre-existing recessed academic facade,
    # behind the pilaster faces, and well behind the four freestanding piers.
    b.box(joint,0,.936,.166,width,.26,high-.166)
    for t in (-1,1):
        b.box(facing,t*(width/2-.137),1.267,.195,.27,1.92,high-.22)
    # The uninterrupted central window has six vertical lights. Side lights
    # on Gongxing are separated by much wider ashlar pilasters.
    mid=2.72 if front else 2.94
    inner=5.79 if front else 5.88
    outer=9.045 if front else 9.93
    W=1.74 if front else 1.63
    _window(b,0,5.23,2*mid,top-5.51,6,9 if front else 10,.545)
    _doors(b,0,5.31 if front else 5.63,.644,.744,4.345,4)
    for t in (-1,1):
        for x in (inner,outer):
            _window(b,t*x,5.23,W,top-5.56,2,6,.482,x==outer or front)
            _window(b,t*x,.934,W,3.198,2,2,.511)
    # Full depth ribs, layered reveals, plinths, returned caps and joints.
    piers=[(mid+.176,inner-W/2-.174),
           (inner+W/2+.174,outer-W/2-.174),
           (outer+W/2+.174,12.11 if front else width/2-.22)]
    if front:
        for t in (-1,1):
            _window(b,t*13.78,.941,1.777,3.17,2,2,.51)
            _window(b,t*13.78,5.24,1.777,12.2,2,6,.51,True)
        piers.extend(((12.11,12.716),(14.85,width/2-.22)))
    for t in (-1,1):
        for left,right in piers:
            x=t*(left+right)/2;w=right-left
            b.box(facing,x,.376,.56,w,.893,top-.56)
            b.box(cream,x,.294,.31,w+.055,.993,.441)
            b.box(cream,x,.291,top-.427,w+.11,1.064,.263)
            for sign in (-1,1):
                b.box(stone,x+sign*(w*.5-.09),-.112,.748,.108,.142,top-1.1)
            for z in grid(22,top-1.42,(top+.77)/2):
                b.box(joint,x,-.078,z,w-.206,.019,.014)
    for z,d,h,m in [(4.324,.916,.691,facing),(4.996,1.023,.12,cream),
                      (5.113,1.113,.072,cap(ivory))]:
        b.box(m,0,.231,z,width+.188,d,h)
    for x in grid(round(width/1.13),width):
        b.box(joint,x,-.239,4.329,.016,.029,.661)
    # A narrow punched row above the outer canopy; no second door or blind
    # glazed facade behind the row of stone piers.
    b.box(facing,0,.486,top,width,.617,high-top)
    for t in (-1,1):
        for i in range(5):
            _window(b,t*(3.885+1.779*i),high-3.68,1.036,1.91,1,2,.113)
    _window(b,0,high-3.68,5.563,1.91,6,2,.113)
    for z,d,h in ((high-1.48,.92,.144),(high-.367,1.06,.21),(high-.144,1.15,.157)):
        b.box(cap(cream),0,.427,z,width+.28,d,h)
    for u in grid(round(width/1.46),width-.35):
        b.box(joint,u,.17,high-1.31,.013,.019,.926)


def _canopy(b,n,top,width):
    """Return edges and coursing on the original four-pier stone canopies."""
    facing,joint,_,_,metal,*_=_finish()
    if n==2:
        # The ashlar joints and staggered fascia plates are already present.
        # The photograph shows narrow bead mouldings down the four corners.
        for u in (-11.24,-3.755,3.755,11.24):
            for side in (-1,1):
                b.box(facing,u+side*.871,-2.763,1.15,.041,.045,top-1.39)
            b.box(cap(cream),u,-1.749,top-.255,1.866,2.086,.091)
        for t in (-1,1):
            b.box(facing,t*14.568,-.074,18.23,4.786,.346,.192)
        return
    face=-3.175
    for j in range(1,20):
        u=-width*.5+j*width/20
        b.box(joint,u,face-.006,top+.074,.017,.014,2.201)
    b.box(joint,0,face-.006,top+1.021,width-.045,.014,.02)
    b.box(metal,0,face-.149,top+2.23,width+.13,.338,.057)
    for side in (-1,1):
        b.box(metal,side*(width/2+.033),-.985,top+2.245,.069,4.87,.063)
        for d in (-1.961,-.676,.601):
            b.box(joint,side*(width/2+.007),d,top+.04,.017,.018,2.236)
        for offset in (.462,.161):
            u=side*offset*width
            # Only a narrow shadow joint. Tall vertical plaques remain clear.
            for z in grid(24,top-2.02,(top+1.03)/2):
                b.box(joint,u,-2.704,z,1.47,.015,.013)
                for t in (-1,1):b.box(joint,u+t*.805,-1.79,z,.015,1.79,.014)
    # Inset limestone soffit joints; avoid a second freestanding canopy.
    for u in grid(17,width-.66):
        b.box(joint,u,-1.453,top-.173,.018,3.172,.015)
    for v in (-.66,-2.39):
        b.box(joint,0,v,top-.174,width-.22,.018,.018)


def _bollard(b,x,y,z):
    """Short granite base and polished round head at the Lixing apron."""
    b.pole(ash,x,y,z,.236,.105,.183,16)
    steps=16
    points=[(x,y,z+.047)]
    for i in range(1,10):
        a=pi*(i/10-.5)
        for j in range(steps):
            angle=2*pi*j/steps
            points.append((x+.239*cos(a)*cos(angle),y+.239*cos(a)*sin(angle),
                           z+.284+.238*sin(a)))
    last=len(points);points.append((x,y,z+.522))
    tris=[]
    for j in range(steps):
        a=j+1;c=(j+1)%steps+1
        tris.append((0,c,a))
        for ring in range(8):
            u=a+steps*ring;v=c+steps*ring
            tris.append((u,v,v+steps,u+steps))
        tris.append((last,a+8*steps,c+8*steps))
    b.geom(cap(stone),points,tris)


def _threshold(b,n):
    _,joint,_,_,metal,brass,floor,_=_finish()
    if n==1:
        # Minxing has a low sill, without the raised flight at the other two.
        b.box(floor,0,-1.935,.187,26.81,5.54,.093)
        for x in (-8.56,0,8.56):
            b.box(metal,x,.313,.277,5.24 if not x else 3.97,.268,.016)
        for i in range(4):
            b.box(ash,0,-4.794-.077*i,.198,25.03,.067,.076-.018*i)
        for u in grid(21,25.2):b.plane(ash,u,-1.92,.282,.017,5.29)
        return
    # The original Lixing forecourt and bike parking are retained beyond
    # the kerb. Gongxing has an additional approach across the planting strip.
    width=26.25 if n==2 else 24.63
    b.box(floor,0,-1.562,.211,width,5.386,.429)
    for x in grid(22,width-.23):
        b.plane(ash,x,-1.675,.643,.019,5.083)
    for y in grid(6,5.083,-1.675):b.plane(ash,0,y,.645,width-.15,.017)
    b.box(metal,0,.533,.641,5.46 if n==2 else 5.74,.308,.017)
    for j in range(3):
        y=-4.51-.51*j
        h=.333-.105*j
        b.box(cap(floor),0,y,.131,width+.47*(j+1),.51,.071+h)
        b.box(cream,0,y-.241,.202+h-.038,width+.47*(j+1),.052,.039)
        for v in (.121,.174):b.plane(joint,0,y-v,.205+h,width+.44*(j+1),.019)
    depth=9.57 if n==2 else 24.36
    finish_z=.219
    b.box(floor,0,-(depth+5.781)/2,.145,14.92,depth-5.781,finish_z-.145)
    for x in grid(14,14.76):b.plane(ash,x,-(depth+5.79)/2,.224,.02,depth-5.79)
    for y in grid(round((depth-5.8)/.939),depth-5.8,-(depth+5.8)/2):
        b.plane(ash,0,y,.226,14.85,.023)
    for x in grid(4,11.14):_bollard(b,x,-7.43,.22)
    for x in grid(62,13.93):b.box(metal,x,-8.47,.217,.095,.147,.011)
    if n==2:
        for x in (-1.57,1.57):
            b.pole(brass,x,-3.32,.643,.151,.042,.089,12)
            b.pole(brass,x,-3.32,.685,.038,.827,n=12)
            b.pole(brass,x,-3.32,1.51,.062,.071,n=12)


def _walk():
    """Open the west approach through the two pre-existing planter batches.
    Clip only axis-aligned obstructions at the walk. Preserve the rest of
    each original mesh, road furniture, bike parking and planting either side.
    """
    lo,hi=-406.5,-391.5
    for ob in scene.objects:
        if ob.type!='MESH' or ob.hide_render:continue
        x,y,z=ob.location
        if (-37<x<-25 and lo<y<hi and z<1.6 and
            ob.data.name.startswith(('绿篱 · shrub','花坛 · 月季','乔木 ·','林地 ·','雪松 ·','冬枝 ·','行道树 ·'))):
            ob.hide_render=True
            ob.hide_viewport=True
    for label in ('灰白石材铺装 · 喷泉 · 风帆','树池压顶 · 宿根花境'):
        ob=scene.objects.get(label)
        if not ob:continue
        me=ob.data
        assert me.users==1 and ob.location.length<.001
        vertices=[tuple(v.co) for v in me.vertices]
        faces=[tuple(p.vertices) for p in me.polygons]
        inds=[p.material_index for p in me.polygons]
        b=Batch();b.v=vertices.copy()
        mats=list(me.materials)
        b.slots={m:i for i,m in enumerate(mats)}
        i=0;cuts=0
        while i<len(faces):
            base=faces[i][0]-3
            if len(faces[i])==4 and all(
                i+k<len(faces) and faces[i+k]==tuple(base+j for j in f)
                for k,f in enumerate(geometry.CF)):
                x,y,z=zip(*vertices[base:base+8])
                if (-35<min(x)<max(x)<-25 and min(y)<hi and max(y)>lo and
                    max(z)>.218 and max(z)<1.52 and len(set(x))==len(set(y))==2):
                    for a,c in ((min(y),lo),(hi,max(y))):
                        if c-a>.015:
                            b.box(me.materials[inds[i]],sum(x)/8,(a+c)/2,min(z),
                                  max(x)-min(x),c-a,max(z)-min(z))
                    cuts+=1;i+=6
                    continue
            b.f.append(faces[i]);b.i.append(inds[i])
            i+=1
        if cuts:
            used=sorted({j for f in b.f for j in f})
            remap={j:k for k,j in enumerate(used)}
            new_faces=[tuple(remap[j] for j in f) for f in b.f]
            me.clear_geometry();me.from_pydata([b.v[j] for j in used],[],new_faces)
            if not me.materials:
                for m in mats:me.materials.append(m)
            me.polygons.foreach_set('material_index',b.i);me.update()


def build():
    prior=geometry.group.name
    try:
        for n,(name,suffix,top,width) in enumerate(GATES,1):
            obj=scene.objects[name+' · '+suffix]
            if obj.get('entrance_detail'):continue
            layer(obj.users_collection[0].name)
            _frame_only(obj)
            b=Batch()
            if n==1:_minxing(b)
            else:_tall_hall(b,n,top)
            _canopy(b,n,top,width)
            _threshold(b,n)
            part=b.done(name+' · 主入口精修',tuple(obj.location),obj.rotation_euler.z)
            part['入口外向']=('校园南','校园西','校园东')[n-1]
            obj['entrance_detail']=part.name
        _walk()
    finally:
        layer(prior)
