# SPDX-FileCopyrightText: 2026 NiceAsiv
# SPDX-License-Identifier: GPL-3.0-or-later
"""Single continuous campus flight. Coordinates are metres. North on the site plan is +Y.
Cue format is seconds, X,Y,Z, heading (clockwise), pitch (up), bank, focal length.
Catmull-Rom timing keeps position and angular velocity continuous across light changes."""
import math
from math import radians
route=[
 (0, -379, -698, 50, 83, -14, 0, 25),
 (1.25, -293, -738, 34, 70, -13, -7, 26),
 (2.4, -211, -773, 29, 39, -12, -12, 23),
 (3.4, -142, -811, 33, 34, -11, 9, 22),
 (4.6, -57, -856, 32, 26, -12, 21, 22),
 (5.6, -10, -841, 26, 8, -18, 11, 24),
 (6.2, -1, -810, 20, 0, -20, 3, 22),
 (6.6, 0, -787, 11.2, 0, -8, 0, 23),
 (7, 0, -761, 6, 0, 2, 0, 23),
 (8.28, 0, -681, 5, 0, 3, -1, 24),
 (9.61, 0, -558, 15, -5, -4, 11, 23),
 (10.83, -40, -460, 49, -44, -16, 18, 21),
 (12.12, -163, -397, 59, -53, -19, 3, 22),
 (13.38, -286, -335, 53, -8, -17, -22, 22),
 (14.42, -328, -282, 31, 43, -11, -17, 23),
 (15.54, -287, -257.2, 17, 27, -3, 7, 19),
 (16.53, -217, -253, 23, 38, -7, 9, 20),
 (17.55, -132, -242, 35, 40, -10, 0, 22),
 (18.66, -57, -219, 31, 24, -6, -8, 21),
 (19.96, -23, -151, 14, 8, 6, -7, 21),
 (21.41, -10, -85, 6.4, 9, 14, 2, 20),
 (22.73, 6, -63, 3.3, -4, 19, 1, 18),
 (23.65, 17, -80, 5.9, -11, 12, 4, 19),
 (25, 13, -162, 15, -6, 4, 2, 23),
 (25.91, 3.2, -214, 9.4, -1, 3, -4, 24),
 (26.59, -0.17, -234.5, 4.37, 0.4, 3, -2, 23),
 (27.19, -0.62, -235.8, 2.26, 2.7, 1, 0, 23),
 (28.16, -0.31, -234.48, 2.115, 0.45, 0.15, 0, 22),
 (29.13, 0.019, -234.09, 2.122, -3.27, 0.46, 0, 21.4),
 (29.74, 0.27, -234.24, 2.4, -5.0, 3, 0.8, 21),
 (30.28, 0.34, -233.73, 4.33, -3, 5, 1.2, 23),
 (30.63, -1.3, -230, 14, -11, 1, 5, 23),
 (31.18, -47, -194, 40, -6, -12, 16, 23),
 (31.86, -150, -146, 49, 22, -15, 25, 22),
 (32.54, -242, -98, 36, 57, -13, 14, 21),
 (32.99, -261.4, -66, 17, 70, -8, 3, 22),
 (33.42, -263, -43, 4.6, 77, 4.5, -1, 26),
 (33.8, -261, -38, 2.4, 80.5, 6.4, -.3, 30),
 (34.23, -257, -36.8, 2.8, 81, 6.7, 1, 31),
 (34.56, -244, -33.8, 5.1, 80, 5.5, 4, 28),
 (34.92, -210, -24, 14.7, 77, 4, 10, 24),
 (35.32, -164, 27, 30, 78, -5, 8, 21),
 (35.69, -153, 98, 28, 88, -9, 2, 17),
 (36.16, -152, 126, 19, 91, -6, 0, 15),
 (36.66, -148, 136, 18, 86, -5, -4, 16),
 (37.26, -116, 144, 22, 60, -6, -14, 19),
 (38.29, -53, 124, 19, 24, -4, -8, 22),
 (39.41, 0, 133, 13, 0, 2, 0, 24),
 (40.58, 52, 151, 24, -24, -4, 16, 21),
 (41.64, 113, 164, 35, -82, -10, 20, 19),
 (42.78, 156, 145, 41, -139, -8, 16, 21),
 (43.83, 154, 84, 54, -134, -9, 5, 21),
 (45.03, 179, -44, 73, -166, -15, -15, 21),
 (46.66, 293, -274, 107, -194, -21, -14, 20),
 (47.85, 351, -461, 83, -189, -21, 2, 20),
 (48.95, 397, -589, 47, -176, -18, 9, 20),
 (49.82, 404, -672, 35, -143, -16, -3, 20),
 (50.98, 324, -727, 58, -79, -12, -22, 20),
 (52.02, 211, -615, 66, -36, -9, -13, 21),
 (53.01, 111, -392, 74, -20, -7, -5, 24),
 (54.13, 46, -185, 80, -16, -5, -2, 28),
 (55.02, 15, -74, 80, -11, -3, 0, 30),
 (55.82, -20, -61, 81, 17, -6, -7, 31),
 (56.77, -67, -102, 82, 32, -8, -4, 29),
 (57.98, -64, -264, 103, 13, -11, 8, 25),
 (59.09, 16, -499, 154, -3, -15, 5, 22),
 (60, 105, -745, 242, -11, -19, 0, 23)]
