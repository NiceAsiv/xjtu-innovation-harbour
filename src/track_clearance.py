# SPDX-FileCopyrightText: 2026 NiceAsiv
# SPDX-License-Identifier: GPL-3.0-or-later
"""Keep the curved home stretch, runoff and tribune footprints free of stray forest instances."""
from math import sin,cos,hypot
def inside(x,y):
    a=-.358
    u=(x-392)*cos(a)+(y+663)*sin(a)
    v=-(x-392)*sin(a)+(y+663)*cos(a)
    r=hypot(u,max(0,abs(v)-42.195))
    return r<53.8 or (abs(v)<44 and abs(u)<62)
def clear_track(scene):
    hits=[]
    for ob in scene.objects:
        if ob.type!='MESH' or ob.parent:continue
        if not ob.name.startswith(('林地 ·','乔木 ·','雪松 ·','冬枝 ·')):continue
        if inside(*ob.location[:2]) and not ob.hide_render:
            ob.hide_render=True
            ob.hide_viewport=True
            hits.append(ob.name)
    print('Athletic track vegetation clearance',len(hits),flush=True)
    return hits
