# SPDX-FileCopyrightText: 2026 NiceAsiv
# SPDX-License-Identifier: GPL-3.0-or-later
"""East stadium. Local -X is the covered west side; +Y runs towards the north bend.
The track datum and bearings are retained. Seating pitches, trusses, booth heights
and rear circulation are fitted to the pictures, not construction dimensions.
"""
from materials import *

X,Y,A = 392.,-663.,-.358
H,R,P = 42.195,36.5,1.22
ORIGIN=(X,Y,0)
pink=mat('体育场 · 晒暖鲑粉色塑胶','D58B80',.71,texture=.42,bump=.007,wet=True)
apron=mat('体育场 · 孔雀蓝缓冲区','299BC5',.62,texture=.48,bump=.006,wet=True)
grass_a=mat('体育场 · 橄榄绿人造草地','416A21',.81,texture=.39,bump=.013,wet=True)
grass_b=mat('体育场 · 草坪接缝','436F24',.81,texture=.45,bump=.013,wet=True)
fabric=mat('体育场 · 白色张拉膜','F5F6F4',.55,.02,.076)
alloy=mat('体育场 · 珍珠白桁架','ECE9DA',.46,.29)
terrace=mat('看台 · 银灰预制台阶','BECAD2',.64,texture=.66)
marine=mat('看台 · 靛蓝座椅','153F85',.39)
sky=mat('看台 · 亮蓝色座席','1888CA',.46)
sea=mat('看台 · 湖蓝色梯道','43B3D5',.65)
milk=mat('看台 · 暖白色座椅','FBF5E5',.49)
studio=mat('看台 · 转播室蓝玻璃','206085',.113,.62)
glass=mat('看台 · 浅蓝栏板','97C8D2',.21,.48)
letter=mat('体育场 · 跑道标线','FDF9E9',.52)


def finish(b,name):
    b.done('创新港体育中心 · '+name,ORIGIN,A)


def oval(b,m,r,z):
    b.plane(m,0,0,z,2*r,H*2)
    for s in (-1,1):disc(b,m,0,s*H,z,.001,r,0 if s>0 else pi,pi,144)




