# SPDX-FileCopyrightText: 2026 NiceAsiv
# SPDX-License-Identifier: GPL-3.0-or-later
"""逐镜头安装相机、阳光和雨雪动画，并检查镜头的首、中、尾帧。"""
import json
import math
from pathlib import Path
from types import SimpleNamespace

import bpy
from mathutils import Vector


FPS = 30
SOURCE_FRAME = {"day": 1, "gold": 1136, "rain": 560, "snow": 784, "blue": 1632}
SKY = {"day": "kloofendal_48d_partly_cloudy", "gold": "qwantani_sunset",
       "rain": "kloofendal_overcast", "snow": "snow_field", "blue": "qwantani_dusk_2"}


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def schedule(options):
    entire = json.loads(options.route.read_text(encoding="utf-8-sig"))
    ids, shots, first = set(), [], 1
    for p in entire:
        n = round(FPS * p["seconds"])
        require(n > 1 and p["look"] in SKY and p["id"] not in ids, "无效或重复镜头")
        ids.add(p["id"])
        if p["look"] == options.look:
            shots.append(dict(p, first=first, last=first+n-1))
        first += n
    require(shots, "此航线没有所选光照")
    return shots, first - 1


def packed():
    files = [i for i in bpy.data.images if i.source == "FILE"]
    require(all(i.packed_file for i in files) and not bpy.data.libraries,
            "请使用已内嵌全部贴图且无外链库的工程")
    return sorted((i.name, i.packed_file.size) for i in files)


def setup(s, look):
    require(s.world and s.get("look") == look and SKY[look] in s.world.name and "航线版本" not in s,
            "请核对源文件、天气和是否已安装航线")
    r, c = s.render, s.cycles
    # 保存成片设置，不启动设备探测或渲染任务。
    r.engine, c.device = "CYCLES", "GPU"
    r.fps, r.fps_base = FPS, 1
    r.use_persistent_data = True
    r.resolution_x, r.resolution_y, r.resolution_percentage = 3840, 2160, 100
    r.use_compositing = r.use_sequencer = r.use_motion_blur = False
    r.film_transparent = False
    r.pixel_aspect_x = r.pixel_aspect_y = 1
    r.use_border = r.use_crop_to_border = False
    r.image_settings.file_format = "JPEG"
    r.image_settings.quality = 99
    r.image_settings.color_mode = "RGB"
    r.filter_size = 1.45
    r.use_overwrite = r.use_placeholder = False
    r.filepath = "//frames/" + look + "/cam"
    c.use_animated_seed = False
    c.use_denoising = c.denoising_use_gpu = True
    c.denoiser = "OPENIMAGEDENOISE"
    c.denoising_prefilter = "FAST"
    c.denoising_input_passes = "RGB_ALBEDO_NORMAL"
    c.use_adaptive_sampling = False
    c.max_bounces, c.diffuse_bounces, c.glossy_bounces, c.transmission_bounces = 5, 2, 2, 3
    c.sample_clamp_indirect = 4
    c.samples = 12 if look in ("snow", "rain", "blue") else 10
    s.view_settings.exposure -= .20 if look == "day" else .12
    s.use_nodes = s.use_preview_range = False
    s.frame_step = 1
    for layer in s.view_layers:
        layer.samples, layer.use_pass_mist = 0, False
    # 原版一分钟 FPV 的旧提示与成片帧号无关。保留旧相机及其自身的动画。
    s.timeline_markers.clear()
    if s.world.use_nodes:
        tree = s.world.node_tree
        for node in tree.nodes:
            if node.type == "OUTPUT_WORLD":
                for link in list(node.inputs["Volume"].links):
                    tree.links.remove(link)


def pose(p, frame):
    a, b, d = (Vector(p[k]) for k in ("start", "end", "aim"))
    t = (frame - p["first"]) / (p["last"] - p["first"])
    u = t - .38 * math.sin(t*2*math.pi) / (2*math.pi)
    pos = a.lerp(b, u)
    target = d + (b-a)*((u-.5)*.12)
    return pos, (target-pos).to_track_quat("-Z", "Y")


def make_camera(s, p):
    data = bpy.data.cameras.new("慢飞 · 主摄影机 " + p["id"])
    data.sensor_width, data.sensor_fit = 36, "HORIZONTAL"
    data.clip_start, data.clip_end, data.lens = .12, 6000, p["lens"]
    cam = bpy.data.objects.new("慢飞 · " + p["id"] + " " + p["title"], data)
    s.collection.objects.link(cam)
    cam.rotation_mode = "QUATERNION"
    for frame in range(p["first"], p["last"] + 1):
        cam.location, cam.rotation_quaternion = pose(p, frame)
        for prop in ("location", "rotation_quaternion"):
            cam.keyframe_insert(data_path=prop, frame=frame)
    label = f"{p['id']} [{p['first']}-{p['last']}] {p['title']}"
    s.timeline_markers.new(label, frame=p["first"]).camera = cam
    p["camera"] = cam.name


