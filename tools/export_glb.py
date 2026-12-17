# SPDX-FileCopyrightText: 2026 NiceAsiv
# SPDX-License-Identifier: GPL-3.0-or-later
"""将本项目的日景工程导出为单个自包含 glTF 2.0 静态模型。

blender -b --factory-startup --disable-autoexec --offline-mode day.blend --python-exit-code 1 -P tools/export_glb.py -- --output campus.glb

仅保留网格与线性顶点色。共享几何、米制原点及树干坐标不变。
树木和灌木用轻量代理，省略细草、行人、相机、光源、天气与着色器。
无需场景外的文件，禁止覆盖已有输出。Blender 4.3.2 自带 NumPy。
"""

import argparse
import collections
import hashlib
import json
import math
import os
import struct
import sys
import tempfile
from pathlib import Path

import bpy
import numpy as np
from mathutils import Matrix, Vector

COPYRIGHT = (
    "Original model: NiceAsiv https://creativecommons.org/licenses/by/4.0/ | Map data: © OpenStreetMap contributors, "
    "ODbL 1.0 https://www.openstreetmap.org/copyright"
)
# Metres. Blender (x, y, z) -> glTF (x, z, -y).
BASIS = Matrix(((1, 0, 0, 0), (0, 0, 1, 0), (0, -1, 0, 0), (0, 0, 0, 1)))
IBASIS = BASIS.inverted()


def require(ok, msg):
    if not ok:
        raise RuntimeError(msg)


def output_path():
    argv = sys.argv
    flags = set(argv[: argv.index("--")]) if "--" in argv else set()
    require(
        bpy.app.background
        and not bpy.app.online_access
        and bpy.data.filepath
        and {"--factory-startup", "--disable-autoexec", "--offline-mode"} <= flags,
        "请按脚本开头的离线命令先打开日景工程",
    )
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    path = parser.parse_args(argv[argv.index("--") + 1 :]).output.absolute()
    require(
        path.suffix.lower() == ".glb" and not os.path.lexists(path), "输出应是不存在的新 .glb 文件"
    )
    return path


def safe_name(name):
    # Only semantic object and mesh names are published. Skip arbitrary custom properties.
    require(
        not name.startswith(("/", "~"))
        and not any(c in name for c in ("\\", ":/", "//", "\n", "\r")),
        "名称包含疑似路径或控制字符",
    )
    return name


def block(b):
    if max(b[3] - b[0], b[4] - b[1]) >= 320:
        return "global"
    x, y = [math.floor((b[i] + b[i + 3]) / 640) for i in [0, 1]]
    return f"x{x:+03d}_y{y:+03d}"


def proxy(o):
    if o.hide_render or o.hide_viewport:
        return "hidden"
    if o.type != "MESH":
        return o.type.lower()
    n = o.data.name
    if n.startswith(("林地 ·", "乔木 ·", "雪松 ·", "冬枝 ·", "行道树 ·")):
        return "tree"
    if n.startswith(("绿篱 · shrub", "花坛 · 月季", "情人坡 · 林下月季")):
        return "shrub"
    if n.startswith(("情人坡 · 细草", "4×4 m · 草簇")):
        return "grass"
    if n.startswith("步行者"):
        return "pedestrian"
    return "mesh"


# Retain the original ID algorithm: collection and object name, no version,
# iteration order, coordinates or data-block suffix in the hash.
def id_for(c, ob):
    return "cx_" + hashlib.sha1((c + "|" + ob.name).encode()).hexdigest()[:14]