def track_and_field(b):
    # Home straight on the west in 体育馆俯视图. A separate lane for the
    # 100 m start and deceleration follows the tangents beyond both bends.
    oval(b,cap(pave),58.48,.131)
    oval(b,cap(apron),54.12,.145)
    oval(b,cap(pink),46.64,.157)
    b.plane(cap(pink),-41.31,1.24,.159,10.34,137.2)
    ink=cap(letter)
    for s in (-1,1):
        for i in range(9):
            r=R+i*P
            b.plane(ink,s*r,0,.175,.071,2*H)
            disc(b,ink,0,s*H,.176,r-.035,r+.035,0 if s>0 else pi,pi,160)
            for j in range(8):
                a=(pi-j*.026) if s>0 else (pi+j*.026)
                b.plane(ink,r*cos(a),s*H+r*sin(a),.179,.066,.51,a)
            b.plane(ink,-r,s*(H+10.2),.178,.072,20.4)
        b.plane(ink,s*(R+4*P),H,.181,8*P,.092)
        b.plane(ink,-R-4*P,s*61.8,.183,8*P,.091)
        for j in range(8):
            r=R+(j+.5)*P
            a=(tau*j*P+.24)/r
            b.plane(ink,-s*r*cos(a),s*(H+r*sin(a)),.182,P,.116,-a)
            for v in (-32.5,-14.,12.4,31.):
                b.plane(ink,s*(r+.33),v,.182,.49,.076)
    # Squared-off training strip in just one D, an open landing area opposite.
    for y in (-60.56,-59.22):
        b.plane(ink,0,y,.177,41.6,.091)
    for x in (-20.8,20.8):b.plane(ink,x,-59.89,.178,.084,3.84)
    for s in (-1,1):
        b.plane(cap(pink),49.47+s*1.32,0,.156,1.43,70.7)
        b.plane(cap(field_sand),49.47+s*1.32,s*32.42,.163,2.39,6.52)
    # Shallow cuts in all four corners follow the tangent into the track.
    b.plane(cap(grass_a),0,0,.194,71.9,84.39)
    for y in grid(12,84.39):b.plane(cap(grass_b),0,y,.195,71.88,3.51)
    for s in (-1,1):
        for j in range(10):
            lo,hi=12.32*j/10,12.32*(j+1)/10
            r1,r2=sqrt(35.95**2-lo**2),sqrt(35.95**2-hi**2)
            b.poly(cap(grass_a),[(-r1*s,s*(H+lo),.194),(r1*s,s*(H+lo),.194),
                                 (r2*s,s*(H+hi),.194),(-r2*s,s*(H+hi),.194)])
        b.plane(cap(grass_a),0,s*54.98,.195,14.84,1.04)
        for x,y,w,d in ((0,52.5,68,.132),(34,0,.132,105),(0,36,40.32,.134),(0,47,18.32,.134)):
            b.plane(ink,x*s,y*s,.206,w,d)
        alpha=math.asin(5.5/9.15)
        disc(b,ink,0,41.5*s,.207,9.08,9.22,(pi if s>0 else 0)+alpha,pi-2*alpha,44)
        disc(b,ink,0,41.5*s,.208,.001,.138,n=18)
        for t in (-1,1):
            b.plane(ink,t*20.16,s*44.25,.208,.131,16.5)
            b.plane(ink,t*9.16,s*49.75,.209,.131,5.5)
            a={(1,1):pi,(-1,1):1.5*pi,(-1,-1):0,(1,-1):pi/2}[t,s]
            disc(b,ink,t*34,s*52.5,.211,.947,1.053,a,pi/2,16)
            b.box(white,t*3.66,s*52.6,.196,.121,.136,2.44)
            b.line(alloy,(t*3.66,s*52.6,2.62),(t*3.66,s*54.4,1.99),.075)
            b.box(alloy,t*3.66,s*54.4,.199,.073,.073,1.83)
            for z in grid(11,1.8,1.12):b.box(white,t*3.66,s*53.5,z,.018,1.81,.018)
        b.box(alloy,0,s*52.6,2.61,7.44,.13,.129)
        for z in grid(12,1.87,1.13):b.box(white,0,s*54.39,z,7.31,.016,.016)
        for x in grid(42,7.32):
            b.box(white,x,s*54.39,.201,.016,.016,1.83)
            b.line(white,(x,s*52.59,2.62),(x,s*54.4,2.035),.019)
    b.plane(ink,0,0,.209,68,.136)
    disc(b,ink,0,0,.211,9.08,9.22,n=104)
    disc(b,ink,0,0,.213,.001,.156,n=16)
    finish(b,'400 m 塑胶跑道、八道标线与足球场')


field_sand=mat('体育场 · 跳远沙池','C6B18B',.81,texture=1.22)


def seat_row(b,x,y,z,color):
    b.box(color,x,y,z+.086,.41,.399,.114)
    b.box(color,x-.172,y,z+.193,.078,.402,.312)
    b.box(cap(color),x-.177,y,z+.504,.086,.383,.047)
    b.box(grille,x,y,z,.23,.31,.096)


grille=mat('看台 · 青灰金属','4E626F',.44,.53)


