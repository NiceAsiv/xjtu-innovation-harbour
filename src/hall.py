# SPDX-FileCopyrightText: 2026 NiceAsiv
# SPDX-License-Identifier: GPL-3.0-or-later
from materials import *
import json
# Hanying Hall. The 8-storey window fields, pairs of deeply set upper
# windows, vertical pier order and 4-step central silhouette are traced
# from the north court, west hillside and two south-axis photographs.
from functools import lru_cache as _cached
_rng=random.Random(99271)

def _stone_panel(name,main,alternate,edge,rough=.61):
    m=mat(name,main,rough,bump=.002)
    tr=m.node_tree;link=tr.links.new
    def node(t,x,y):
        n=tr.nodes.new('ShaderNode'+t);n.location=(x,y);return n
    geo=node('NewGeometry',-1360,840)
    split=node('SeparateXYZ',-1160,820);link(geo.outputs['Position'],split.inputs[0])
    plus=node('Math',-932,831);plus.operation='ADD'
    link(split.outputs[0],plus.inputs[0]);link(split.outputs[1],plus.inputs[1])
    uv=node('CombineXYZ',-747,777)
    link(plus.outputs[0],uv.inputs[0]);link(split.outputs[2],uv.inputs[1])
    n=node('TexBrick',-514,832);n.offset=0
    for socket,c in zip(('Color1','Color2','Mortar'),(main,alternate,edge)):
        n.inputs[socket].default_value=(*rgb(c),1)
    for socket,v in [('Scale',1.),('Brick Width',1.33),('Row Height',.864),('Mortar Size',.012),('Mortar Smooth',.55)]:
        n.inputs[socket].default_value=v
    link(uv.outputs[0],n.inputs[0]);link(n.outputs['Color'],tr.nodes.get('Principled BSDF').inputs['Base Color'])
    return m

_shell=_stone_panel('涵英楼 · 暖灰干挂石板','D8C9B7','CCBBAF','827871')
_reveal=_stone_panel('涵英楼 · 暗缝与窗间墙','C1B5AB','CCBCAC','827873')
_pier=_stone_panel('涵英楼 · 叠皮石柱','E6D9CA','DCCBBB','9F938A',.49)
_granite=_stone_panel('涵英楼 · 深灰花岗岩基座','786659','796E65','50463E',.44)
_frame=mat('涵英楼 · 窗框','30333A',.34,.49)
_metal=mat('涵英楼 · 阳极氧化铝','A19785',.27,.47)
_gilt=mat('涵英楼 · 铜质阳文','CB8040',.3,.65,.18*L,'C68245')
_glass=[mat('涵英楼 · 蓝灰玻璃 '+c,c,.112,.42) for c in ('203245','26374B','192C3D','243A4A','31445A','2F4555')]
_lanterns=[mat('涵英楼 · 办公灯 '+c,'44505C',.24,.18,L*v,c) for c,v in [('FFE2A7',.51),('FFEACB',.101),('FFDA99',.314),('E4EBD3',.158),('DEE8E1',.64),('DFF3FA',.083)]]
_brass_strip=mat('2700K 线性洗墙灯','DB9957',.29,.45,(7.95 if NIGHT else 1.1 if GOLD else .045),'FFAE4C')
_shadow=mat('檐下阴影槽','665455',.65)
_crownback=mat('塔冠 · 釉面底板','322B2A',.37,.35)

@_cached(None)
def _wash(z,h):
    # Confine the simulated indirect wash to that particular pilaster or stone band.
    if not (NIGHT or GOLD):return _pier
    m=_pier.copy();m.name='檐灯漫射 · %g m'%z
    tr=m.node_tree;link=tr.links.new
    geo=next(n for n in tr.nodes if n.type=='SEPXYZ')
    rg=tr.nodes.new('ShaderNodeMapRange');rg.location=(-852,-378)
    link(geo.outputs[2],rg.inputs[0])
    rg.inputs[1].default_value=z;rg.inputs[2].default_value=z+h
    ramp=tr.nodes.new('ShaderNodeValToRGB');ramp.location=(-575,-415)
    scale=1 if NIGHT else .144
    cr=ramp.color_ramp
    for i,(f,v) in enumerate([(0.,4.5),(1.,0.),(.078,2.2),(.3,.63),(.68,.087)]):
        e=cr.elements[i] if i<2 else cr.elements.new(f)
        e.position=f;e.color=(scale*v,scale*v*.425,scale*v*.086,1)
    link(rg.outputs[0],ramp.inputs[0])
    bs=tr.nodes.get('Principled BSDF')
    bs.inputs['Emission Strength'].default_value=1
    link(ramp.outputs[0],bs.inputs['Emission Color'])
    m.cycles.emission_sampling='NONE'
    return m