def collect(scene):
    require(
        scene.world and scene.get("look") == "day",
        "仅支持以 --look day 生成的日景",
    )
    require(
        not bpy.data.libraries
        and not bpy.data.texts
        and not any(ob.type in {"FONT", "CURVE"} for ob in bpy.data.objects)
        and not any(f.users for f in bpy.data.fonts),
        "请使用去标识版构建脚本生成的工程",
    )
    require(
        all(
            scene.objects.get(name)
            for name in (
                "19 泓润楼 · 西院 · 六跨门厅",
                "敏行楼 · 中庭 · 三联高拱窗与山墙",
                "阅览中心 · 西侧月洞玻璃门与坡道",
            )
        ),
        "缺少日景的关键网格",
    )
    # Iterate the whole scene to tolerate the cameras attached at the scene root.
    groups = collections.defaultdict(list)
    ids = set()
    for ob in sorted(scene.objects, key=lambda o: o.name):
        kind = proxy(ob)
        if kind not in {"mesh", "tree", "shrub"}:
            continue
        require(len(ob.data.polygons) > 0, "场景中发现空网格")
        part = safe_name(ob.users_collection[0].name)
        oid = id_for(part, ob)
        require(oid not in ids, "对象 ID 重复")
        ids.add(oid)
        cols = list(zip(*(ob.matrix_world @ Vector(v) for v in ob.bound_box)))
        b = [round(fn(col), 5) for fn in (min, max) for col in cols]
        groups[block(b)].append(
            {
                "id": oid,
                "ob": ob,
                "data": ob.data.name,
                "part": part,
                "game": kind,
                "b": b,
                "trunk_xy": tuple(ob.matrix_world.translation[:2]),
            }
        )
    require(groups, "无可见日景网格")
    return groups


def axis(a):
    out = a[:, [0, 2, 1]].copy()
    out[:, 2] *= -1
    return out


def rgb(v):
    return (np.clip(v, 0, 1) * 255 + 0.5).astype("u1")


def fetch(seq, tag, n, dtype="f"):
    a = np.empty(n, dtype=dtype)
    seq.foreach_get(tag, a)
    return a


def static(ob):
    """Use per-loop normals and linear vertex colors. Reuse shared object geometry."""
    m = ob.data
    m.calc_loop_triangles()
    require(all(s.link == "DATA" for s in ob.material_slots), "不支持对象级材质替换")
    pos = fetch(m.vertices, "co", 3 * len(m.vertices)).reshape(-1, 3)
    pivot = (pos.min(0) + pos.max(0)) * 0.5
    pivot[2] = pos[:, 2].min()
    loops = fetch(m.loops, "vertex_index", len(m.loops), "i")
    positions = pos[loops] - pivot
    faces = fetch(m.loop_triangles, "loops", 3 * len(m.loop_triangles), "i").reshape(-1, 3)
    a, b, c = positions[faces].transpose(1, 0, 2)
    cross = np.cross(b - a, c - a)
    keep = (cross * cross).sum(1) > 1.0e-16
    faces = faces[keep]

    if not len(faces):
        raise RuntimeError("empty " + m.name)
    normals = fetch(m.corner_normals, "vector", len(m.loops) * 3).reshape(-1, 3)
    n = np.linalg.norm(normals, axis=1)
    normals[n < 1.0e-6] = (0, 0, 1)
    normals /= np.maximum(np.linalg.norm(normals, axis=1)[:, None], 1.0e-8)
    slots = np.array(
        [list(s.diffuse_color[:3]) if s else [0.45] * 3 for s in m.materials] or [[0.45] * 3]
    )
    mats = fetch(m.polygons, "material_index", len(m.polygons), "i")
    count = fetch(m.polygons, "loop_total", len(m.polygons), "i")
    color = rgb(slots[mats].repeat(count, axis=0))
    used, indices = np.unique(faces.reshape(-1), return_inverse=True)
    return (axis(positions[used]), axis(normals[used]), color[used], indices.reshape(-1, 3)), pivot