def centre(b):
    # Photo taken from the east looking west. Local +Y reads left to right.
    for row in range(7):
        x=-50.53-(13+row)*.71
        z=2.99+(13+row)*.414
        for i in range(48):
            if i in (23,24):continue
            seat_row(b,x,(i-23.5)*.466,z,marine)
    for s in (-1,1):
        for bottom,count in [(0,7),(7,6),(20,4)]:
            for j in range(bottom,bottom+count):
                for t in grid(9 if bottom!=20 else 5,4.13 if bottom!=20 else 2.29,9.08 if bottom!=20 else 10):
                    seat_row(b,-50.53-j*.71,t*s,2.99+j*.414,
                             milk if bottom!=7 and int(11*t+19*j)%7==0 else marine)
    for j in range(3):
        x=-50.56-.71*j
        for t in grid(21,11.38):seat_row(b,x,t,2.99+j*.414,marine)
    for j in (4,6,12):
        balustrade(b,-50.53-j*.71,0,2.99+j*.414,12.8)
    finish(b,'西看台 · 中央蓝白拼座与贵宾席')


def balustrade(b,x,y,z,w):
    b.box(glass,x,y,z,.064,w,.62)
    b.box(alloy,x,y,z+.87,.076,w,.081)
    for v in grid(max(2,round(w/1.43)),w,y):b.box(alloy,x,v,z,.053,.058,.89)


def booth(b):
    b.box(white,-65.31,0,11.54,4.06,17.22,4.93)
    b.box(cream,-63.19,0,11.54,.34,17.29,1.14)
    for i,y in enumerate(grid(3,16.89)):
        b.box(dark,-63.181,y,12.64,.21,5.46,2.42)
        for j,t in enumerate(grid(8,5.22,y)):
            b.box(studio if i==1 else glasses[3],-63.053,t,12.74,.085,.592,2.211)
            b.box(grille,-62.99,t,14.09,.061,.623,.061)
            if j%2==0:b.box(grille,-62.988,t,13.54,.047,.622,.04)
    b.box(sky,-62.945,0,11.83,.23,2.31,.93)
    b.box(panel,-63.04,0,15.09,.31,17.33,1.14)
    b.box(cap(white),-65.17,0,16.26,4.89,17.81,.24)
    for t in (-1,1):b.box(white,-65.17,t*8.47,11.54,4.1,.31,4.73)
    b.done('创新港体育中心 · 西看台 · 三联玻璃转播室',
           (X-.91*cos(A),Y-.91*sin(A),0),A)


panel=mat('体育场 · 浅色挂板','E1DFD5',.59,texture=1.02)


def passage(b,s,x,y,z):
    b.box(dark,s*(x-.15),y,z,.21,1.58,1.81)
    for q in (-1,1):
        b.box(panel,s*(x+.98),y+q*.889,z-.2,2.61,.217,2.14)
        b.box(alloy,s*(x+.94),y+q*.89,z+2.53,2.55,.075,.079)
        for t in (.14,1.95):
            b.box(alloy,s*(x+t),y+q*.89,z+1.89,.054,.062,.65)
    b.box(cap(white),s*(x+.98),y,z+1.79,2.64,2.02,.215)
    b.box(sea,s*(x-.368),y,z+1.73,.066,1.44,.203)
    b.box(light,s*(x-.174),y,z+1.51,.066,.56,.076)