def _window(b,x,y,z,w,h,split=False,prob=1.,litdoor=False):
    # Exterior faces look down -Y. Recess carries a narrow stone shadow and two glazing bars.
    show=litdoor or _rng.random()<prob*(.28 if NIGHT else .097 if GOLD else .13 if SNOW else .011)
    pane=_rng.choice(_lanterns if show else _glass)
    b.box(_frame,x,y,z,w,.107,h)
    b.poly(pane,[(x+u*w,y-.058,z+v*h) for u,v in [(-.477,.02),(.477,.02),(.477,.975),(-.477,.975)]])
    bars=(-.16,.16) if split else (0,)
    for f in bars:b.box(_frame,x+f*w,y-.084,z,.067,.072,h)
    for f in (.282,.759):b.box(_frame,x,y-.085,z+h*f,w,.074,.076)
    if show:
        b.box(_lanterns[3],x,y-.063,z+.847*h,w*.7,.007,.065)
        width=w*_rng.uniform(.12,.32)
        b.box(_rng.choice(_lanterns),x+_rng.choice([-1,1])*(w*.47-width*.5),y-.065,z+h*.06,width,.008,h*.83)

def _frieze(b,w,z,y,h):
    b.box(_shell,0,y+.27,z,w,.88,h)
    b.box(_shadow,0,y-.183,z+h*.36,w,.04,h*.43)
    b.box(_wash(z+.12,h*.83),0,y-.212,z+.11,w,.062,h*.57)
    b.box(cap(_pier),0,y-.138,z+h-.227,w+.12,.53,.24)
    for x in grid(round(w/.39),w):
        b.box(_pier,x,y-.258,z+h*.649,.205,.131,h*.212)
    b.box(_brass_strip,0,y-.285,z+.079,w,.099,.088)

def _fin(b,x,y,z,h,w,lit=True):
    # Art Deco piers end in a small triangular stone kick, two stepped ribs and a weathered cap.
    b.box(_shell,x,y,z,w,1.15,h-.29)
    b.box(_pier,x,y-.545,z+.09,w*.74,.47,h)
    b.box(_wash(z+.15,min(h*.68,5.4)) if lit else _pier,x,y-.797,z+.15,w*.438,.224,h+.18)
    b.box(cap(_pier),x,y-.704,z+h+.33,w*.48,.49,.095)
    q=z+h-3.87
    b.box(_pier,x,y-.943,q,w*.516,.26,4.25)
    b.poly(_gilt,[(x-w*.26,y-1.079,q),(x+w*.26,y-1.079,q),(x,y-1.079,q+w*.26)])

