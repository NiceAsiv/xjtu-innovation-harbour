# SPDX-FileCopyrightText: 2026 NiceAsiv
# SPDX-License-Identifier: GPL-3.0-or-later
"""Camera-frustum particle volumes. Geometry and tracks are persistent in the blend."""
from lighting import *
def weather():
    if not RAIN and not SNOW:return
    layer("13  风雪与降水  ·  Animated weather")
    cam=scene.camera
    cam.data.dof.use_dof=True
    cam.data.dof.focus_distance=105 if RAIN else 263
    cam.data.dof.aperture_fstop=5.6 if SNOW else 3.5
    if SNOW:
        cam.data.dof.aperture_blades=9
        for t,d in [(24,172),(26.2,62),(26.8,7.8),(27.3,5.35),(28.2,4.38),(29.2,4),(29.88,4.52),(30.41,28),(31.4,161)]:
            cam.data.dof.focus_distance=d
            cam.data.dof.keyframe_insert(data_path='focus_distance',frame=round(30*t+1))
        for curve in cam.data.animation_data.action.fcurves:
            if 'focus_distance' in curve.data_path:
                for pt in curve.keyframe_points:pt.interpolation='LINEAR'
    drops=[]
    for e in ([.11,.26,.43] if RAIN else [1.25,1.68,2.18]):
        m=mat(('雨' if RAIN else '雪')+' · '+str(e),'ABCBE9' if RAIN else 'E3F4FF',.52,0,e)
        m.node_tree.nodes.get('Principled BSDF').inputs["Specular IOR Level"].default_value=.08
        drops.append(m)
    random.seed(824)
    # Each group has its own fall velocity and lateral drift. Successive volumes
    # overlap at both ends of the move so the field never runs out of particles.
    fov=36/(19 if shot=='flight' and RAIN else 20 if shot=='flight' else cam.data.lens)
    for group_id in range(9):
        b=Batch()
        dist=([6,10,14,20,24,34,41,58,71] if RAIN else [2.7,6,13,22,31,41,55,74,106])[group_id]
        speed=(r(8.4,12) if RAIN else r(1.45,3.46))
        duration=(last-first)/scene.render.fps
        drift= r(.9,1.64) if RAIN else r(-.55,1.78)
        size=dist*fov
        width=size*1.34+abs(drift)*duration;height=size*.89+speed*duration
        num=int((332 if RAIN else 174)*(width*height)/(size*size))
        for i in range(num):
            x=r(-width/2,width/2);y=r(-height/2,height/2)
            D=dist*r(.85,1.225)
            m=choice(drops)
            if RAIN:
                a=D*r(.00020,.00047)
                L=r(.105,.41)*(.85+.34*group_id/9)
                dx=-drift*.083*L
                b.poly(m,[(x-a,y,-D),(x+dx,y+L,-D),(x+a,y,-D),(x+.001,y-L*.08,-D)])
            else:
                R=D*r(.00026,.0010)*(1.93 if group_id==0 else 1.17 if group_id<=3 else .75)
                b.poly(m,[(x+R*cos(j*tau/6)*r(.73,1.17),y+R*sin(j*tau/6)*r(.78,1.19),-D) for j in range(6)])
        ob=b.done('雨线' if RAIN else '浮雪')
        ob.parent=cam;ob.visible_shadow=False
        for t in range(13):
            u=t/12; sec=(u-.5)*duration
            ob.location=(sec*drift+(0 if RAIN else .31*sin(sec*2.22+group_id)), -speed*sec,.04*sin(group_id+u*pi))
            ob.keyframe_insert(data_path="location",frame=first+u*(last-first))
        for fc in ob.animation_data.action.fcurves:
            for k in fc.keyframe_points:k.interpolation='LINEAR' if RAIN or fc.array_index==1 else 'BEZIER'
    if RAIN:
        for k in range(12):
            b=Batch()
            for j in range(115):
                x=r(-29,37);y=r(-90,-55)
                radius=r(.035,.163)
                disc(b,glasses[3],x,y,.218,radius*.91,radius,n=18)
            ob=b.done("积水涟漪")
            for f in range(first+k-13,last+17,12):
                for shift,alt in [(0,-.14),(1,.0),(4,.003),(5,-.14)]:
                    ob.location.z=alt;ob.keyframe_insert(data_path='location',frame=f+shift)
