# SPDX-FileCopyrightText: 2026 NiceAsiv
# SPDX-License-Identifier: GPL-3.0-or-later
"""Sculpted campus snow figure and the trampled snow below it. Dimensions in metres."""
from materials import *
from mathutils.noise import noise_vector
def build_winter():
    if not SNOW:return
    layer('21  涵英楼南 · 雪地里的小伙伴')
    snowbody=mat('雪团 · 手塑雪面','E2E8ED',.91,texture=14,bump=.029)
    # Fine crystals on top of the larger sculpted facets.
    nt=snowbody.node_tree;bs=nt.nodes.get('Principled BSDF')
    coords=nt.nodes.new('ShaderNodeNewGeometry')
    grain=nt.nodes.new('ShaderNodeTexNoise');grain.inputs['Scale'].default_value=166
    bump=nt.nodes.new('ShaderNodeBump');bump.inputs['Strength'].default_value=.295;bump.inputs['Distance'].default_value=.0036
    nt.links.new(coords.outputs['Position'],grain.inputs['Vector']);nt.links.new(grain.outputs['Fac'],bump.inputs['Height'])
    nt.links.new(bs.inputs['Normal'].links[0].from_socket,bump.inputs['Normal']);nt.links.new(bump.outputs[0],bs.inputs['Normal'])
    jade=mat('眼圈 · 绿','43866D',.54,texture=22,bump=.006)
    ink=mat('深色眼珠','18151D',.24,texture=14)
    mouth=mat('弯弯的嘴','49362D',.83)
    wool=mat('针织手套','0E1019',.94,texture=48,bump=.002)
    card=mat('深蓝小牌','0A213C',.42,.16)
    contact=mat('小牌 · 接触点','A7ACB9',.37,.32)
    origin=(-.28,-230,.667)
    def model(name,m,rings,steps=48,rough=.004):
        b=Batch();v=[];f=[]
        for j,(x,y,z,w,d) in enumerate(rings):
            for i in range(steps):
                a=i*tau/steps
                q=Vector((x+w*cos(a),y+d*sin(a),z))
                if rough:q+=rough*(noise_vector(q*7.6)+.53*noise_vector(q*23.2)+.24*noise_vector(q*50))
                v.append(tuple(q))
                if j:
                    u=(j-1)*steps+i;l=(j-1)*steps+(i+1)%steps
                    f.append((u,l,l+steps,u+steps))
        f.extend([list(range(steps-1,-1,-1)),list(range(len(v)-steps,len(v)))])
        b.geom(m,v,f)
        obj=b.done(name,origin)
        obj.data.polygons.foreach_set('use_smooth',[True]*len(f))
        return obj
    def lathe(name,knots,n=82,rough=.014):
        rings=[]
        for i in range(len(knots)-1):
            a,b,c,d=[knots[k] for k in [max(0,i-1),i,i+1,min(len(knots)-1,i+2)]]
            for j in range(6):
                t=j/6
                rings.append(tuple(B+.5*t*(C-A+t*(2*A-5*B+4*C-D+t*(3*B-A-3*C+D))) for A,B,C,D in zip(a,b,c,d)))
        model(name,snowbody,rings+[knots[-1]],n,rough)
    lathe('不规则雪堆 · 身体',[
        (.01,.02,-.022,.47,.423),(.02,.02,.078,.396,.32),(.021,.018,.331,.38,.306),(.015,.008,.52,.359,.328),
        (-.012,-.016,.724,.348,.342),(-.007,.005,.862,.334,.311),(-.012,.024,.982,.285,.246),
        (-.013,.026,1.034,.193,.185),(-.019,.016,1.114,.13,.114)])
    lathe('雪团 · 圆头',[
        (-.011,.006,1.023,.115,.109),(-.012,.005,1.083,.158,.167),(-.013,-.024,1.167,.189,.192),(-.012,-.029,1.269,.184,.198),
        (-.014,-.016,1.364,.146,.148),(-.02,-.005,1.411,.077,.089),(-.028,.001,1.422,.004,.007)],92,.0075)
    def orb(name,m,x,y,z,X,Y,Z,a=0,tilt=0,rough=.0008,steps=22):
        ob=model(name,m,[(0,0,Z*sin(v),X*cos(v),Y*cos(v)) for v in [-1.541+3.082*i/16 for i in range(17)]],steps,rough)
        ob.location=Vector(origin)+Vector((x,y,z));ob.rotation_euler=(0,tilt,a)
    for s in [-1,1]:
        lift=.028*s
        lathe('雪人 · 左右臂',[(s*.241,-.283,.697+lift,.035,.039),(s*.237,-.245,.744+lift,.103,.126),
            (s*.255,-.208,.808+lift,.118,.153),(s*.281,-.11,.906+lift,.087,.133),
            (s*.236,-.057,1.014,.087,.114),(s*.18,-.021,1.068,.031,.034)],48,.009)
        orb('毛线袖口',wool,s*.194,-.352,.72+lift,.069,.036,.045,.31*s,.15*s)
        orb('黑手套',wool,s*.19,-.36,.661+lift,.057,.033,.064,.34*s,.28*s)
        for k,h in enumerate([.044,.061,.067,.052]):
            orb('指尖',wool,s*(.145+.022*k),-.369+.009*k,.587+.006*k+lift,.0145,.017,h,s*.17,s*.22,.00055,13)
        orb('拇指',wool,s*.144,-.37,.679+lift,.019,.019,.056,.23*s,.81*s)
        orb('绿眼圈',jade,-.012+s*.110,-.185,1.326,.061,.022,.062,s*.67,-s*.57,.0024,36)
        orb('乌溜溜的眼睛',ink,-.012+s*.123,-.193,1.308,.052,.023,.031,s*.68,s*.75,.0023,42)
    for j in range(24):
        u=(j-11.5)/11.5
        orb('微笑',mouth,-.012+.091*u,-.222+.022*u*u,1.184+.017*u*u+.003*u,.009,.009,.0055,0,-.38*u,.00125,10)
    orb('雪团 · 底座',snowbody,0,0,-.023,.667,.686,.093,0,0,.025,70)
    orb('旁边的雪块',snowbody,.797,-.045,.038,.213,.23,.097,0,.13,.013,50)
    # Three navy tags leaning into the snow, as seen in the photograph.
    for j,(x,y,a) in enumerate([(-.234,-.471,-.21),(-.032,-.506,-.44),(.096,-.608,-.29)]):
        b=Batch();b.box(card,0,0,0,.069,.006,.071)
        for k in range(6):
            b.box(contact,r(-.029,.029),-.0037,r(.014,.064),.0034,.0009,.0037)
        b.box(contact,.007,-.0038,.008,.011,.002,.012)
        ob=b.done('雪地小牌',(-.28+x,-230+y,.692 if j<2 else .653),a)
        ob.rotation_euler.x=-.46
    # Patchy grass and divots. Scattered tufts sit just above the snow line.
    b=Batch()
    grassm=[mat('残草 · '+t,t,.85) for t in ['66613A','8D824F','505630','89734B']]
    packed=mat('踩实的雪','BDCED7',.87,texture=11,bump=.016)
    for i in range(3640):
        x=r(-10.6,10.6);y=r(-8.2,8.2)
        if abs(x)<.54 and abs(y)<.53:continue
        field=noise_vector(Vector((x*1.35,y,22)))[0]
        if r(-.6,1.1)+field<-.06:continue
        xw=r(.022,.266);yw=r(.024,.176)
        for k in range(int(r(6,39))):
            X=x+r(-xw,xw);Y=y+r(-yw,yw)
            b.poly(choice(grassm),[(X-.006,Y,-.022),(X+.005,Y,-.022),(X+r(-.04,.023),Y+r(-.017,.036),r(-.007,.058))])
    for i in range(720):
        x=r(-4.7,4.7);y=r(-4.5,6.6)
        b.pole(snowbody,x,y,-.028,r(.012,.11),r(.01,.026),.008,9)
    for s in [-1,1]:
        for j in range(14):
            x=s*(1.46+j*.221+(.096 if j%2 else -.012));y=-4.6+j*.47
            for k in [-1,1]:
                b.pole(packed,x+.043*s*k,y+.072*k,-.023,r(.04,.069),.0035,n=9)
    b.done('冬草 · 足迹与碎雪',origin)