def _facade(w,h,n):
    b=Batch();step=w/n;base=9.65
    b.box(_reveal,0,.368,base,w,1.28,h-base)
    dz=(h-base-1.22)/8
    for i,x in enumerate(grid(n,w)):
        for k in range(8):
            z=base+.83+k*dz
            ww=step*.541;hh=dz*.619
            if k<7:
                _window(b,x,-.348,z,ww,hh,True)
            else:
                for s in (-1,1):_window(b,x+s*ww*.303,-.35,z-.02,ww*.48,hh+.18)
            for s in (-1,1):
                b.box(_shell,x+s*step*.389,-.316,z-.84,step*.188,.257,dz-.011)
            b.box(_shell,x,-.347,z-.756,step*.615,.271,.622)
            b.box(cap(_pier),x,-.452,z-.135,ww+.19,.373,.136)
        for k in (0,1):
            _window(b,x,-.24,.32+4.48*k,step-.14,4.34,True,.64)
        for z in (.39,4.72,8.99):b.box(slate,x,-.314,z,step,.3,.192)
    for j in range(n+1):
        x=-w/2+j*step;strong=j%2==0
        b.box(_shell,x,-.409,base,.98 if strong else .68,.945 if strong else .58,h-base+(.48 if strong else -.47))
        b.box(_pier,x,-.83 if strong else -.69,base+.26,.49 if strong else .39,.224,h-base-.39)
        if strong:
            b.box(_wash(h-3.35,3.12),x,-1.016,h-3.35,.76,.262,3.89)
            b.box(cap(_pier),x,-.782,h+.518,1.03,.82,.128)
            b.box(_shell,x,-1.76,.21,1.49,2.12,base)
            b.box(_pier,x,-1.92,.57,1.12,2.31,base-.71)
            b.box(_granite,x,-1.9,.15,1.67,2.49,.81)
            b.box(_pier,x,-1.81,base-.914,1.68,2.54,.54)
        else:
            b.box(_wash(h-4.71,3.73),x,-.81,h-4.71,.481,.163,3.61)
    b.box(_shell,0,-1.164,base-.34,w,4.023,.997)
    _frieze(b,w,base+.19,-3.056,1.38)
    _frieze(b,w,h-1.55,-.75,1.62)
    return b.mesh('涵英楼 · 八排分格窗和双层柱廊')

def _fluted(w,h,base,cols,rows,peaks=True,lit=True):
    b=Batch();pitch=w/cols;dy=(h-base-2.16)/rows
    b.box(_reveal,0,.15,base,w,.8,h-base)
    for x in grid(cols,w):
        for k in range(rows):
            z=base+k*dy
            _window(b,x,-.385,z+.07,pitch-.098,dy*.698,False,.416)
            b.box(_frame if k%2==0 else _shell,x,-.393,z+dy*.71,pitch-.047,.13,dy*.302)
    for i in range(cols+1):
        x=-w/2+i*pitch
        if i in (0,cols):
            _fin(b,x,-.397,base,h-base+.49,1.42,lit)
        else:
            b.box(_wash(base+1.14,7.91) if lit else _pier,x,-.486,base,.596,.715,h-base-1.24)
            b.box(cap(_pier),x,-.527,h-2.56,.637,.78,.134)
    if peaks:
        for s in [-1,1]:
            x=s*(w/2+1.023)
            b.box(_shell,x,-.236,base,1.15,1.38,h-base+.52)
            b.box(_pier,x,-.672,h-4.29,.734,1.,5.59)
    _frieze(b,w,h-2.22,-.632,2.28)
    return b.mesh('涵英楼 · 竖向玻璃与凹槽')

def _crown():
    b=Batch()
    b.box(_crownback,0,.056,76.942,7.28,.442,7.224)
    for s in (-1,1):
        for f,width in [(3.447,.081),(3.577,.024)]:
            b.box(_gilt,s*f,-.192,80.545-f,width,.093,2*f)
            b.box(_gilt,0,-.192,80.545+s*f,2*f,.091,width)
        _fin(b,s*4.198,-.26,72.96,15.39,1.62)
        b.box(_shell,s*5.344,.322,73.2,1.273,1.726,14.38)
        b.box(_reveal,s*6.23,.601,73.423,.68,1.435,14.041)
    b.box(_shell,0,-.045,73.26,7.88,.62,2.725)
    b.box(_shadow,0,-.219,75.786,7.45,.356,.91)
    for x in grid(10,7.257):
        b.box(_pier,x,-.426,75.693,.363,.296,1.05)
    b.box(cap(_pier),0,-.282,76.608,7.813,.826,.294)
    b.box(_brass_strip,0,-.447,76.894,6.89,.248,.062)
    b.box(_shell,0,-.012,84.123,7.841,.713,3.371)
    b.box(_shadow,0,-.339,84.582,7.252,.107,1.536)
    for x in grid(28,7.231):
        b.box(_pier,x,-.399,84.549,.168,.199,1.646)
    for z,h in [(84.111,.473),(86.164,.331),(87.55,.236)]:
        b.box(cap(_pier),0,-.299,z,7.69,.634,h)
    for s in (-1,1):
        b.box(_shell,s*3.674,1.731,87.478,1.596,1.128,1.137)
        b.box(cap(_pier),s*3.674,1.731,88.612,1.629,1.16,.16)
    b.box(cap(_pier),0,1.826,87.57,7.049,.417,.367)
    return b.mesh('涵英楼 · 塔冠与浮框')