# Contact-sheet and flight-part checks use the same time function as Blender.
# Preserve the exact position and derivatives at the edit boundaries.
main_route=route
studio_route=route[:10]+[
 (9.03,-.6,-589,10.8,3,-1.4,-7,23),
 (9.91,-2,-466,19.1,27,-4,-13,23),
 (10.48,-1.2,-412.7,15.3,72,-2,-6,26),
 (10.87,1.6,-397.5,12.9,91,-1,1,29),
 (11.24,-8.6,-384,20.2,102,-8,9,29),
 (12.00,-94,-374,61,38,-21,14,22),
 (12.71,-197,-353,72,-15,-21,4,22),
 (13.58,-296,-320,51,14,-17,-15,22),
 (14.34,-323,-283,27,43,-9,-12,24),
 (15.11,-305,-261,14.3,39,1,2,22),
 (15.62,-274,-255,19,18,-3,6,20),
 (16.22,-236,-257,33,21,-19,7,23),
 (16.70,-205,-255,36,22,-21,4,23),
 (17.17,-161,-248,35,32,-13,1,23)
]+[p for p in route if p[0]>=17.55]
def evaluate(t):
    original=_interpolate(t,main_route)
    if t<=8.52 or t>=17.65:return original
    variant=_interpolate(t,studio_route)
    s=min(1,(t-8.52)/.70,(17.65-t)/.58)
    return [u+(v-u)*s*s*(3-2*s) for u,v in zip(original,variant)]
def _interpolate(t,route):
    j=0
    while j+2<len(route) and t>route[j+1][0]:j+=1
    v0,v1,v2,v3=[route[max(0,min(len(route)-1,i))] for i in (j-1,j,j+1,j+2)]
    dt=v2[0]-v1[0]
    u=(t-v1[0])/dt
    d1=dt/(v2[0]-v0[0])
    d2=dt/(v3[0]-v1[0])
    result=[]
    for i in range(1,8):
        a,b,c,d=v0[i],v1[i],v2[i],v3[i]
        result.append(b+(c-b)*(3-2*u)*u*u+(c-a)*d1*u*(u-1)**2+(d-b)*d2*u*u*(u-1))
    return result
def fly_camera(scene,put):
    import bpy
    from mathutils import Quaternion
    data=bpy.data.cameras.new('校园飞行 · 30 fps');data.clip_start=.14;data.clip_end=10000;data.sensor_width=36
    ob=put('FPV · 校园航线',data)
    scene.camera=ob
    ob.rotation_mode='QUATERNION';prev=None
    for f in range(-2,1807,3):
        x,y,z,yaw,pitch,bank,lens=evaluate((f-1)/30)
        q=Quaternion((0,0,1),-radians(yaw)) @ Quaternion((1,0,0),radians(90+pitch)) @ Quaternion((0,0,1),radians(bank))
        if prev and q.dot(prev)<0:q.negate()
        prev=q
        ob.location=(x,y,z);ob.rotation_quaternion=q;data.lens=lens
        ob.keyframe_insert(data_path='location',frame=f)
        ob.keyframe_insert(data_path='rotation_quaternion',frame=f)
        data.keyframe_insert(data_path='lens',frame=f)
    for block in [ob,data]:
        for curve in block.animation_data.action.fcurves:
            for pt in curve.keyframe_points:pt.interpolation='LINEAR'
    for t,label in [(0,'地铁五号线'),(5,'风帆广场'),(8.4,'西迁大道'),(14,'米兰楼'),(17.6,'博物馆'),(21,'涵英楼南侧'),(28,'南广场'),(36,'北操场'),(39,'泓理楼'),(43,'涵英楼北侧'),(49,'体育场'),(55,'塔冠'),(58,'暮色')]:
        scene.timeline_markers.new(label,frame=1+round(t*30))
    scene.timeline_markers.new('情人坡',frame=1025)
    scene.timeline_markers.new('力行楼 · 四柱',frame=327)
    scene.timeline_markers.new('源居楼 · 斜向工作室',frame=501)
    return ob
