# SPDX-FileCopyrightText: 2026 NiceAsiv
# SPDX-License-Identifier: GPL-3.0-or-later
"""Hanying south axis, flag terrace, lighting and free-standing installation."""
from materials import *
import geometry,json
P='西迁广场 · '
def build():
    before=geometry.group.name
    layer('06  西迁广场 / 西迁大道 / 风帆广场')
    b=Batch()
    metal=mat('旗杆 · 哑光不锈钢','C1C7CA',.29,.65)
    for i in range(3):
        b.box(cap(ash if i<2 else stone),0,-88.75,.211+i*.145,15.2-i*.59,3.83-i*.57,.144)
    for x in (-5.2,0,5.2):
        height=23.35 if not x else 21.82
        b.pole(slate,x,-88.75,.642,.41,.43,n=16)
        b.pole(metal,x,-88.75,.983,.151,height-.98,.076,24)
        b.pole(gold,x,-88.75,height,.104,.162,.044,16)
        b.pole(bronze,x,-88.75,1.036,.27,.18,.18,18)
        b.line(white,(x+.16,-88.75,1.41),(x+.088,-88.75,height-.12),.015)
        for y in (-89.68,-87.82):b.box(light,x,y,.665,.33,.13,.047)
    b.done(P+'三阶花岗岩旗台与三杆')
    if NIGHT or GOLD:
        strip=mat('涵英楼 · 檐口琥珀光','BE893D',.33,.24,6.8 if NIGHT else .94,'FF9F39')
        for s in (-1,1):
            for x,y,z,w in [(45,-1.34,45.95,49.6),(85,-46.77,46,29.9),(85,-43.34,53.86,16.28),(110,-88.35,12.38,58.14),(74.6,-87.8,10.4,12.53)]:
                b.box(strip,x*s,y,z,w,.127,.149)
            for x,y,z,h in [(9.93,-11.54,15.85,48.2),(15.21,-9.77,9.82,52.97),(21.52,-9.29,10.37,44.62),(5.99,4.84,73.35,13.72)]:
                b.box(strip,x*s,y,z,.11,.128,h)
            b.box(strip,69.04*s,-66,10.44,.124,43.3,.17)
        for y,z,w in [(4.78,87.3,11.73),(-3.64,73.02,18.99),(-11.52,63.81,19.31)]:
            b.box(strip,0,y,z,w,.138,.175)
        b.done('涵英楼 · 塔冠竖灯与檐下金色灯线')
    layer(before)