def _door():
    b=Batch()
    b.box(_reveal,0,.481,.3,20.25,1.41,16.53)
    b.box(_frame,0,-.439,1.265,8.6,.52,7.915)
    for x in grid(6,7.61):
        _window(b,x,-.85,1.3,1.19,3.48,False,1,NIGHT and abs(x)<1)
        b.box(bronze,x+.57,-.947,1.28,.071,.121,3.6)
        for j in (-1,1):b.box(_metal,x+j*.352,-1.047,2.34,.049,.189,.719)
    for x in grid(3,7.56):_window(b,x,-.855,5.35,2.39,3.41,True,1,NIGHT)
    for s in (-1,1):
        for j,(x,depth,H,w) in enumerate([(4.33,3.,10.43,1.23),(5.64,5.336,14.91,1.36),(7.29,4.69,18.87,1.7),(9.06,3.66,19.7,1.65)]):
            b.box(_shell,x*s,-depth*.48,1.255,w,depth+.55,H)
            b.box(_wash(2.415,7.3),x*s,-depth-.301,2.415,w*.855,.505,H-1)
            for t in (-1,0,1):
                b.box(_pier,x*s+t*w*.305,-depth-.556,2.44,.105,.146,H-1.15)
            b.box(_granite,x*s,-depth*.5,.28,w+.21,depth+1.48,2.13)
            b.box(_brass_strip,x*s,-depth-.649,2.416,w*.86,.086,.096)
        b.box(_shell,s*14.276,2.499,9.344,8.85,6.68,5.66)
        b.box(_wash(9.6,4.14),s*14.276,-.92,9.6,8.9,.332,4.52)
        b.box(_brass_strip,s*14.276,-1.116,9.511,8.9,.134,.145)
        _fin(b,s*16.8,.02,1.31,15.56,1.631)
        _fin(b,s*19.98,.33,1.29,12.71,1.22)
    b.box(_shell,0,-2.53,9.048,14.96,6.03,7.32)
    b.box(_wash(10.58,5.71),0,-5.51,10.33,11.03,.708,4.59)
    for sx in (-1,1):b.box(_pier,sx*5.594,-5.722,10.255,.19,.521,4.81)
    for z in [9.001,10.271,14.941,15.86]:b.box(_pier,0,-5.63,z,11.38,.56,.25)
    for z in [10.54,14.776,16.17]:b.box(_brass_strip,0,-5.813,z,10.93,.233,.097)
    for z in (9.28,15.2):
        b.box(_shadow,0,-5.526,z,11.23,.073,.693)
        for u in grid(35,11.1):b.box(_shell,u,-5.697,z,.19,.24,.722)
    b.box(_granite,0,-2.68,.12,25.6,6.745,1.127)
    b.plane(cap(_pier),0,-3.1,1.265,25.86,6.067)
    for j in range(7):
        w=26.19+j*.74;z=1.25-j*.157
        b.box(_granite,0,-6.208-.423*j,.113,w,.457,z-.115)
        b.box(cap(_pier),0,-6.21-.423*j,z-.06,w+.053,.501,.073)
    for x in (-11.8,11.8):
        for j in [0,1,2]:
            z=1.25-j*.472;y=-6.228-j*1.269
            b.pole(_metal,x,y,z,.052,1.055,n=8)
        b.line(_metal,(x,-6.228,2.298),(x,-8.995,1.282),.093)
    return b.mesh('涵英楼 · 门厅与花岗岩台阶')

