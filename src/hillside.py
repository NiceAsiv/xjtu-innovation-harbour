# SPDX-FileCopyrightText: 2026 NiceAsiv
# SPDX-License-Identifier: GPL-3.0-or-later
"""情人坡 · western park between Wutong and Hongfeng Roads.
The photo-matched height is estimated. Local +Y follows the campus plan.
Call build_hill once after the base planting and before the sky/air setup.
"""
from materials import *

X0,X1,Y0,Y1=-291.5,-158.5,-90.,43.
RIDGE_Z=7.93

def _sat(x):
    return max(0.,min(1.,x))

def _fade(x):
    t=_sat(x)
    return t*t*(3.-2.*t)

def _spine(y):
    return -207.9-4.43*sin((y+35.)*.069)+.067*(y+29.)+.48*sin(y*.19)

def height(x,y):
    """World Z in metres. The grassy skirt descends into the existing verge."""
    f=_fade(min(x-X0,X1-x,y-Y0,Y1-y)/4.3)
    if f<=0:return .006
    width=(44.4 if x<_spine(y) else 35.3)*(1.+.073*sin(y*.113+.46))
    u=(x-_spine(y))/width
    v=(y+25.)/(58.6 if y<-25 else 55.)
    shape=_fade(1.-abs(v)**1.45)
    # Shoulder widens to the north. A narrow, almost level ridge rounds off
    # the junction between the long west face and the shorter steeper east.
    cross=max(0.,1.028-sqrt(u*u+.000784))
    cross*=.85+.15*_fade(cross*4.)
    fall=shape*cross
    shelf=_fade(1.-hypot((x+219.)/37.,(y+4.)/33.))
    detail=.044*sin(.47*y+.17*x)*cos(.35*x)+.019*sin(.69*x+.17*y)
    return .004+f*(.229+RIDGE_Z*fall+.62*shelf+.14*sin(y*.171)*fall+detail)

def _spur(x):
    return -51.8+.339*(x+248.)+.69*sin(x*.226-.119)+.27*cos(.547*x)

def _wear(x,y):
    # The faint, trampled crossing and the crest path use the same surface
    # as the turf, avoiding two coplanar materials flickering in flight.
    ds=abs(y-_spur(x))+.18*max(0.,-242.-x,x+207.)
    foot=_fade((1.47+.24*sin(.77*x)+.22*sin(.17*x)-ds)/1.02)
    foot*=_fade((x+251.)/12.)*_fade((-202.-x)/5.)
    distance=abs(x-_spine(y)-.48*sin(y*.296)-.19*sin(y*.827))
    rd=_fade((1.69+.38*sin(y*.151)+.2*sin(.954*y)-distance)/1.26)
    rd*=_fade((y+73.)/9.)*_fade((24.-y)/14.)
    return max(rd*.88,foot)

def _terrain():
    if SNOW:
        land=snow.copy();land.name='情人坡 · 覆雪与足迹'
    else:
        from finishes import texture
        land=mat('情人坡 · 冷季型草坪','709047',.81,texture=.197,bump=.023,wet=True)
        texture(land,'leafy_grass',2.66,.69,(.87,1.72,.73),.028,garden=True)
    nt=land.node_tree
    link=nt.links.new
    attr=nt.nodes.new('ShaderNodeAttribute');attr.attribute_name='grass_wear';attr.location=(-1350,-1090)
    world=nt.nodes.new('ShaderNodeNewGeometry');world.location=(-1600,-1600)
    noise=nt.nodes.new('ShaderNodeTexNoise');noise.location=(-1210,-1570)
    noise.inputs['Scale'].default_value=3.94
    noise.inputs['Detail'].default_value=5.
    link(world.outputs['Position'],noise.inputs[0])
    remap=nt.nodes.new('ShaderNodeMapRange');remap.location=(-875,-1281)
    remap.inputs[1].default_value=.27;remap.inputs[2].default_value=.73
    remap.inputs[3].default_value=.6;remap.inputs[4].default_value=1.02
    link(noise.outputs[0],remap.inputs[0])
    blend=nt.nodes.new('ShaderNodeMath');blend.operation='MULTIPLY';blend.location=(-598,-959)
    link(attr.outputs['Fac'],blend.inputs[0]);link(remap.outputs[0],blend.inputs[1])
    soil=nt.nodes.new('ShaderNodeValToRGB');soil.location=(-644,-1409)
    for elem,col in zip(soil.color_ramp.elements,('A4B0BE','E4EBED') if SNOW else ('876039','DAB383')):
        elem.color=(*rgb(col),1)
    link(noise.outputs[0],soil.inputs[0])
    mix=nt.nodes.new('ShaderNodeMixRGB');mix.location=(-264,-614)
    base=nt.nodes.get('Principled BSDF').inputs['Base Color']
    link(base.links[0].from_socket,mix.inputs[1]);link(soil.outputs[0],mix.inputs[2])
    link(blend.outputs[0],mix.inputs[0]);link(mix.outputs[0],base)
    # Denser sampling in the swath containing the narrow beaten footpath.
    xx=[X0+u*1.25 for u in range(33)]+[-250.5+i*.44 for i in range(135)]+[-191.+i*1.25 for i in range(26)]+[X1]
    yy=[Y0+i*.591 for i in range(225)]+[Y1]
    pts=[(x,y,height(x,y)) for y in yy for x in xx]
    N=len(xx)
    fs=[(i,i+1,i+N+1,i+N) for i in range(len(pts)-N) if i%N!=N-1]
    b=Batch();b.geom(land,pts,fs)
    g=b.done('情人坡 · 起伏草甸与踩踏小径')
    g.data.polygons.foreach_set('use_smooth',[True]*len(fs))
    weight=g.data.attributes.new('grass_wear','FLOAT','POINT')
    weight.data.foreach_set('value',[_wear(x,y) for x,y,z in pts])
    return g


