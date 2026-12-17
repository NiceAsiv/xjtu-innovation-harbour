# SPDX-FileCopyrightText: 2026 NiceAsiv
# SPDX-License-Identifier: GPL-3.0-or-later
"""Lighting-dependent finishes; all textures are procedural."""
from geometry import *
from options import MODE
SNOW=MODE=='snow'
RAIN=MODE=='rain'
GOLD=MODE in ('gold','gate')
NIGHT=MODE in ('rain','blue')
def rgb(c):
    if not isinstance(c,str):return c
    return tuple((v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4) for v in (int(c[j:j+2],16)/255 for j in (0,2,4)))
def mat(name,color,rough=.65,metal=0,em=0,ec=None,texture=0,bump=0,wet=False):
    col=rgb(color)
    m=bpy.data.materials.new(name)
    m.use_nodes=True
    m.diffuse_color=(*col,1)
    tree=m.node_tree
    bs=tree.nodes.get('Principled BSDF')
    bs.inputs['Base Color'].default_value=(*col,1)
    bs.inputs['Metallic'].default_value=metal
    bs.inputs['Roughness'].default_value=rough
    if em:
        bs.inputs['Emission Color'].default_value=(*rgb(ec or color),1)
        bs.inputs['Emission Strength'].default_value=em
        m.cycles.emission_sampling='NONE'
    def node(kind,x,y):
        n=tree.nodes.new('ShaderNode'+kind);n.location=(x,y);return n
    link=tree.links.new
    if texture or bump or wet:
        pos=node('NewGeometry',-1060,270)
        def noise(scale,y):
            n=node('TexNoise',-835,y)
            n.inputs['Scale'].default_value=scale
            n.inputs['Detail'].default_value=3
            link(pos.outputs['Position'],n.inputs[0]);return n.outputs[0]
        if texture:
            ramp=node('ValToRGB',-560,385)
            for e,t,v in zip(ramp.color_ramp.elements,(.23,.76),(.57,1.21)):
                e.position=t;e.color=(*(a*v for a in col),1)
            link(noise(texture,450),ramp.inputs[0]);link(ramp.outputs[0],bs.inputs['Base Color'])
        if wet and RAIN:
            bs.inputs['Coat Weight'].default_value=.88
            bs.inputs['Coat IOR'].default_value=1.43
            ramp=node('ValToRGB',-535,-250)
            for e,t,v in zip(ramp.color_ramp.elements,(.395,.62),(.033,.31)):
                e.position=t;e.color=(v,v,v,1)
            link(noise(.26,-305),ramp.inputs[0]);link(ramp.outputs[0],bs.inputs['Coat Roughness'])
            bump=.008
        if bump:
            n=node('Bump',-360,20)
            n.inputs['Strength'].default_value=.32
            n.inputs['Distance'].default_value=bump
            link(noise(7,50),n.inputs['Height'])
            link(n.outputs[0],bs.inputs['Normal'])
    return m
stone=mat("珍珠白石材","E3D4BE",.54,texture=.68,bump=.003)
cream=mat("塔楼 • 浅米色砂岩","CFBEAC",.64,texture=.8)
ivory=mat("线脚 • 汉白玉","F4EADB",.5)
ash=mat("阴角灰石","978C83")
slate=mat("铝制栏板","43434D",.42,.38)
dark=mat("立挺 • 氟碳灰","232833",.35,.36)
black=mat("黑钢","111722",.38,.51)
brick=mat("深红陶砖","763835",.78,texture=.65,bump=.006)
brick2=mat("砖红扶壁","93453F",.67,texture=.48)
copper=mat("耐候钢","63332E",.49,.42,texture=.17)
bronze=mat("青铜","725036",.31,.66)
white=mat("清水混凝土","DBE1DE",.65,texture=.5)
museum=mat("浅锌板","9CABAF",.43,.33,texture=.25)
peach=mat("宿舍 • 赭石","BE8C78")
pale=mat("宿舍 • 陶土","AB6960")
roof=mat("红瓦","CB694F",.68,texture=2.9,bump=.014)
ridge=mat("屋脊","F59C75",.55)
dormerroof=mat("老虎窗 • 瓦","B3563D",.6)
topstone=mat("石顶","ADA59B")
greenroof=mat("浅绿金属屋顶","90AF9C",.55,.18)
glasses=[mat("幕墙 • "+col,col,.15,.48,.05 if NIGHT else 0) for col in ("192935","2D4554","1E3242","466073","263541")]
L=2.75 if RAIN else 3.55 if MODE=="blue" else 1.15 if GOLD else 1.65 if SNOW else .15
lit=[mat("灯火 • "+col,"7B6350",.24,.16,L*e,col) for col,e in [("FFB55D",1.5),("FFC778",.67),("FFDEA6",1.02),("FFEBCD",.49),("FF9F4C",.42)]]
def pane(k=1):
    warmth=.54 if RAIN else .48 if NIGHT else .135 if GOLD else .253 if SNOW else .018
    return choice(lit if random.random()<k*warmth else glasses)
gold=mat("鎏金","E3A148",.32,.65,.18*L,"FFA137")
red=mat("朱砂","CB201A",.46,.15,.16,"F83112")
sign=mat("铜字","973111",.39,.35,.13*L,"FF500F")
light=mat("檐下灯带","FFCE82",.38,0,L*3.0,"FFAF4D")
bulb=mat("灯芯","FFE1AD",.28,0,L*7.8,"FFC16F")
snow=mat("新雪","F3FAFF",.92,texture=.5,bump=.03)
grass=mat("草地","628044",.89,texture=.32,bump=.06)
plant=mat("绿篱","355D37",.8,texture=1.25)
leaves=[mat("叶 • "+str(i),c) for i,c in enumerate((["374A43","516851","526757","425A4B","627763","3E5444"] if SNOW else ["164925","527625","83A634","325C1D","2D581B","91AC3D","A3A441","598232","73952D"]))]
for m in leaves:
    bs=m.node_tree.nodes.get('Principled BSDF')
    bs.inputs['Specular IOR Level'].default_value=.205
    bs.inputs['Emission Color'].default_value=m.diffuse_color
    bs.inputs['Emission Strength'].default_value=.071 if NIGHT else .087
    m.cycles.emission_sampling='NONE'
trunk=mat("树干","544036",.89,texture=3.52,bump=.021)
tarmac=mat("沥青","40444A",.72,texture=2,wet=True)
tile=mat("广场 • 暗纹石","898784" if not RAIN else "555964",.53,texture=.59,wet=True)
pave=mat("广场 • 花岗岩","CEC5B7" if not RAIN else "8A8988",.48,texture=1.6,wet=True)
pave2=mat("广场 • 浅边","E5DBCC" if not RAIN else "AFAEAC",.55,texture=1.5,wet=True)
water=mat("水面","1A535D",.113,.28,bump=.009 if RAIN else .004)
track=mat("塑胶","BA6659")
pitch=mat("草坪","275F39")
court=mat("网球场","388879")
seat=mat("看台","3C86B7")
paint=mat("标线","EEEEDE")
pv=mat("光伏","223B50",.19,.55)
back=mat("远景","858E99")
haze=mat("远山","56667A")
def cap(m):
    return snow if SNOW else m
turf=cap(grass)