def _upper_gardens():
    # Aerial 00:27 and 01:21 show a planted roof-line between the end cores
    # and low glass lounges. The positions of ducts are indicative.
    from planting import tree
    saved=random.getstate()
    random.seed(8493)
    rng=random.Random(4508)
    b=Batch()
    for s in (-1,1):
        for x in (31,61):
            b.box(cap(pave2),s*x,5.25,46.41,18.75,3.82,.14)
            for j in range(2):
                y=8.98+17.67*j
                for u in grid(7,16.6):
                    tree(s*(x+u+rng.uniform(-.5,.5)),y+rng.uniform(-.67,.67),47.12,rng.uniform(.254,.457))
            for u in grid(14,18.4):
                b.box(cap(_pier),s*(x+u),5.21,46.549,1.282,3.74,.052)
        for x in (26.79,64.57):
            for y in (14.75,18.51,22.05):
                tree(s*x,y,47.147,rng.uniform(.42,.59))
        for t in (-1,1):
            # Step up over the short return to the terminal core.
            b.box(cap(_pier),s*85+t*13.7,-4.1,46.338,.447,78.74,.619)
            b.box(cap(plant),s*85+t*11.14,-4.6,46.39,3.93,57.36,.552)
            for y in grid(16,54.58,-4.76):
                tree(s*85+t*11.14+rng.uniform(-.42,.42),y,46.812,rng.uniform(.215,.39))
            b.box(_metal,44*s+8.31*t,27,46.443,.22,8.5,3.55)
            for k in grid(3,9.23,27):
                b.box(cap(pv),44*s+t*3.94,k,50.548,7.69,2.921,.098)
        b.box(cap(pave2),s*44,17.64,46.44,6.97,14.29,.19)
        for y in (5.03,-18.11):
            b.box(_shell,85*s,y,46.437,12.93,10.06,.24)
            b.box(_metal,85*s,y,46.701,1.085,8.11,.576)
            for k in grid(5,7.9,y):
                for t in (-1,1):
                    x=s*85+t*3.12
                    b.box(_metal,x,k,46.679,3.61,1.358,1.07)
                    b.box(cap(_pier),x,k,47.73,3.69,1.378,.11)
                    for u in (-.74,.74):
                        b.pole(_frame,x+u,k,47.832,.51,.087,n=12)
                        b.pole(ash,x+u,k,47.877,.207,.074,n=8)
                b.box(_shell,85*s,k,46.743,2.75,.376,.368)
        for i in range(3):
            x=(s*85)+2.17*(i-1)
            b.pole(ash,x,-8.11,46.43,.327,2.13,n=10)
            b.pole(cap(_pier),x,-8.11,48.53,.404,.116,n=10)
        # Service elevator and low ventilation ducts behind the tower.
        b.box(_reveal,5.47*s,31.14,64.268,3.46,3.144,1.123)
        b.box(cap(_pier),5.47*s,31.14,65.386,3.624,3.302,.196)
        for y in grid(3,2.369,31.14):
            b.box(_metal,5.47*s,y,65.58,3.336,.175,.132)
        for k in (1.46,2.01):
            b.box(_metal,s*k,31.83,64.286,.346,6.17,.362)
            b.box(_metal,s*k,31.83,64.654,.346,.156,.137)
    b.done('涵英楼 · 屋顶绿化、屋面设备与检修步道')
    random.setstate(saved)