# Curved, square-paved paths and their western fork visible on the aerial.
ROUTES=[
    [(-291,-42),(-279,-39),(-267,-39),(-258,-37.45),(-254,-36.81)],
    [(-254,-36.81),(-253,-30),(-252,-18),(-248,-4),(-240,6),(-226,11),(-207,12),(-186,20),(-161,34)],
    [(-254,-36.81),(-251,-46),(-247,-56),(-236,-64),(-216,-69),(-194,-73),(-161,-83)],
    [(-254,-36.81),(-247,-38.64),(-239,-45),(-235,-47.4)],
    [(-241,5),(-253,11),(-266,22),(-287,32)],
    [(-237,-64),(-250,-75),(-256,-88)]]

def _walks(b,rng):
    from sitework import path
    slabs=[mat('情人坡 · 汀步 '+t,t,.57,texture=1.5,bump=.008,wet=True) for t in ('BFB7A4','A3A296','C3BCB3','A9A797','CBC5B9')]
    points=[]
    for rindex,route in enumerate(ROUTES):
        chain=path(route)
        lengths=[0.]
        for (x,y),(X,Y) in zip(chain,chain[1:]):lengths.append(lengths[-1]+hypot(x-X,y-Y))
        n=max(2,round(lengths[-1]/.56));m=0
        for k in range(n):
            if rindex and k<2:continue
            s=(k+.5)*lengths[-1]/n
            while lengths[m+1]<s:m+=1
            x0,y0=chain[m];x1,y1=chain[m+1]
            a=atan2(y1-y0,x1-x0)
            u=(s-lengths[m])/(lengths[m+1]-lengths[m])
            X=x0+(x1-x0)*u;Y=y0+(y1-y0)*u
            points.append((X,Y))
            c=cos(a);d=sin(a)
            span=3 if rindex<3 else 2
            for v in grid(span,span*.552):
                x=X-v*d;y=Y+v*c
                w=.514+rng.uniform(-.019,.012)
                l=lengths[-1]/n-rng.uniform(.032,.064)
                z=rng.uniform(.027,.049)
                corners=[]
                for p,q in ((-l,-w),(l,-w),(l,w),(-l,w)):
                    px=x+.5*(c*p-d*q);py=y+.5*(d*p+c*q)
                    corners.append((px,py,height(px,py)+z))
                b.geom(snow if SNOW and rng.random()>.1 else rng.choice(slabs),
                       [(x,y,h-.111) for x,y,h in corners]+corners,CF)
    return points