def grandstand(b,s):
    west=s<0
    side='西' if west else '东'
    x0=50.53 if west else 53.59
    rows=24 if west else 13
    d=.71 if west else .772
    rise=.414 if west else .397
    back=x0+d*rows
    yedge=43.3
    b.box(terrace,s*(x0+back)/2,0,.094,back-x0+.71,2*yedge,2.66)
    b.box(panel,s*(x0-.47),0,2.36,.67,2*yedge,.591)
    for y in grid(42,85):
        if min(abs(y-u) for u in (-34,0,34))<3.6:continue
        b.box(grille,s*(x0-.396),y,1.113,.16,.842,1.091)
        b.box(glasses[2],s*(x0-.493),y,1.174,.059,.733,.949)
    for y in (-34,0,34):
        b.box(dark,s*(x0-.44),y,.154,.283,5.14,2.09)
        for t in grid(6,4.97,y):
            b.box(studio,s*(x0-.602),t,.201,.087,.729,1.86)
    for q in (-1,1):
        b.box(alloy,s*(x0-.71),q*21.54,3.75,.083,43,.068)
    for y in grid(63,86.4):b.box(alloy,s*(x0-.71),y,2.87,.059,.059,.92)
    for t in grid(12,86.4):
        for y in grid(5,6.87,t):
            b.box(white,s*(x0-.709),y,2.934,.038,.031,.79)
    for j in range(rows):
        x=x0+j*d
        z=2.99+j*rise
        end=yedge if not west or j<14 else yedge-2.24*(j-13)
        b.box(terrace,s*x,0,2.64,d+.001,end*2,z-2.64)
        b.box(cap(white),s*(x-d*.43),0,z-.067,d*.132,2*end,.073)
        for q in (-1,1):
            # Blue flanking terraces with a pale concrete zone either side
            # of the central reserved seats. East mixes blues throughout.
            a=28.13 if west else .77
            c=min(end-.61,40.89)
            if c>a:
                b.box(sky if west or j%3 else sea,s*x,q*(a+c)/2,z-.093,d,c-a,.117)
                b.box(marine if west else sky,s*(x-d*.5),q*(a+c)/2,z-.322,
                      .037,c-a,.319)
            for t in (12.14,27.31,41.77):
                if t+.64>end:continue
                b.box(cap(sea),s*x,t*q,z+.018,d,1.28,.05)
                b.box(cap(terrace),s*(x+d*.25),t*q,z+.067,d*.492,1.26,rise*.47)
            if west and j>=13:
                b.box(terrace,s*x,end*q,2.46,d,.32,z-1.61)
        if west:
            b.box(cap(sea),s*x,0,z,.7,.81,.043)
    # Section tunnels at the two outer stairs and the central passages.
    for t in (-1,1):
        for k,y in [(1,39.65),(7,25.57),(7,13.87)]:
            passage(b,s,x0+d*k,t*y,2.99+k*rise)
        if west:passage(b,s,x0,t*6.32,2.99)
    for y in grid(5,74):
        if west and abs(y)<.1:continue
        x=x0-1.89
        b.box(terrace,s*x,y,.18,.73,8.57,.377)
        b.box(glass,s*(x+.41),y,.49,.093,8.57,1.32)
        b.box(cap(white),s*x,y,1.79,1.22,8.64,.103)
        for t in grid(9,8.6,y):b.box(alloy,s*(x+.46),t,.37,.081,.081,1.44)
    if west:
        b.box(panel,-back,0,.14,.64,43,13.22)
        for t in (-1,1):
            for y in grid(10,21.8,t*32.3):
                h=13.29-(abs(y)-21)*.184
                b.box(panel,-back,y,.159,.68,2.182,h)
                b.box(glasses[1],-back-.38,y,1.33,.157,1.06,1.29)
    else:
        b.box(panel,back,0,.16,.55,87.19,2.66)
        b.box(brick,back-.09,0,3.09,.4,82.77,4.44)
        b.box(white,back,0,7.47,.97,86.9,1.07)
        for y in grid(9,86):
            b.box(dark,back+.332,y,.31,.136,8,2.02)
            for z in grid(10,4.11,5.34):b.box(copper,back+.188,y,z,.33,9.19,.166)
        for y in grid(10,95.6):
            b.box(white,back+.27,y,.124,.76,.52,7.89)
        # Matching external access stairs and intermediate landing in 全局.jpg.
        for sign in (-1,1):
            for i in range(21):
                y=sign*(14.46-i*.421)
                z=.16+i*.167
                b.box(cap(terrace),back+2.27,y,z,3.23,.43,.207)
                if i%4==0:
                    for x in (back+.77,back+3.82):b.pole(alloy,x,y,z+.18,.037,.97,n=6)
            for x in (back+.77,back+3.82):
                b.line(alloy,(x,sign*14.46,1.31),(x,sign*6.04,4.65),.082)
                b.line(panel,(x,sign*14.46,.187),(x,sign*6.04,3.53),.28)
            b.box(panel,back+2.27,sign*5.63,.18,.42,.42,3.39)
        b.box(cap(white),back+2.27,0,3.466,3.25,11.86,.241)
        balustrade(b,back+3.89,0,3.7,11.81)
    finish(b,side+'看台 · 台阶、出入口与后勤用房')