def plants(group):
    """Combine low-poly plant silhouettes per cell. Bounds come from actual linked instances."""
    p = []
    t = []
    cl = []

    def ring(z, r, k=5, drift=0):
        a = phase + drift + np.arange(k) * math.tau / k
        return np.column_stack(
            (x + rx * r * np.cos(a), y + ry * r * np.sin(a), np.full(k, lo + z * h))
        )

    def solid(layers, c):
        start = len(p)
        k = len(layers[0])
        for layer in layers:
            p.extend(layer)
            cl.extend([c] * k)
        for j in range(len(layers) - 1):
            base = start + j * k
            for i in range(k):
                a = base + i
                b = base + (i + 1) % k
                t.extend([(a, b, b + k), (a, b + k, a + k)])
        last = start + k * (len(layers) - 1)
        for i in range(1, k - 1):
            t.extend([(start, start + i + 1, start + i), (last, last + i, last + i + 1)])

    for r in group:
        a, b, lo, u, v, hi = r["b"]
        x = (a + u) / 2
        y = (b + v) / 2
        # Keep trunks on their original planting points. An asymmetric
        # canopy's bounding box centre can shift a proxy into an arcade.
        rx = max(0.05, (u - a) * 0.46)
        ry = max(0.05, (v - b) * 0.46)
        h = max(0.08, hi - lo)
        if r["game"] == "tree" and "trunk_xy" in r:
            tx, ty = r["trunk_xy"]
            if a + 0.05 < tx < u - 0.05 and b + 0.05 < ty < v - 0.05:
                x, y = tx, ty
                rx = min(rx, x - a, u - x)
                ry = min(ry, y - b, v - y)
        seed = int(r["id"][3:11], 16)
        phase = math.tau * ((seed % 256) / 256)
        green = np.array([0.064, 0.158, 0.037]) * (0.59 + (seed // 256 % 101) * 0.0083)
        if r["game"] == "tree":
            solid([ring(0.0, 0.072, 3), ring(0.58, 0.052, 3)], (0.14, 0.077, 0.039))
            pine = r["data"].startswith("雪松")
            solid(
                [
                    ring(0.27 if pine else 0.34, 0.68),
                    ring(0.39 if pine else 0.66, 1, drift=0.21),
                    ring(1, 0.055 if pine else 0.36, drift=0.36),
                ],
                green,
            )
        else:
            solid([ring(0, 0.8, 4), ring(0.66, 1, 4, 0.26), ring(1, 0.54, 4, 0.36)], green * 1.38)
    p = np.array(p, dtype="f")
    t = np.array(t, dtype="i")
    pivot = (p.min(0) + p.max(0)) * 0.5
    pivot[2] = p[:, 2].min()
    p -= pivot
    normal = np.zeros_like(p)
    a, b, c = p[t].transpose(1, 0, 2)
    n = np.cross(b - a, c - a)
    n /= np.maximum(np.linalg.norm(n, axis=1)[:, None], 1.0e-7)
    for i in range(3):
        np.add.at(normal, t[:, i], n)
    l = np.linalg.norm(normal, axis=1)
    normal[l < 1.0e-6] = [0, 0, 1]
    normal /= np.maximum(np.linalg.norm(normal, axis=1)[:, None], 1.0e-7)
    return (axis(p), axis(normal), rgb(np.array(cl)), t), pivot


class GLB:
    def __init__(self):
        self.doc = {
            "asset": {
                "version": "2.0",
                "generator": "CXG V4 / static layout",
                "copyright": COPYRIGHT,
            },
            "scenes": [{"nodes": []}],
            "scene": 0,
            "nodes": [],
            "meshes": [],
            "materials": [
                {
                    "name": "Campus vertex colors",
                    "doubleSided": True,
                    "pbrMetallicRoughness": {"metallicFactor": 0, "roughnessFactor": 0.77},
                }
            ],
            "buffers": [],
            "bufferViews": [],
            "accessors": [],
        }
        self.cache = {}
        self.instances = {}
        self.bin = bytearray()
        self.ntri = 0

    def align(self):
        self.bin.extend(bytes(-len(self.bin) % 4))

    def field(self, a, mode, typ, cm, position=False):
        self.align()
        arrays = self.doc["accessors"]
        views = self.doc["bufferViews"]
        v = {"buffer": 0, "byteOffset": len(self.bin), "byteLength": a.nbytes, "target": mode}
        if cm == 5121:
            v["byteStride"] = 4
        d = {"bufferView": len(views), "componentType": cm, "count": len(a), "type": typ}
        if position:
            d["min"] = a.min(0).tolist()
            d["max"] = a.max(0).tolist()
        if cm == 5121:
            d["normalized"] = True
        self.bin.extend(a.tobytes())
        views.append(v)
        arrays.append(d)
        return len(arrays) - 1

    def mesh(self, key, data):
        if key in self.cache:
            return self.cache[key]
        p, n, col, faces = data
        require(
            np.isfinite(p).all() and np.isfinite(n).all() and len(col) == len(p) == len(n),
            "无效顶点属性",
        )
        cs = np.full((len(p), 4), 255, dtype="u1")
        cs[:, :3] = col
        it = faces.ravel().astype("<u2" if len(p) < 65535 else "<u4")
        attrs = {
            "POSITION": self.field(p.astype("<f4", copy=False), 34962, "VEC3", 5126, True),
            "NORMAL": self.field(n.astype("<f4", copy=False), 34962, "VEC3", 5126),
            "COLOR_0": self.field(cs, 34962, "VEC4", 5121),
        }
        primitive = {
            "attributes": attrs,
            "material": 0,
            "indices": self.field(it, 34963, "SCALAR", 5123 if it.itemsize == 2 else 5125),
        }
        meshes = self.doc["meshes"]
        self.cache[key] = len(meshes)
        meshes.append({"name": safe_name(key), "primitives": [primitive]})
        return self.cache[key]

    def attach(self, key, items):
        # Cells are logical group nodes inside a single GLB. No separate tile files are needed.
        nodes = self.doc["nodes"]
        cell = {"name": key, "children": []}
        self.doc["scenes"][0]["nodes"].append(len(nodes))
        nodes.append(cell)
        plants_in_cell = []
        for q in items:
            if q["game"] != "mesh":
                plants_in_cell.append(q)
                continue
            ob = q["ob"]
            data = q["data"]
            if data not in self.instances:
                mesh, pivot = static(ob)
                self.instances[data] = (self.mesh(data, mesh), Vector(pivot), len(mesh[3]))
            index, offset, count = self.instances[data]
            m = BASIS @ ob.matrix_world @ Matrix.Translation(offset) @ IBASIS
            cell["children"].append(len(nodes))
            nodes.append(
                {
                    "name": safe_name(ob.name),
                    "mesh": index,
                    "matrix": [float(v) for row in m.transposed() for v in row],
                    "extras": {"cx_id": q["id"], "cx_tile": key, "source": q["part"]},
                }
            )
            self.ntri += count
        if plants_in_cell:
            mesh, pivot = plants(plants_in_cell)
            name = "植被 / " + key
            cell["children"].append(len(nodes))
            nodes.append(
                {
                    "name": name,
                    "mesh": self.mesh(name, mesh),
                    "translation": axis(pivot.reshape(1, 3))[0].tolist(),
                    "extras": {"proxies": len(plants_in_cell), "cx_tile": key},
                }
            )
            self.ntri += len(mesh[3])

    def write(self, path):
        self.align()
        self.doc["buffers"] = [{"byteLength": len(self.bin)}]
        js = json.dumps(
            self.doc, ensure_ascii=False, separators=(",", ":"), allow_nan=False
        ).encode()
        js += b" " * (-len(js) % 4)
        with path.open("xb") as f:
            f.write(
                struct.pack(
                    "<4sIIII", b"glTF", 2, 28 + len(js) + len(self.bin), len(js), 0x4E4F534A
                )
            )
            f.write(js)
            f.write(struct.pack("<I4s", len(self.bin), b"BIN\x00"))
            f.write(self.bin)
        self.bin.clear()


def verify(path, groups, triangles):
    """Check the staged GLB bytes, including referenced geometry and source counts."""
    buf = path.read_bytes()
    magic, ver, length, size, kind = struct.unpack_from("<4sIIII", buf)
    require(
        (magic, ver, length, kind) == (b"glTF", 2, len(buf), 0x4E4F534A) and size % 4 == 0,
        "GLB 文件头损坏",
    )
    doc = json.loads(buf[20 : 20 + size])
    n, tag = struct.unpack_from("<I4s", buf, 20 + size)
    require(
        tag == b"BIN\0"
        and n % 4 == 0
        and n == len(buf) - 28 - size
        and doc["buffers"] == [{"byteLength": n}],
        "GLB 缓冲区不完整",
    )
    require(
        doc["asset"]["version"] == "2.0"
        and doc["asset"]["copyright"] == COPYRIGHT
        and not {"textures", "images", "animations", "cameras", "skins"} & doc.keys(),
        "模型包含额外资源或缺少署名",
    )
    data = memoryview(buf)[28 + size :]

    def array(i):
        a = doc["accessors"][i]
        view = doc["bufferViews"][a["bufferView"]]
        offset = view["byteOffset"]
        length = view["byteLength"]
        require(
            view["buffer"] == 0
            and offset % 4 == 0
            and offset >= 0
            and length > 0
            and offset + length <= n,
            "越界的 GLB 属性",
        )
        raw = np.frombuffer(
            data[offset : offset + length],
            dtype={5126: "<f4", 5125: "<u4", 5123: "<u2", 5121: "u1"}[a["componentType"]],
        )
        return raw.reshape(a["count"], {"SCALAR": 1, "VEC3": 3, "VEC4": 4}[a["type"]])

    counts = []
    for mesh in doc["meshes"]:
        prim = mesh["primitives"][0]
        props = prim["attributes"]
        pos, norm, col, faces = map(
            array, [props["POSITION"], props["NORMAL"], props["COLOR_0"], prim["indices"]]
        )
        require(
            len(pos) == len(norm) == len(col)
            and np.isfinite(pos).all()
            and np.all(np.abs(np.linalg.norm(norm, axis=1) - 1) < 0.0001),
            "顶点或法向量损坏",
        )
        require(faces.size % 3 == 0 and faces.max() < len(pos), "三角面索引损坏")
        counts.append(faces.size // 3)
    total = 0
    nodes = doc["nodes"]
    roots = doc["scenes"][0]["nodes"]
    require(len(roots) == len(groups), "组数不符")
    seen = set(roots)
    for i in roots:
        cell = nodes[i]
        src = groups[cell["name"]]
        expected = {q["id"] for q in src if q["game"] == "mesh"}
        proxy_count = len(src) - len(expected)
        for j in cell["children"]:
            require(j not in seen, "节点重复")
            seen.add(j)
            node = nodes[j]
            attr = node["extras"]
            require(
                attr["cx_tile"] == cell["name"]
                and np.isfinite(node.get("matrix", node.get("translation"))).all(),
                "节点变换或归属损坏",
            )
            if "cx_id" in attr:
                expected.remove(attr["cx_id"])
            else:
                proxy_count -= attr["proxies"]
            total += counts[node["mesh"]]
        require(not expected and proxy_count == 0, "场景对象或植被代理丢失")
    require(len(nodes) == len(seen) and total == triangles and total > 0, "三角面或节点总数不符")
    return len(nodes), len(counts), hashlib.sha256(buf).hexdigest()


def main():
    path = output_path()
    bpy.context.view_layer.update()
    groups = collect(bpy.context.scene)
    glb = GLB()
    for key, items in sorted(groups.items()):
        glb.attach(key, items)
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".glb-", dir=path.parent) as folder:
        stage = Path(folder) / "campus.glb"
        glb.write(stage)
        nodes, meshes, digest = verify(stage, groups, glb.ntri)
        if os.name == "nt":
            stage.rename(path)
        else:
            os.link(stage, path)
    print(
        "GLB_OK",
        "nodes",
        nodes,
        "meshes",
        meshes,
        "triangles",
        glb.ntri,
        "bytes",
        path.stat().st_size,
        "sha256",
        digest,
        flush=True,
    )


if __name__ == "__main__":
    main()