def _flower_shrub(rng,petals,n):
    """Small rose canes, folded leaflets and cupped double blooms."""
    b=Batch();j=rng.uniform
    for k in range(29):
        a=k*2.399+n
        rad=.46*sqrt((k+1.)/29.)
        x=rad*cos(a);y=rad*sin(a);z=j(.38,.82)*(1.15-rad*.72)
        b.line(trunk,(x*.49,y*.49,-.073),(x,y,z),.012)
        for it in range(14):
            g=a+it*2.399
            t=j(.25,.95)
            start=Vector((x*(.49+t*.51),y*(.49+t*.51),z*t-.014))
            v=Vector((.125*cos(g),.125*sin(g),j(-.011,.064)))
            side=Vector((-.036*sin(g),.036*cos(g),-.013))
            m=rng.choice(leaves)
            b.poly(snow if SNOW and it%4==0 else m,[tuple(h) for h in
                        (start,start+v*.42-side,start+v,start+v*.42+side)])
        if SNOW or k%4==3:continue
        center=Vector((x,y,z))
        normal=Vector((j(-.77,.52),j(-.61,.61),1.)).normalized()
        axis=normal.cross(Vector((0,1,0))).normalized()
        e=normal.cross(axis)
        color=rng.randrange(3)
        radius=j(.039,.068)
        for i in range(13):
            ang=a+2.397*i
            t=i/13.
            dx=axis*cos(ang)+e*sin(ang)
            dy=normal.cross(dx)
            r=radius*(1.-.73*t)
            core=center+normal*(t*.032)
            edge=core+dx*r+normal*(.015+t*.014)
            tangent=dy*r*.554
            b.poly(petals[color if i<9 else 3], [tuple(h) for h in
                  (core,core+dx*r*.64-tangent,edge-.62*tangent,edge+.59*tangent,core+dx*r*.64+tangent)])
    return b.mesh('情人坡 · 林下月季 '+str(n))


def _grass_mesh(rng,colors,n):
    b=Batch();j=rng.uniform
    for i in range(266):
        a=i*2.399;rad=sqrt(rng.random())*.893
        x=cos(a)*rad;y=sin(a)*rad
        tint=rng.choice(colors)
        for k in range(5):
            f=a+1.257*k+n
            h=j(.041,.146)*(.69+.35*cos(6*x-7*y+.47*n))
            w=j(.004,.01)
            dx=h*.37*cos(f)+.027;dy=h*.37*sin(f)
            u=w*sin(f);v=-w*cos(f)
            b.poly(tint,[(x-u,y-v,-.023),(x+u,y+v,-.023),
                         (x+dx*.18+u*.62,y+dy*.18+v*.62,h*.69),
                         (x+dx,y+dy,h),(x+dx*.18-u*.62,y+dy*.18-v*.62,h*.69)])
    return b.mesh('情人坡 · 细草 '+str(n))


def _meadow(rng):
    if SNOW:return
    colors=[mat('情人坡 · 嫩叶 '+c,c,.81,0,.052) for c in
           ('496A2A','718C46','8EA544','6C8732','799438','476529','AC9D58')]
    me=[_grass_mesh(rng,colors,k) for k in range(4)]
    for x in grid(34,42,-242.3):
        for y in grid(35,43,-40.4):
            X=x+rng.uniform(-.41,.41);Y=y+rng.uniform(-.41,.41)
            if _wear(X,Y)>.35 or (x<-254 and abs(Y+38)<1.) or (x>-228 and rng.random()>.44):continue
            z=height(X,Y)
            normal=Vector((height(X-.5,Y)-height(X+.5,Y),height(X,Y-.5)-height(X,Y+.5),1)).normalized()
            s=rng.uniform(.85,1.26)
            ob=repeat(rng.choice(me),X,Y,z-.017,0,(s,s,rng.uniform(.76,1.27)))
            q=normal.to_track_quat('Z','Y') @ Matrix.Rotation(rng.random()*tau,3,'Z').to_quaternion()
            ob.rotation_euler=q.to_euler()


