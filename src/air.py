# SPDX-FileCopyrightText: 2026 NiceAsiv
# SPDX-License-Identifier: GPL-3.0-or-later
"""Per-sample aerial perspective in the camera ray, before AA, blur and denoising.
A pixel-domain depth ramp would cause a bright fringe along moving skylines."""
from materials import *
tint={'blue':(.474,.35,.514),'gold':(1.04,.668,.49),'day':(.54,.674,.871),'snow':(.77,.849,.989),'rain':(.199,.293,.436)}[MODE]
def air():
    stop=[(5,0),(170,.145),(445,.48),(845,.845),(1370,.962),(2600,.997)] if RAIN else [(35,0),(191,.069),(395,.34),(832,.843),(1350,.96),(2800,.999)] if SNOW else [(50,0),(262,.047),(551,.121),(878,.229),(1180,.358),(1690,.617),(2200,.764),(2960,.928),(4040,.99)]
    if MODE=='blue':stop=[(58,0),(494,.059),(992,.126),(1270,.241),(1820,.514),(2310,.741),(2900,.936),(3570,.99)]
    group=bpy.data.node_groups.new('距离雾 · 逐采样','ShaderNodeTree')
    group.interface.new_socket(name='材质',in_out='INPUT',socket_type='NodeSocketShader')
    group.interface.new_socket(name='叠加大气',in_out='OUTPUT',socket_type='NodeSocketShader')
    def node(kind,x,y):
        a=group.nodes.new(kind);a.location=(x,y);return a
    lin=group.links.new
    src=node('NodeGroupInput',-510,-500);dst=node('NodeGroupOutput',630,0)
    dep=node('ShaderNodeCameraData',-923,247)
    lp=node('ShaderNodeLightPath',-376,487)
    div=node('ShaderNodeMath',-701,213);div.operation='DIVIDE';div.inputs[1].default_value=5000
    lin(dep.outputs['View Distance'],div.inputs[0])
    ramp=node('ShaderNodeValToRGB',-428,116);cr=ramp.color_ramp
    for z,value in stop:
        e=cr.elements.new(z/5000);e.color=(value,value,value,1)
    lin(div.outputs[0],ramp.inputs[0])
    mul=node('ShaderNodeMath',-56,282);mul.operation='MULTIPLY'
    lin(ramp.outputs[0],mul.inputs[0]);lin(lp.outputs['Is Camera Ray'],mul.inputs[1])
    em=node('ShaderNodeEmission',-65,-200);em.inputs[0].default_value=(*tint,1)
    mix=node('ShaderNodeMixShader',297,-40)
    lin(mul.outputs[0],mix.inputs[0]);lin(src.outputs[0],mix.inputs[1]);lin(em.outputs[0],mix.inputs[2]);lin(mix.outputs[0],dst.inputs[0])
    for mat in bpy.data.materials:
        if not mat.use_nodes:continue
        tr=mat.node_tree
        out=next((n for n in tr.nodes if n.type=='OUTPUT_MATERIAL' and n.is_active_output),None)
        if not out or not out.inputs[0].links:continue
        feed=out.inputs[0].links[0].from_socket
        mat.cycles.emission_sampling='NONE'
        grp=tr.nodes.new('ShaderNodeGroup');grp.node_tree=group;grp.location=out.location.copy();out.location.x+=230
        tr.links.new(feed,grp.inputs[0]);tr.links.new(grp.outputs[0],out.inputs[0])
    if not (NIGHT or GOLD):scene.use_nodes=False;return
    scene.use_nodes=True
    tree=scene.node_tree;tree.nodes.clear()
    rl=tree.nodes.new('CompositorNodeRLayers');rl.location=(-340,0)
    glare=tree.nodes.new('CompositorNodeGlare');glare.glare_type='FOG_GLOW';glare.quality='HIGH'
    glare.threshold=1.45 if NIGHT else 2.6;glare.size=8;glare.mix=-.57 if NIGHT else -.71
    end=tree.nodes.new('CompositorNodeComposite');end.location=(316,0)
    tree.links.new(rl.outputs[0],glare.inputs[0]);tree.links.new(glare.outputs[0],end.inputs[0])
