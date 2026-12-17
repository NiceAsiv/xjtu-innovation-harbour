# SPDX-FileCopyrightText: 2026 NiceAsiv
# SPDX-License-Identifier: GPL-3.0-or-later
"""World-space colour maps, joints, mown grass and normal detail at multiple scales."""
from materials import *
from options import procedural


def _surface(node, link, bs, uv, name, fac, depth):
    """Modulate the existing diffuse colour and normals using metre-scaled patterns."""
    if name == 'leafy_grass':
        noise = node('TexNoise', -1070, 1160)
        noise.inputs['Scale'].default_value = 3.2
        noise.inputs['Detail'].default_value = 4.5
        link(uv, noise.inputs['Vector'])
        ramp = node('ValToRGB', -823, 1160)
        low, high = ramp.color_ramp.elements
        low.position, low.color = .22, (.55, .57, .46, 1)
        high.position, high.color = .78, (1.32, 1.25, .91, 1)
        link(noise.outputs['Fac'], ramp.inputs[0])
        colour, relief = ramp.outputs[0], noise.outputs['Fac']
    else:
        pattern = node('TexBrick', -1010, 1160)
        brick = name == 'brick_wall_09'
        square = name == 'concrete_tiles_02'
        pattern.offset = 0 if square else .5
        pattern.inputs['Scale'].default_value = 5.5 if brick else 3.5
        pattern.inputs['Brick Width'].default_value = .5
        pattern.inputs['Row Height'].default_value = .17 if brick else (.5 if square else .25)
        pattern.inputs['Mortar Size'].default_value = .007 if brick else .003
        pattern.inputs['Color1'].default_value = (.81, .80, .78, 1)
        pattern.inputs['Color2'].default_value = (1.18, 1.14, 1.09, 1)
        pattern.inputs['Mortar'].default_value = (1.48, 1.56, 1.6, 1) if brick else (.22, .24, .25, 1)
        link(uv, pattern.inputs['Vector'])
        colour, relief = pattern.outputs['Color'], pattern.outputs['Fac']

    base = bs.inputs['Base Color']
    mix = node('MixRGB', -345, 820)
    mix.blend_type = 'MULTIPLY'
    mix.inputs[0].default_value = fac
    if base.links:
        link(base.links[0].from_socket, mix.inputs[1])
    else:
        mix.inputs[1].default_value = base.default_value
    link(colour, mix.inputs[2])
    link(mix.outputs[0], base)
    if depth:
        bump = node('Bump', -298, -545)
        bump.invert = name != 'leafy_grass'
        bump.inputs['Strength'].default_value = .24
        bump.inputs['Distance'].default_value = depth
        normal = bs.inputs['Normal']
        if normal.links:
            link(normal.links[0].from_socket, bump.inputs['Normal'])
        link(relief, bump.inputs['Height'])
        link(bump.outputs[0], normal)


def texture(m,name,size,fac,tone,depth=0,wall=False,garden=False):
    nt=m.node_tree;link=nt.links.new
    bs=nt.nodes.get('Principled BSDF')
    base=bs.inputs['Base Color']
    def node(k,x,y):
        o=nt.nodes.new('ShaderNode'+k);o.location=(x,y);return o
    def vmath(mode,a,b,x,y):
        v=node('VectorMath',x,y);v.operation=mode
        link(a,v.inputs[0]);v.inputs[1].default_value=b
        return v.outputs[0]
    def mix(a,b,f,mode,x,y):
        o=node('MixRGB',x,y);o.blend_type=mode;o.inputs[0].default_value=f
        link(a,o.inputs[1]);link(b,o.inputs[2]);return o.outputs[0]
    def image(name,uv,x,y,disp=False):
        n=node('TexImage',x,y)
        path=ROOT/'assets'/(name+('_Displacement.png' if disp else '_Diffuse.jpg'))
        n.image=bpy.data.images.load(str(path),check_existing=True)
        if disp:n.image.colorspace_settings.name='Non-Color'
        n.interpolation='Linear'
        link(uv,n.inputs[0])
        return n.outputs[0]
    geo=node('NewGeometry',-2250,1124)
    pos=geo.outputs['Position']
    if wall:
        sep=node('SeparateXYZ',-1990,1305);link(pos,sep.inputs[0])
        add=node('Math',-1803,1348);add.operation='ADD';link(sep.outputs[0],add.inputs[0]);link(sep.outputs[1],add.inputs[1])
        uv=node('CombineXYZ',-1570,1302);link(add.outputs[0],uv.inputs[0]);link(sep.outputs[2],uv.inputs[1])
        pos=uv.outputs[0]
    uv=vmath('MULTIPLY',pos,(1/size,1/size,1/size),-1310,1061)
    if procedural:
        _surface(node, link, bs, uv, name, fac, depth)
        return
    detail=image(name,uv,-1060,977)
    if garden:
        broad=vmath('MULTIPLY',pos,(.071,.053,.051),-1670,677)
        rot=node('VectorRotate',-1427,715);rot.rotation_type='Z_AXIS';rot.inputs['Angle'].default_value=1.076;link(broad,rot.inputs[0])
        large=image('grass_ground',rot.outputs[0],-1060,674)
        detail=mix(detail,large,.29,'MIX',-705,815)
        noise=node('TexNoise',-932,1440);noise.inputs['Scale'].default_value=.095;noise.inputs['Detail'].default_value=4.2;link(pos,noise.inputs[0])
        ramp=node('ValToRGB',-699,1427)
        for e,t,c in zip(ramp.color_ramp.elements,[.261,.744],[(.39,.47,.367,1),(1.2,1.24,.96,1)]):
            e.position=t;e.color=c
        link(noise.outputs[0],ramp.inputs[0])
        detail=mix(detail,ramp.outputs[0],.85,'MULTIPLY',-511,1156)
    col=vmath('MULTIPLY',detail,tone,-309,959)
    if base.links:prev=base.links[0].from_socket
    else:
        a=node('RGB',-383,558);a.outputs[0].default_value=base.default_value;prev=a.outputs[0]
    link(mix(prev,col,fac,'MIX',-92,716),base)
    if depth:
        dis=image(name,uv,-1061,-765,True)
        b=node('Bump',-238,-633)
        b.inputs['Strength'].default_value=.41;b.inputs['Distance'].default_value=depth
        if bs.inputs['Normal'].links:link(bs.inputs['Normal'].links[0].from_socket,b.inputs['Normal'])
        link(dis,b.inputs['Height']);link(b.outputs[0],bs.inputs['Normal'])
def finishes():
    texture(grass,'leafy_grass',2.37,.76,(.69,1.74,.83),.048,garden=True)
    texture(pitch,'leafy_grass',3.37,.67,(.38,1.16,.76),.027,garden=True)
    texture(plant,'leafy_grass',1.48,.43,(.27,.76,.375),.042)
    texture(pave,'rectangular_paving',4.27,.35 if not RAIN else .42,(2.56,3.07,3.91),.012 if not RAIN else .003)
    texture(pave2,'concrete_tiles_02',4.21,.26,(3.25,3.67,4.32),.008)
    texture(tile,'concrete_tiles_02',2.44,.52,(1.39,1.51,1.69),.012 if not RAIN else .003)
    texture(brick,'brick_wall_09',2.68,.46,(.62,.366,.354),.016,True)
    texture(brick2,'brick_wall_09',2.68,.47,(.87,.51,.49),.016,True)
    for m in (peach,pale):texture(m,'brick_wall_09',3.2,.24,(1.06,.857,.825),0,True)
