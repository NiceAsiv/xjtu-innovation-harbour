# SPDX-FileCopyrightText: 2026 NiceAsiv
# SPDX-License-Identifier: GPL-3.0-or-later
"""Shared tree meshes with branch clusters and a snow line."""
from materials import *
def crown(b,m,x,y,z,w,d,h,n,rough=.16):
    v=[(x,y,z-h*.87)]
    for j,e in enumerate([-.63,.0,.71]):
        for i in range(n):
            a=tau*(i+j*.48)/n
            f=cos(e*1.4)*r(1-rough,1+rough)
            v.append((x+w*f*cos(a),y+d*f*sin(a),z+h*(e+r(-.15,.15))))
    v.append((x+r(-.17,.17),y,z+h*1.05))
    top=len(v)-1
    faces=[];whitefaces=[]
    for i in range(n):
        u=i+1;k=(i+1)%n+1
        faces.append((0,k,u))
        for j in range(2):
            ix=u+j*n;iy=k+j*n
            target=whitefaces if j and SNOW and r(0,1)<.61 else faces
            target.extend([(ix,iy,iy+n),(iy+n,ix+n,ix)])
        whitefaces.append((u+2*n,k+2*n,top))
    b.geom(m,v,faces)
    b.geom(snow if SNOW else m,v,whitefaces)
def foliage_mesh(i):
    b=Batch()
    b.pole(trunk,0,0,0,.16,4,.094,7)
    m=leaves[i%len(leaves)]
    alt=leaves[(i+3)%len(leaves)]
    if i%5==0:
        for j in range(5):
            R=2.31-j*.36
            b.pole(m,0,0,1.14+j*1.13,R,3.55,.04,9)
            if SNOW:b.pole(snow,0,0,1.55+j*1.13,R*.925,3.28,.05,9)
    else:
        for j in range(9 if i<10 else 5):
            a=tau*j*.384
            t=j/(9 if i<10 else 5)
            f=(1-t)*1.28+.47
            x=f*cos(a);y=f*sin(a);z=3.51+2.98*t
            b.line(trunk,(0,0,1.66+t*2.26),(x,y,z),.11)
            crown(b,alt if j%4==0 else m,x,y,z,r(1.03,1.66),r(1.03,1.66),r(1.27,2.0),7 if i<10 else 5,.25)
            if i<10:
                for k in range(3):
                    a1=a+r(-1.58,1.58);u=x+.98*cos(a1);v=y+.98*sin(a1)
                    crown(b,m if k else alt,u,v,z+r(-.86,.91),.72,.73,.88,5,.24)
    # Break up the canopy outline with smaller shoots, and save the same high-detail
    # source for each instanced roadside tree of this species.
    if i in range(1,10) and i!=5:
        for j in range(94):
            a=r(0,tau);q=r(-1.29,1.21)
            R=(2.7-.44*sin(q))*cos(q)*r(.8,1.18)
            x=R*cos(a);y=R*sin(a);z=4.91+2.31*sin(q)
            rad=r(.2,.52)
            crown(b,m if j%3 else alt,x,y,z,rad*1.21,rad*1.14,rad*1.06,5,.28)
            for k in range(6):
                u=x+r(-.45,.45);v=y+r(-.47,.47);zz=z+r(-.41,.37)
                ss=r(.12,.25)
                b.poly(snow if SNOW and k%3 else m,[(u-ss,v-.02,zz-.04),(u+ss,v-.02,zz+.01),(u,v+ss,zz+r(-.23,.21))])
    return b.mesh('乔木 · '+str(i))
trees=[]
def tree(x,y,z=.12,s=1,variant=None):
    if not trees:
        from foliage import leaf_mesh
        trees.extend(leaf_mesh(i) for i in range(18))
    if variant is None:variant=random.randrange(10 if (abs(x)<178 and -660<y<100) else 18)
    if variant<0:variant=random.randrange(10,18)
    if variant>=10 and ((-371<x<78 and -872<y<-645) or (-389<x<-121 and -336<y<-106) or (abs(x)<169 and -153<y<217)):
        variant=(variant+int(19*x+23*y))%10
    f=s*r(.81,1.16)
    return repeat(trees[variant],x,y,z,r(0,tau),(f,f,f*r(.86,1.3)))
def grove(x,y,w,d,n,s=1):
    for j in range(n):
        tree(x+r(-w/2,w/2),y+r(-d/2,d/2),s=s,variant=-1)