def end_wings(b):
    # Six stepped rows on each curved wing; the open ends remain unobstructed.
    for s in (-1,1):
        for t in (-1,1):
            a0={(1,1):0,(1,-1):-.627,(-1,1):pi-.627,(-1,-1):pi}[s,t]
            # Begin clear of the straight section to avoid doubled terrace faces.
            if s*t>0:a0+=.022
            for j in range(6):
                radius=53.55+j*.916
                z=2.996+.406*j
                disc(b,cap(sea if j%2 else sky),0,t*H,z,radius,radius+.92,a0,.605,38)
                for k in range(38):
                    a=a0+(k+.5)*.605/38
                    b.box(white,(radius+.049)*cos(a),t*H+(radius+.049)*sin(a),
                          .181 if not j else z-.412,.115,radius*.0161,
                          z-.181 if not j else .408,a)
            for k in range(32):
                a=a0+(k+.5)*.605/32
                b.box(panel,59.11*cos(a),t*H+59.11*sin(a),.158,.254,1.144,5.64,a)
                if k%3==1:b.box(grille,59.28*cos(a),t*H+59.28*sin(a),1.34,.154,.93,.61,a)
            for a in (a0,a0+.605):
                for j in range(6):
                    r=54.01+j*.916
                    b.box(terrace,r*cos(a),t*H+r*sin(a),.135,.93,.18,2.84+j*.408,a)
    finish(b,'四角弧形副看台')


def membrane(b):
    # Eleven white sails between twelve transverse trusses. The textile dips
    # towards the valley cables and rises sharply around each tension ring.
    ribs=[-45.2,-38.7,-30.5,-20.6,-11.8,-3.96,3.96,11.8,20.6,30.5,38.7,45.2]
    def point(u,v):
        i=min(10,int(v))
        f=v-i
        y=ribs[i]*(1-f)+ribs[i+1]*f
        arch=1-(y/45.2)**2
        bulge=sin(pi*f)**2
        distance=sqrt(((u-.575)*2.96)**2+((f-.5)*1.93)**2+.0027)
        peak=max(0,1-distance)**2
        z=(12.78+6.11*arch+1.22*(1-u)+.71*sin(pi*u)
           +3.89*peak+bulge*(1.21*(1-u)**5+.45*u**5+.35))
        return Vector((-46.27-22.38*u+.37*bulge*(1-u)**3,y,z))
    nx,ny=28,176
    n=nx+1
    verts=[point(i/nx,j*11/ny) for j in range(ny+1) for i in range(nx+1)]
    b.geom(fabric,verts,[(k,k+n,k+n+1,k+1) for k in range(n*ny) if k%n!=nx])
    for u in (0,1):
        for j in range(ny):
            b.line(alloy,point(u,j*11/ny),point(u,(j+1)*11/ny),.117)
    for j in range(11):
        peak=point(.575,j+.5)
        b.pole(alloy,*peak,.278,.171,.228,n=12)
        for k in (j,j+1):
            for u in (.21,.48,.77):
                b.line(alloy,point(u,k),peak-Vector((0,0,.154)),.061)
        for k in range(12):
            a=point(k/12,j+.5)
            c=point((k+1)/12,j+.5)
            b.line(alloy,a-Vector((0,0,.081)),c-Vector((0,0,.081)),.073)
    for j,y in enumerate(ribs):
        a=point(1,j)
        mast=Vector((a.x-.147,y,a.z+4.06))
        anchor=Vector((-70.21,y,.52))
        b.box(panel,-70.21,y,.131,.84,.86,.49)
        b.line(alloy,(-67.48,y,.17),mast,.245)
        b.line(duct,anchor,mast,.061)
        for t in (-1,1):
            b.line(alloy,(-67.48,y,.161),(-65.46,y+t*1.21,a.z-.19),.145)
            b.line(duct,mast,point(.36,j)+Vector((0,t*.24,0)),.054)
        for i in range(17):
            p=point(i/17,j)
            q=point((i+1)/17,j)
            low=p-Vector((0,0,1.17+.33*sin(pi*i/17)))
            end=q-Vector((0,0,1.17+.33*sin(pi*(i+1)/17)))
            b.line(alloy,low,end,.117)
            for s in (-1,1):
                q1=q+Vector((0,s*.34,-.1))
                p1=p+Vector((0,s*.34,-.1))
                b.line(alloy,p1,q1,.098)
                b.line(alloy,low,q1,.061)
                b.line(alloy,low,p1,.063)
            if i in (0,4,11):
                b.box(grille,low.x,low.y,low.z-.58,.47,.514,.57)
                b.box(bulb if NIGHT else ivory,low.x+.251,low.y,low.z-.49,.065,.42,.36)
        if j in (1,3,8,10):
            floor=8.95 if j in (1,10) else 12.37
            for t in (-1,1):
                top=point(.524,j)
                b.line(alloy,(-57.98,y,floor),top+Vector((0,t*.87,-1)),.219)
    finish(b,'西看台 · 十一峰白色张拉膜与空间桁架')


