# SPDX-FileCopyrightText: 2026 NiceAsiv
# SPDX-License-Identifier: GPL-3.0-or-later
"""Measured environment maps. Sun light handles the sharp disk, clipped dome provides fill."""
from materials import *
from options import procedural


def _sky_colour(add, link, direction, sun):
    """Linear sky radiance by elevation, including a broad glow around the sun."""
    horizon, zenith = {
        'day':  ((.84, .90, 1.04), (.13, .34, .75)),
        'rain': ((.48, .56, .68), (.16, .23, .34)),
        'snow': ((.83, .86, .94), (.41, .50, .62)),
        'gold': ((1.24, .68, .37), (.24, .31, .55)),
        'blue': ((.83, .48, .63), (.10, .12, .41)),
    }[MODE]
    height = add('SeparateXYZ', -1730, 760)
    link(direction, height.inputs[0])
    sky = add('ValToRGB', -1510, 780)
    low, high = sky.color_ramp.elements
    low.color = (*horizon, 1)
    high.color = (*zenith, 1)
    high.position = .82
    link(height.outputs['Z'], sky.inputs['Fac'])
    if MODE in ('rain', 'snow'):
        return sky.outputs['Color']

    alignment = add('VectorMath', -1740, 80)
    alignment.operation = 'DOT_PRODUCT'
    link(direction, alignment.inputs[0])
    alignment.inputs[1].default_value = sun
    halo = add('MapRange', -1510, 100)
    halo.interpolation_type = 'SMOOTHSTEP'
    halo.inputs[1].default_value = .92 if MODE == 'gold' else .97
    link(alignment.outputs['Value'], halo.inputs[0])
    glow = add('MixRGB', -1200, 555)
    glow.blend_type = 'ADD'
    glow.inputs[2].default_value = (2.4, 1.16, .39, 1) if GOLD else (.51, .46, .33, 1)
    link(halo.outputs[0], glow.inputs[0])
    link(sky.outputs['Color'], glow.inputs[1])
    return glow.outputs[0]


def skydome():
    params={
      'day':('kloofendal_48d_partly_cloudy_puresky',.59497,(-.47,-.52,.744),5.15,(1,.907,.801),.95,(.86,.946,1),.024),
      'rain':('kloofendal_overcast_puresky',.58179,(-.32,-.78,.46),.29,(.68,.80,1),.38,(.49,.70,1.02),.36),
      'snow':('snow_field_puresky',.62036,(-.68,-.71,.32),1.18,(1,.941,.86),1.15,(.82,.93,1.12),.24),
      'gold':('qwantani_sunset_puresky',.59985,(-.76,.64,.165),4.95,(1,.604,.319),.69,(1,.875,.856),.045),
      'blue':('qwantani_dusk_2_puresky',.6101,(.36,.92,.10),1.86,(1,.56,.318),.38,(.786,.819,1.12),.085)
    }
    name,u,direction,intensity,lightcol,energy,col,angle=params[MODE]
    lightdir=Vector(direction).normalized()
    if not procedural:
        path=ROOT/'assets'/(name+'.hdr')
        img=bpy.data.images.load(str(path))
        img.name=name
    world=bpy.data.worlds.new('光照 · '+name);scene.world=world;world.use_nodes=True
    world.sun_threshold=0
    tree=world.node_tree
    def add(kind,x,y):
        n=tree.nodes.new('ShaderNode'+kind);n.location=(x,y);return n
    link=tree.links.new
    tc=add("TexCoord",-1710,350)
    if procedural:
        # The same world name is used by flight.py to identify the lighting preset.
        tc.location = (-1960, 350)
        sky_colour = _sky_colour(add, link, tc.outputs['Generated'], lightdir)
    else:
        rot=add("VectorRotate",-1500,350);rot.rotation_type='Z_AXIS'
        rot.inputs['Angle'].default_value=tau*(.5-u)-atan2(lightdir.y,lightdir.x)
        link(tc.outputs['Generated'],rot.inputs['Vector'])
        env=add('TexEnvironment',-1280,350);env.image=img
        link(rot.outputs[0],env.inputs[0])
        sky_colour = env.outputs[0]
    shade=add('VectorMath',-982,350);shade.operation='MULTIPLY'
    shade.inputs[1].default_value=col;link(sky_colour,shade.inputs[0])
    clip=add('VectorMath',-770,350);clip.operation='MINIMUM'
    clip.inputs[1].default_value=(3.77,3.61,3.51)
    link(shade.outputs[0],clip.inputs[0])
    view=add('VectorMath',-770,50);view.operation='MINIMUM'
    view.inputs[1].default_value=(54,49,42)
    link(shade.outputs[0],view.inputs[0])
    lp=add('LightPath',-768,700)
    blend=add('MixRGB',-516,350)
    link(lp.outputs['Is Camera Ray'],blend.inputs[0]);link(clip.outputs[0],blend.inputs[1]);link(view.outputs[0],blend.inputs[2])
    bs=tree.nodes.get('Background')
    bs.inputs['Strength'].default_value=energy
    from air import tint
    sep=add("SeparateXYZ",-750,-220);link(tc.outputs['Generated'],sep.inputs[0])
    haze=add("MapRange",-520,-220);haze.interpolation_type='SMOOTHSTEP'
    haze.inputs[1].default_value=.014;haze.inputs[2].default_value=.21 if MODE=='day' else .117
    link(sep.outputs[2],haze.inputs[0])
    fill=add('MixRGB',-227,216)
    fill.inputs[1].default_value=(*(v/energy for v in tint),1)
    link(haze.outputs[0],fill.inputs[0]);link(blend.outputs[0],fill.inputs[2]);link(fill.outputs[0],bs.inputs[0])
    layer('11  天光 · 环境与阳光')
    data=bpy.data.lights.new('Sun','SUN')
    data.energy=intensity;data.angle=angle;data.color=lightcol
    sun=put('太阳',data,(0,0,290));sun.rotation_euler=(-lightdir).to_track_quat('-Z','Y').to_euler()
    if NIGHT or GOLD or SNOW:
        for x in [-85,-69,-48,-26,-13,0,13,26,48,69,85]:
            y=-53 if abs(x)>65 else -23 if abs(x)<20 else -9
            data=bpy.data.lights.new('暖光 · 檐下','AREA')
            data.energy=(824 if NIGHT else 264) if x else (869 if NIGHT else 395)
            data.color=(1,.47,.17);data.shape='DISK';data.size=8;data.use_shadow=False
            ob=put('石材洗墙灯',data,(x,y,2.4))
            ob.rotation_euler=Vector((0,.71,1.0)).to_track_quat('-Z','Y').to_euler()