def hall():
    layer('01  涵英楼  ·  Hanying Hall')
    b=Batch()
    b.box(_shell,0,18,.177,199.46,35.85,46.03)
    b.box(cap(topstone),0,18,46.19,199.63,35.88,.23)
    front=_facade(51.2,46.74,12)
    side=_facade(45.4,46.74,10)
    outer=_facade(80.2,46.74,18)
    wing=_fluted(12.87,47.29,8.68,6,8,False,False)
    turret=_fluted(11.45,54.16,46.3,5,1,False,False)
    for s in (-1,1):
        for y,rot in ((0,0),(36,pi)):repeat(front,s*45,y,0,rot)
        b.box(_shell,s*85,-21,.145,29.93,44.51,46.06)
        b.box(cap(topstone),s*85,-21,46.217,29.6,44.7,.231)
        repeat(side,s*70,-22,0,-s*pi/2)
        repeat(outer,s*100,-4.4,0,s*pi/2)
        # The north full-length elevation has a pair of terminal fluted towers,
        # matching the two southern returns either side of the courtyard.
        for y,rot in ((-45.3,0),(36.94,pi)):
            sy=1 if not rot else -1
            repeat(wing,s*85,y,0,rot)
            b.box(_shell,s*85,y+2.51*sy,.156,29.672,4.916,46.212)
            for x in grid(4,10.94,s*85):
                b.box(_glass[2],x,y-.161*sy,.62,2.74,.238,8.03)
                b.box(_pier,x+1.091,y-.46*sy,.54,.54,1.099,8.44)
            b.box(_pier,s*85,y-.392*sy,8.06,13.86,1.52,1.33)
            for t in (-1,1):
                x=s*85+t*10.75
                b.box(_shell,x,y+.08*sy,.21,6.831,1.96,46.39)
                b.box(_pier,x+2.78*t,y-.983*sy,.543,1.23,1.61,46.95)
                for k in range(5):
                    z=k*8.78+1.34
                    b.box(_frame,x,y-.929*sy,z,4.37,.153,7.138)
                    for scale in (-1,1):
                        b.box(_rng.choice(_glass),x+scale*1.046,y-1.02*sy,z+.088,2.022,.052,6.95)
                    for f in grid(4,6.12,z+3.88):b.box(_frame,x,y-1.096*sy,f,4.38,.198,.122)
                    b.box(cap(_pier),x,y-1.015*sy,z-.219,4.47,.639,.22)
        for y in (-35.17,26.82):
            b.box(_reveal,s*85,y,46.38,15.72,15.73,7.61)
            b.box(cap(_pier),s*85,y,53.93,16.411,16.405,.39)
            for j in range(4):
                a=j*pi/2
                repeat(turret,s*85+sin(a)*7.917,y-7.917*cos(a),0,a)
        # Low green roofs and arcades framing the south square.
        b.box(_shell,s*110,-67,.134,57.88,40.72,12.29)
        roofcoat=greenroof if s>0 else mat('涵英楼 · 西侧灰色保护面层','999C91',.84,texture=.25,bump=.008)
        b.box(cap(roofcoat),s*110,-67,12.483,55.75,38.5,.23)
        if s>0:
            for j in grid(39,55.75,s*110):b.box(cap(roofcoat),j,-67,12.71,.05,38.5,.089)
        else:
            for j in grid(11,54.7,-110):b.plane(cap(ash),j,-67,12.72,.034,38)
            for j in grid(8,37,-67):b.plane(cap(ash),-110,j,12.721,55,.038)
        for a,w,d,n in [(0,58,41,12),(pi,58,41,12),(s*pi/2,41,58,9)]:
            for x in grid(n,w):
                u=s*110+x*cos(a)+d/2*sin(a);v=-67+x*sin(a)-d/2*cos(a)
                b.box(_rng.choice(_glass),u,v,.8,w/n-1.075,.38,10.13,a)
                b.box(_pier,u+cos(a)*w/n/2,v+sin(a)*w/n/2,.476,1.2,1.36,12.75,a)
                b.box(slate,u,v,7,w/n-.95,.48,.24,a)
                for f in (-.81,.81):b.box(slate,u+f*cos(a),v+f*sin(a),1.04,.09,.5,10.01,a)
            b.box(_shell,s*110+d/2*sin(a),-67-d/2*cos(a),11.28,w+.62,1.38,1.44,a)
        b.box(cap(_shell),s*75,-66,9.42,13.5,43.4,1.38)
        for x in (69.4,79.6):
            for y in grid(7,42,-66):
                b.box(_shell,s*x,y,.24,1.36,1.47,9.35)
                b.box(_pier,s*x,y,8.7,1.75,1.83,.72)
                b.box(_granite,s*x,y,.174,1.69,1.64,.62)
        b.box(_brass_strip,s*69.1,-66,9.25,.14,43,.18)
        for x in (31,61):
            b.box(cap(plant),s*x,18,46.39,19,21,.69)
            for q in grid(9,18):b.box(cap(grass),s*x+q,18,47.09,1.82,20.4,.11)
            for k in [-1,1]:b.box(cap(_shell),s*x+9.43*k,18,46.94,.31,21,.37)
        # Glazed rooftop loggias with sharp projecting slabs as seen across the playing field.
        b.box(_glass[1],44*s,27,46.399,14.5,7.12,3.521)
        b.box(cap(_pier),44*s,27,49.945,17.27,9.55,.598)
        for k in grid(10,14.54):b.box(_frame,44*s+k,27,46.4,.105,7.364,3.559)
        for k in grid(5,7.12):b.box(_frame,44*s,27+k,46.4,14.754,.088,3.559)
        for j in (-1,1):
            b.box(_metal,44*s,18+16.71*j,47.02,51,.074,.078)
            for u in grid(27,50,44*s):b.box(_metal,u,18+16.71*j,46.4,.062,.063,.682)
        if NIGHT or GOLD:
            b.box(_brass_strip,s*85,-46.431,45.249,29.19,.19,.116)
            b.box(_brass_strip,s*110,-88.193,11.29,57.81,.17,.101)
            b.box(_brass_strip,s*75,-87.87,9.66,12.58,.19,.147)
    b.done('涵英楼 · 东西楼翼与会议中心')
    # Four setbacks, 7 central window strips, pairs beside the main piers
    # and a shorter outer pair, repeated on the playing-field side.
    central=_fluted(15.56,64.13,16.21,7,10)
    secondary=_fluted(5.79,62.86,2.01,2,13,False,False)
    tertiary=_fluted(3.92,54.71,1.15,1,11,False,False)
    b.box(_shell,0,13.571,.17,18.76,48.034,63.812)
    for s in (-1,1):
        b.box(_shell,s*12.31,13.751,.15,6.77,44.071,62.55)
        b.box(_pier,s*9.567,13.677,1,1.63,50.109,63.25)
        b.box(_shell,s*18.579,14,.17,6.154,42.56,54.35)
        for y,a in [(-8.44,0),(36,pi)]:
            repeat(secondary,s*12.59,y,0,a)
            repeat(tertiary,s*18.79,y+(.933 if not a else -.633),0,a)
    for s in (-1,1):
        repeat(_fluted(42.42,54.53,12.51,13,9,False,False),21.741*s,13.92,0,s*pi/2)
        repeat(_fluted(44.39,62.59,54.56,15,2,False,False),15.731*s,13.76,0,s*pi/2)
        for y in (-8.223,35.85):b.box(_pier,s*21.283,y,.181,1.09,1.867,54.93)
        for y in grid(8,39,14):b.box(cap(_shell),s*18.79,y,54.583,5.87,.14,.135)
        b.box(_shell,8.55*s,30.14,64.02,1.21,13.158,.688)
    for x in grid(6,15.76):b.box(cap(pv),x,32.19,64.09,2.496,8.66,.157)
    repeat(central,0,-10.645)
    repeat(central,0,37.98,0,pi)
    top=_fluted(15.94,73.28,64.12,7,2)
    return_top=_fluted(27.38,73.28,64.12,10,2)
    # Closely fluted frieze at the shoulder, behind the stepped corner piers.
    for j in range(4):
        a=j*pi/2
        span=25.89 if j%2 else 14.53
        dep=(10 if j%2 else 14.869)+.997
        for u in grid(round(span/.354),span):
            b.box(_pier,u*cos(a)+dep*sin(a),12.65+u*sin(a)-dep*cos(a),71.369,.226,.191,1.49,a)
    crown=_crown()
    b.box(_shell,0,12.65,63.948,19.44,29.438,9.389)
    b.box(_shell,0,11,73.231,11.83,11.877,14.259)
    b.box(cap(_pier),0,11,87.443,9.23,9.185,.47)
    for j in range(4):
        a=j*pi/2
        repeat(return_top if j%2 else top,sin(a)*10,12.65-cos(a)*14.869,0,a)
        repeat(crown,sin(a)*6.04,11-cos(a)*6.04,0,a)
    b.done('涵英楼 · 塔冠与退台  |  88.78 m')
    _upper_gardens()
    entry=_door()
    for y,rot in [(-12.09,0),(37.91,pi)]:
        repeat(entry,0,y,0,rot)
