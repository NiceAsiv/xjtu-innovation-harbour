# SPDX-FileCopyrightText: 2026 NiceAsiv
# SPDX-License-Identifier: GPL-3.0-or-later
"""Small, rig-free background pedestrians at different phases of a stride."""
from materials import *
skin=mat('肤色','B37F62',.733)
hair=mat('发色','241E1C',.75)
cotton=[mat('外套 · '+s,s,.795) for s in ('6A3F3E','424443','6C8091','DAD2BE','1E334A','867667','8B715D','865947','CBC3B4','313945')]
denim=mat('牛仔','272F3B',.83)
def human(t):
    b=Batch()
    C=cotton[t%len(cotton)]
    pants=denim if t%2 else dark
    def shape(material,rings,n=10):
        v=[];f=[]
        for j,(x,y,z,w,d) in enumerate(rings):
            for i in range(n):
                a=i*tau/n;v.append((x+cos(a)*w,y+d*sin(a),z))
                if j:
                    u=i+n*(j-1);k=(i+1)%n+n*(j-1)
                    f.append((u,k,k+n,u+n))
        f.extend([list(range(n-1,-1,-1)),list(range(len(v)-n,len(v)))])
        b.geom(material,v,f)
    def ball(m,x,y,z,w,d,h):
        shape(m,[(x,y,z+h*sin(a),w*cos(a),d*cos(a)) for a in (-1.46,-.84,-.25,.28,.89,1.399)])
    stride=(.142,.247,.081,-.2,.047,.196,-.124)[t%7]
    female=t in (2,3,5,8)
    coat=.041 if SNOW else .022 if RAIN else .009
    for s in [-1,1]:
        x=s*.091
        a=s*stride
        shape(pants,[(x,a,.067,.048,.067),(x,a,.161,.055,.067),(x,a*.71,.314,.063,.069),(x,a*.45-.063,.49,.058,.079),(x,a*.28,.648,.073,.095),(x*.85,0,.926,.091,.124)])
        ball(black if t%3 else cream,x,a-.055,.072,.063,.146,.063)
        ball(ash,x,a-.05,.028,.063,.137,.021)
        hand_y=-.258 if RAIN and s==1 else -.05-a
        hz=1.19 if RAIN and s==1 else .886
        shape(C,[(s*.228,hand_y,hz,.042,.044),(s*.224,hand_y,hz+.07,.057,.053),(s*.229,-a*.7+.039,1.162,.061,.061),(s*.209,-.019,1.36,.065,.077),(s*.172,-.024,1.421,.046,.063)])
        ball(skin,s*.23,hand_y,hz-.024,.036,.037,.071)
    shape(C,[(0,0,.694 if SNOW else .811,.195+coat,.142+coat),(0,0,.937,.17+coat,.12+coat),(0,0,1.078,.151+coat,.105+coat),(0,-.012,1.268,.18+coat,.121+coat),(0,-.019,1.398,.19+coat,.104+coat),(0,-.032,1.457,.11,.088)])
    b.pole(skin,0,-.034,1.42,.061,.112,.066)
    ball(skin,0,-.042,1.58,.092,.111,.124)
    ball(hair,0,-.012,1.628,.107,.113,.111)
    if female:ball(hair,0,.065,1.523,.112,.079,.177)
    if SNOW:ball(cotton[(t+1)%10],0,-.032,1.67,.116,.123,.117)
    if t%3!=1:
        ball(slate,0,.139,1.165,.166,.115,.236)
        for s in [-1,1]:b.line(denim,(s*.133,-.112,1.34),(s*.138,.05,1.42),.034)
    if RAIN:
        b.pole(black,.224,-.247,1.084,.012,.997,.008,8)
        canopy=choice([dark,slate,museum,cotton[6],dark,brick2])
        for k in range(10):
            def point(delta,radius,z):
                a=tau*(k+delta)/10
                return (.224+radius*cos(a),-.247+radius*sin(a),z)
            for i in range(4):
                u=i/4;v=u+.25
                b.poly(canopy,[point(u,.407,2.007),point(v,.407,2.007),point(.5,.002,2.073)])
                b.poly(canopy,[point(u,.63,1.856+.05*sin(u*pi)),point(v,.63,1.856+.05*sin(v*pi)),point(v,.407,2.007),point(u,.407,2.007)])
            b.line(slate,point(0,.01,1.913),point(0,.62,1.859),.009)
    h=.937 if female else 1.015
    b.v=[(x,y,z*h) for x,y,z in b.v]
    mesh=b.mesh('伞下行人' if RAIN else '步行者')
    mesh.polygons.foreach_set('use_smooth',[True]*len(mesh.polygons))
    return mesh