duct=mat('体育场 · 拉索','A8B4BC',.43,.5)


def perimeter(b):
    for s in (-1,1):
        mid=H*s
        for j in range(90):
            a=pi*(j+.5)/90+(pi if s<0 else 0)
            if abs(cos(a))>.786 or abs(cos(a))<.068:continue
            x=53.37*cos(a)
            y=53.37*sin(a)+mid
            b.pole(grille,x,y,.131,.047,3.07,n=6)
            for z in (.25,1.57,3.11):
                b.line(grille,(x,y,z),(53.37*cos(a+pi/90),mid+53.37*sin(a+pi/90),z),.059)
        # Keep the blue apron and pavement intact by using the existing outer
        # service roads as the only approach routes.
        for t in (-1,1):
            x=s*48.8
            y=t*80.25
            b.box(terrace,x,y,.103,1.63,1.57,.69)
            b.pole(white,x,y,.789,.31,23.61,.152,n=12)
            b.box(grille,x,y,24.26,4.73,.27,.74)
            for u in grid(7,4.65,x):
                b.box(white,u,y,24.29,.54,.41,.681)
                b.box(bulb if NIGHT else ivory,u,y-.224*t,24.35,.43,.086,.461)
    finish(b,'蓝色外圈 · 端部围网与场地照明')


def clear_stadium(scene):
    """Apply after sitework and undergrowth. Keep the approach streets planted."""
    c,s=cos(A),sin(A)
    count=0
    for ob in scene.objects:
        if (ob.type!='MESH' or ob.parent or ob.hide_render or ob.location.z>1.65
            or not ob.name.startswith(('林地 ·','行道树 ·','乔木 ·','雪松 ·','冬枝 ·'))):continue
        x,y=ob.location.x-X,ob.location.y-Y
        u,v=c*x+s*y,c*y-s*x
        gap=max(0,abs(v)-H)
        if (hypot(u,gap)<54.6 or (-71.5<u<69.4 and abs(v)<46.9)
                or (abs(v)<79 and hypot(u,gap)<60.2)
                or (abs(abs(u)-48.8)<1.82 and abs(abs(v)-80.25)<1.82)):
            ob.hide_render=True
            ob.hide_viewport=True
            count+=1
    print('Stadium footprint clearance',count,flush=True)


def build_stadium(b):
    track_and_field(b)
    grandstand(b,-1)
    grandstand(b,1)
    centre(b)
    booth(b)
    end_wings(b)
    membrane(b)
    perimeter(b)
    clear_stadium(scene)