def shift_weather(s, old, look, shots):
    if look not in ("rain", "snow"):
        return
    require(len(shots) == 1, "当前成片雨、雪各一段，请核对 route.json")
    p = shots[0]
    cam = s.objects[p["camera"]]
    particles = [o for o in s.objects if o.parent == old and o.name.startswith(("雨线", "浮雪"))]
    pools = [o for o in s.objects if o.name.startswith("积水涟漪")]
    require(len(particles) == 9 and len(pools) == (12 if look == "rain" else 0),
            "未找到完整的原始天气动画")
    for obj in particles:
        obj.parent = cam
    # 保留每条曲线的亚帧、贝塞尔手柄和插值。涟漪独立于相机，但时间一同平移。
    delta = p["first"] - SOURCE_FRAME[look]
    frames = range(p["first"], p["last"] + 1)
    error = 0.
    for obj in particles + pools:
        action = obj.animation_data.action
        require(action.users == 1, "天气曲线被多个对象共享")
        for fc in action.fcurves:
            ref = [fc.evaluate(f-delta) for f in frames]
            for key in fc.keyframe_points:
                x, left, right = key.co.x, key.handle_left.x, key.handle_right.x
                key.co.x = x + delta
                key.handle_left.x, key.handle_right.x = left + delta, right + delta
            fc.update()
            error = max(error, max(abs(fc.evaluate(f)-v) for f, v in zip(frames, ref)))
    require(error < .0005, f"天气动画偏差过大 {error}")
    print("WEATHER_OK", look, len(particles), len(pools), "delta", delta, "max_m", error)


def install(s, look, shots, total):
    old = s.camera
    sun = next(o for o in s.objects if o.type == "LIGHT" and o.data.type == "SUN")
    usual = sun.rotation_euler.copy()
    spans = []
    for p in shots:
        start, end = p["first"], p["last"]
        if spans and start == spans[-1][1]+1:
            spans[-1][1] = end
        else:
            if spans:
                skip = spans[-1][1]+1
                s.timeline_markers.new(f"跳过 {skip}-{start-1} · 切换雨雪工程", frame=skip)
            spans.append([start, end])
        make_camera(s, p)
        rot = Vector(p["sun"]).to_track_quat("-Z", "Y").to_euler() if p["sun"] else usual
        sun.rotation_euler = rot
        sun.keyframe_insert(data_path="rotation_euler", frame=start)
        p["rotation"] = tuple(rot)
    for fc in sun.animation_data.action.fcurves:
        for k in fc.keyframe_points:
            k.interpolation = "CONSTANT"
    shift_weather(s, old, look, shots)
    s.camera = s.objects[shots[0]["camera"]]
    s.frame_end, s.frame_start = shots[-1]["last"], shots[0]["first"]
    s["航线版本"], s["全片帧数"] = "创新港 V4 · 30 fps · " + look, total
    s["有效帧段"] = "、".join(f"{a}-{b}" for a, b in spans)
    s["航线说明"] = "全片帧号从 1 起。仅取有效帧段，段间空档由其他天气工程补齐。"
    s.frame_set(s.frame_start)


def verify(s, shots, resources):
    require(packed() == resources, "内嵌资源清单变化")
    sun = next(o for o in s.objects if o.type == "LIGHT" and o.data.type == "SUN")
    for p in shots:
        for frame in (p["first"], (p["first"] + p["last"])//2, p["last"]):
            s.frame_set(frame)
            cam = s.camera
            pos, quat = pose(p, frame)
            require(cam.name == p["camera"] and abs(cam.data.lens-p["lens"]) < .0001
                    and (cam.location-pos).length < .0001
                    and abs(abs(cam.rotation_quaternion.dot(quat))-1) < .00001
                    and (Vector(sun.rotation_euler)-Vector(p["rotation"])).length < .00001,
                    f"第 {frame} 帧镜头或阳光校验失败")
    s.frame_set(s.frame_start)
    print("ROUTE_OK", s["航线版本"], s["有效帧段"], "shots", len(shots), "packed", len(resources))


def apply(scene, look):
    opts = SimpleNamespace(look=look, route=Path(__file__).with_name("route.json"))
    shots, count = schedule(opts)
    resources = packed()
    setup(scene, look)
    install(scene, look, shots, count)
    verify(scene, shots, resources)
