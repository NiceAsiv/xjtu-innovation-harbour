# SPDX-FileCopyrightText: 2026 NiceAsiv
# SPDX-License-Identifier: GPL-3.0-or-later
"""Instanced deciduous crowns. Optical depth comes from leaves, not solid cones."""
from materials import *
def leaf_mesh(i):
    if i<10:
        from arbor import broadleaf
        return broadleaf(i)
    state=random.getstate();random.seed(24233+i)
    b=Batch()
    close=i<10
    # Each species has fresh shoots, sunny, half-shade and shaded leaf material.
    palette=[(0,3,4),(1,7,2),(4,0,3),(4,7,2),(3,4,7),(7,1,5),(4,1,7),(0,7,3),(3,7,1),(1,2,7)]
    m=[leaves[k%len(leaves)] for k in palette[i%10]]
    H=r(6.7,8.45);W=r(2.51,3.67);N=12 if close else 9
    b.pole(trunk,0,0,0,.151,H*.63,.07,9)
    for j in range(N):
        a=j*2.4+r(-.22,.22);t=(j+.5)/N
        x=W*cos(a)*(.76-.53*t*t);y=W*sin(a)*(.76-.53*t*t)
        z=H*(.495+.44*t)+r(-.34,.31)
        P=(0,0,1.87+1.67*t)
        Q=(x*.54,y*.54,z-.86)
        b.line(trunk,P,Q,.104);b.line(trunk,Q,(x,y,z),.061)
        for k in range(13 if close else 7):
            phi=k*2.41+a
            scale=r(.49,1.05)
            X=x+scale*cos(phi);Y=y+scale*sin(phi);Z=z+r(-1.04,.85)
            if close:b.line(trunk,(x,y,z),(X,Y,Z),.028)
            if not close:
                from planting import crown
                crown(b,m[0],X,Y,Z,.56,.58,.54,5,.39)
            base=0 if Z<.68*H else 1
            for l in range(11 if close else 5):
                theta=r(0,tau);phi0=r(-1.49,1.49);R=r(.22,.73)
                cx=X+R*cos(theta)*cos(phi0);cy=Y+R*sin(theta)*cos(phi0);cz=Z+R*sin(phi0)
                color=m[choice([0,1,base,2])]
                if SNOW and phi0>.07 and r(0,1)<.91:color=snow
                for v in range(8 if close else 5):
                    direction=theta+v*2.4
                    tilt=r(-1.18,.89)
                    # Clusters of leaves follow the branch axis at a different inclination.
                    L=r(.104,.231) if close else r(.168,.311)
                    dx=cos(direction)*L*cos(tilt);dy=sin(direction)*L*cos(tilt);dz=L*sin(tilt)
                    u=-sin(direction)*L*.525;w=cos(direction)*L*.525
                    xx=cx+r(-.18,.18);yy=cy+r(-.18,.18);zz=cz+r(-.18,.18)
                    b.poly(color,[(xx-dx,yy-dy,zz-dz),(xx-u,yy-w,zz-.012),(xx+dx,yy+dy,zz+dz),(xx+u,yy+w,zz-.014)])
    random.setstate(state)
    return b.mesh(('行道树' if close else '林地')+' · '+str(i))