def _planting(b,paths,rng):
    from arbor import broadleaf,cedar
    from planting import trees
    j=rng.uniform
    # Remove the former random grove from the opening. Redistribute those
    # actual instances around its perimeter, preserving species and count.
    known=set(trees)
    occupied=[]
    def room(x,y):
        if not (-289.8<x<-160. and -88.<y<41.):return False
        if height(x,y)>.58:return False
        if -267.<x<-166. and -61.<y<1.:return False
        if -275.<x<-237. and -70.<y<-19.:return False
        if -228.<x<-188. and -76.<y<22.:return False
        if any(abs(x-u)<1.64 and abs(y-v)<1.64 for u,v in paths):return False
        return True
    plants=[]
    for obj in list(scene.objects):
        if obj.type!='MESH' or obj.location.z>1.:continue
        x,y,z=obj.location
        if not (X0<=x<=X1 and Y0<=y<=Y1):continue
        if obj.data not in known and not obj.data.name.startswith(('冬枝','乔木','林地','行道树','雪松','绿篱')):continue
        plants.append(obj)
    for obj in plants:
        x,y,z=obj.location
        shrub=obj.data.name.startswith('绿篱')
        if not room(x,y) or any((x-u)**2+(y-v)**2<5.9 for u,v in occupied):
            for i in range(120):
                X=j(-289.,-160.5);Y=j(-87.3,40.)
                if not room(X,Y):continue
                if any((X-u)**2+(Y-v)**2<(8.7 if i<70 else 4.2) for u,v in occupied):continue
                x,y=X,Y
                break
            else:
                x,y=j(-289.,-276.),j(-82.,34.)
        obj.location=(x,y,height(x,y)-.046)
        if not shrub:occupied.append((x,y))
    # Young deciduous trees with limewashed bases and three-point stakes,
    # framing the long view east towards the west wing of Hanying Hall.
    for k,(x,y,s) in enumerate([
         (-257.9,-31.9,.88),(-255.5,-44.5,.9),(-251.9,-31.24,.818),
         (-249.42,-43.73,1.014),(-248.5,-25.2,.79),(-244.3,-19.82,.826),
         (-242.5,-61.9,.76),(-234.62,-66.94,.85),(-254.71,-49.4,.82),
         (-250.9,-61.76,.82),(-262.4,-29.9,.9),(-254.6,-56.3,.84),
         (-171.14,-19.43,.82),(-166.8,-42.65,.94),(-167.5,-54.82,.91)]):
        z=height(x,y)
        repeat(broadleaf((1,3,7,9,2,4)[k%6]),x,y,z-.055,j(0,tau),(s,s,s))
        if k%3==0:continue
        for a in (.42,2.514,4.609):
            xx=x+1.12*cos(a);yy=y+1.12*sin(a)
            b.line(trunk,(xx,yy,height(xx,yy)-.071),
                   (x+.119*cos(a),y+.119*sin(a),z+2.02*s),.074,.084)
        b.pole(bronze,x,y,z+1.85*s,.15,.16,n=10)
    for k,(x,y) in enumerate([(-259.4,-53.62),(-242.31,13.27),(-178.43,7.95),(-266.14,-21.78)]):
        repeat(cedar(k%3),x,y,height(x,y)-.047,j(0,tau),(.767,.767,.844))
    roses=[mat('情人坡 · 月季花瓣 '+v,v,.58,0,.101) for v in ('F34C88','CB2C58','FA94AB','B61657')]
    hedges=[_flower_shrub(rng,roses,k) for k in range(3)]
    # Rose drifts in front of the grove, with small gaps rather than a hedge grid.
    for centerx,centery,w,d,qty in [(-254.16,-40.48,7.31,3.56,76),
                   (-248.32,-42.28,5.92,3.78,44),(-259.5,-33.13,3.2,4.67,27),
                   (-242.91,-58.28,6.41,3.57,54),(-245.76,-51.02,2.8,4.1,27)]:
        for i in range(qty):
            a=i*2.399;f=sqrt((i+.21)/qty)
            x=centerx+cos(a)*w*.5*f+j(-.12,.12);y=centery+sin(a)*d*.5*f+j(-.12,.12)
            if any(abs(x-u)<1.04 and abs(y-v)<1.07 for u,v in paths):continue
            p=j(.76,1.18)
            repeat(rng.choice(hedges),x,y,height(x,y)-.061,j(0,tau),(p,p,p*j(.74,1.16)))
    # Recover the existing shrub assets, when present, for low clipped foliage.
    shrubmeshes=list(dict.fromkeys(ob.data for ob in plants if ob.data.name.startswith('绿篱')))
    if shrubmeshes:
        for x,y,w,d,n in [(-257.5,-32.98,4.13,1.49,17),(-247.5,-24,4,1.28,12),
                          (-267.4,-43,6.29,2.44,21),(-261.6,-51.53,4.71,3.5,23),
                          (-251.,-59.3,6.8,2.06,29),(-238.42,-18.,5.82,2.37,25)]:
            for i in range(n):
                X=x+j(-.5,.5)*w;Y=y+j(-.5,.5)*d;s=j(.53,1.18)
                repeat(rng.choice(shrubmeshes),X,Y,height(X,Y)-.066,j(0,tau),(s,s,s*.75))


def build_hill():
    """Build the western hill without changing random placement elsewhere."""
    import geometry
    original=geometry.group
    state=random.getstate()
    try:
        layer('32  情人坡 · 西侧草甸和月季园')
        rng=random.Random(43197)
        land=_terrain()
        b=Batch()
        paths=_walks(b,rng)
        _planting(b,paths,rng)
        _meadow(rng)
        b.done('情人坡 · 汀步与树木支撑')
        return land
    finally:
        geometry.group=original
        random.setstate(state)
