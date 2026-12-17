# SPDX-FileCopyrightText: 2026 NiceAsiv
# SPDX-License-Identifier: GPL-3.0-or-later
"""Geometry utilities. Keep repeated architecture and foliage instanced for Cycles."""
import bpy, math, random
from math import sin,cos,pi,tau,sqrt,atan2,hypot
from mathutils import Vector,Matrix
from mathutils.geometry import tessellate_polygon
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
scene=bpy.context.scene
scene.unit_settings.system='METRIC'
random.seed(4196)
r=random.uniform
choice=random.choice
collections={}
def layer(name):
    global group
    if name not in collections:
        c=bpy.data.collections.new(name)
        scene.collection.children.link(c)
        collections[name]=c
    group=collections[name]
layer("01  涵英楼  ·  Hanying Hall")
def put(name,data,location=(0,0,0),rot=0,scale=(1,1,1)):
    ob=bpy.data.objects.new(name,data)
    group.objects.link(ob)
    ob.location=location
    ob.rotation_euler.z=rot
    ob.scale=scale
    return ob
class Batch:
    def __init__(self):
        self.v=[]; self.f=[]; self.i=[]; self.slots={}
    def geom(self,m,vs,faces):
        start=len(self.v)
        self.v.extend(vs)
        self.f.extend([tuple(start+n for n in face) for face in faces])
        self.i.extend([self.slots.setdefault(m,len(self.slots))]*len(faces))
    def poly(self,m,ps):
        self.geom(m,ps,[tuple(range(len(ps)))])
    def box(self,m,x,y,z,w,d,h,a=0):
        if min(w,d,h)<=0:return
        u=w*.5;v=d*.5
        corners=((-u,-v),(u,-v),(u,v),(-u,v))
        if a:
            c,s=cos(a),sin(a)
            corners=[(c*u-s*v,s*u+c*v) for u,v in corners]
        self.geom(m,[(x+j,y+k,Z) for Z in (z,z+h) for j,k in corners],CF)
    def plane(self,m,x,y,z,w,d,a=0):
        c,s=cos(a)*.5,sin(a)*.5
        self.poly(m,[(x+X*c-Y*s,y+X*s+Y*c,z) for X,Y in ((-w,-d),(w,-d),(w,d),(-w,d))])
    def strip(self,m,p,q,z,width,h=0):
        x,y=p;u,v=q
        dx,dy=u-x,v-y
        args=(m,(x+u)*.5,(y+v)*.5,z,hypot(dx,dy),width)
        if h: self.box(*args,h,atan2(dy,dx))
        else: self.plane(*args,atan2(dy,dx))
    def pole(self,m,x,y,z,radius,h,top=None,n=10):
        top=radius if top is None else top
        points=[(x+R*cos(i*tau/n),y+R*sin(i*tau/n),Z) for R,Z in ((radius,z),(top,z+h)) for i in range(n)]
        self.geom(m,points,prism(n))
    def line(self,m,p,q,w,d=None):
        u=Vector(p);v=Vector(q);t=(v-u).normalized()
        s=t.cross(Vector((0,0,1))) if abs(t.z)<.99 else t.cross(Vector((0,1,0)))
        s.normalize()
        j=t.cross(s)*(w/2 if d is None else d/2);s*=w/2
        self.geom(m,[tuple(o+i*s+k*j) for o in (u,v) for i,k in ((-1,-1),(1,-1),(1,1),(-1,1))],CF)
    def mesh(self,name):
        if not self.v:raise ValueError(name)
        me=bpy.data.meshes.new(name)
        me.from_pydata(self.v,[],self.f)
        for m in self.slots: me.materials.append(m)
        me.polygons.foreach_set("material_index",self.i)
        me.update()
        self.__init__()
        return me
    def done(self,name,*args):
        return put(name,self.mesh(name),*args)
CF=((3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7))
def prism(n):
    return [tuple(range(n-1,-1,-1)),tuple(range(n,n+n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
def grid(n,w,c=0):
    return [c+(i-(n-1)*.5)*w/n for i in range(n)]
def repeat(me,x,y,z=0,rot=0,scale=(1,1,1)):
    return put(me.name,me,(x,y,z),rot,scale)
def frustum(b,m,x,y,z,w,d,h,w2,d2):
    b.geom(m,[(x+u*W*.5,y+v*D*.5,Z) for Z,W,D in ((z,w,d),(z+h,w2,d2)) for u,v in ((-1,-1),(1,-1),(1,1),(-1,1))],CF)
def disc(b,m,x,y,z,R0,R1,theta=0,span=tau,n=64,vertical=False):
    def pt(a,r):
        if vertical:return (x+r*cos(a),y,z+r*sin(a))
        return (x+r*cos(a),y+r*sin(a),z)
    b.geom(m,[pt(theta+span*i/n,rad) for i in range(n+1) for rad in (R0,R1)],[(i,i+1,i+3,i+2) for i in range(0,2*n,2)])
