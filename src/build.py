# SPDX-FileCopyrightText: 2026 NiceAsiv
# SPDX-License-Identifier: GPL-3.0-or-later
"""Build data only. Use an isolated factory-startup background process."""
import sys
from pathlib import Path
import bpy

flags = sys.argv[1:sys.argv.index('--')] if '--' in sys.argv else []
if not bpy.app.background or bpy.data.filepath or not {
        '--factory-startup', '--disable-autoexec', '--offline-mode'}.issubset(flags):
    raise RuntimeError('请使用 README 中的独立离线后台构建命令')
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from options import MODE, output, procedural, route_mode

bpy.ops.wm.read_factory_settings(use_empty=True)
prefs = bpy.context.preferences.filepaths
prefs.file_preview_type = 'NONE'
prefs.save_version = 0

from geometry import ROOT, scene, random
from college import hall, colleges, culture
from grounds import landscape
from north import build_north
from south import build_south
from facades import build_facades
from extras import build_extras
from winter import build_winter
from arbor import street_detail
from finishes import finishes
from understory import undergrowth
from hillside import build_hill
from courtyard_courts import build_courts
from studios_landscape import studios
from lighting import setup
from track_clearance import clear_track
from weather import weather

hall()
colleges()
culture()
landscape()
for region in (build_north, build_south, build_facades, build_extras, build_winter):
    state = random.getstate()
    random.seed(4242)
    region()
    random.setstate(state)
street_detail()
finishes()
undergrowth()
build_hill()
state = random.getstate()
build_courts()
studios()
random.setstate(state)
setup()
clear_track(scene)
from minxing_fix import finish_minxing_planting
finish_minxing_planting(scene)
from parking_fix import parking
parking(scene)
from stadium_fix import clear_stadium
from bus_fix import build as build_bus
from gates_fix import build as build_gates
from plaza_fix import build as build_plaza
clear_stadium(scene)
build_bus()
build_gates()
build_plaza()
from front_college import build as build_front_college
build_front_college()
from front_ne import build as build_front_ne
build_front_ne()
from front_other import build as build_front_other
build_front_other()
weather()
scene.name = '校园建筑研究 · V4 · ' + MODE
scene['Revision'] = 'V4 · Community'
scene['look'] = MODE
scene['Model'] = 'NiceAsiv / XJTU Innovation Harbour · original geometry CC BY 4.0 https://creativecommons.org/licenses/by/4.0/'
scene['Source'] = 'https://github.com/NiceAsiv/xjtu-innovation-harbour'
scene['Attribution'] = '© OpenStreetMap contributors, ODbL 1.0 https://www.openstreetmap.org/copyright' + ('' if procedural else ' | Poly Haven CC0')
scene['Orientation'] = 'Metres, local +Y bearing 329.06 degrees'
scene.frame_set((scene.frame_start + scene.frame_end) // 2)
bpy.context.view_layer.update()
# Blender 4.3 temporarily leaves a Library ID after appending a local mesh.
bpy.data.orphans_purge(do_recursive=True)
if len(bpy.data.libraries):
    if any(block.library is not None for block in bpy.data.user_map()):
        raise RuntimeError('仍有链接对象，无法移除素材库')
    bpy.data.batch_remove(ids=list(bpy.data.libraries))
if not scene.camera or not scene.world or not bpy.data.meshes:
    raise RuntimeError('场景不完整')
required = ('敏行楼 · 南门三联拱贯通通道', '源居楼 · 7号楼连续折板与双院联廊',
            '源居楼 · 长条光伏与三角桁架方天窗', '19 泓润楼 · 西院 · 上人屋面',
            '20 泓德楼 · 上人屋面', '21 泓仁楼 · 上人屋面',
            '涵英楼 · 西侧停车场 · 四排车位与止轮器',
            '涵英楼 · 东侧停车场 · 四排车位与止轮器',
            '敏行楼 · 北门 · 三拱通廊与铁艺门禁',
            '敏行楼 · 中庭 · 三联高拱窗与山墙',
            '躬行楼 · 主入口精修 · 透窗铜栏与绒绳',
            '19 泓润楼 · 西院 · 六跨门厅', '20 泓德楼 · 六跨门厅',
            '阅览中心 · 西侧月洞玻璃门与坡道',
            '畅园 · 西门弧形门廊与闸机', '泓理楼 · 南门石材门框与内凹玻璃窗')
for name in required:
    ob = scene.objects.get(name)
    if not ob or ob.type != 'MESH' or not ob.data.polygons or ob.hide_viewport:
        raise RuntimeError('缺少 V4 场景组件 ' + name)
    if name.endswith('六跨门厅') and not ob.get('front_complete'):
        raise RuntimeError('未应用新版深窗门厅 ' + name)
counts = (len(bpy.data.libraries), len(bpy.data.texts),
          sum(ob.type in {'FONT','CURVE'} for ob in bpy.data.objects),
          sum(font.users > 0 for font in bpy.data.fonts))
if any(counts):
    raise RuntimeError('发现外链库、脚本或文字曲线 ' + str(counts))
asset_dir = ROOT / 'assets'
images = []
for image in bpy.data.images:
    if image.source != 'FILE' or not image.filepath:
        continue
    path = Path(bpy.path.abspath(image.filepath)).resolve()
    if not path.is_relative_to(asset_dir) or not path.is_file():
        raise RuntimeError('缺失或外部纹理 ' + image.name)
    images.append((image, path))
if procedural:
    if images:
        raise RuntimeError('程序模式意外引用文件贴图')
elif not images or not any(p.suffix.lower() == '.hdr' for _,p in images):
    raise RuntimeError('未加载天空或场景贴图')

# The file remains portable if moved away from the source tree.
for image, path in images:
    data = path.read_bytes()
    image.filepath_raw = '//assets/' + path.relative_to(asset_dir).as_posix()
    image.pack(data=data, data_len=len(data))
    if not image.packed_file or image.packed_file.size != len(data):
        raise RuntimeError('贴图未正确打包 ' + image.name)

if route_mode == 'slow':
    sys.path.insert(0, str(ROOT / 'tools'))
    from flight import apply
    apply(scene, MODE)
else:
    scene.render.engine = 'CYCLES'
    scene.render.filepath = '//frames/classic/' + MODE + '/cam'

# Open in Solid mode, looking along the main axis, without a rendered thumbnail.
from mathutils import Vector
for screen in bpy.data.screens:
    for area in screen.areas:
        if area.type == 'VIEW_3D':
            sp = area.spaces.active
            sp.clip_start, sp.clip_end = .15, 15000
            view = sp.region_3d
            view.view_location, view.view_distance = (0, -280, 15), 1450
            view.view_rotation = Vector((-.25, .74, -.98)).to_track_quat('-Z', 'Y')
            view.view_perspective = 'ORTHO'
            sp.shading.type, sp.shading.color_type = 'SOLID', 'MATERIAL'
            sp.overlay.show_overlays = False
if output is not None:
    output.parent.mkdir(parents=True, exist_ok=True)
    if output.exists() or prefs.file_preview_type != 'NONE':
        raise RuntimeError('输出路径已存在或缩略图处于开启状态')
    result = bpy.ops.wm.save_as_mainfile(filepath=str(output), compress=True,
                                          relative_remap=False, check_existing=True)
    if 'FINISHED' not in result or not output.is_file():
        raise RuntimeError('未能保存场景')
print('BUILD_OK', 'V4', MODE, 'components', len(required), 'objects', len(scene.objects), 'meshes', len(bpy.data.meshes),
      'unique_polygons', sum(len(me.polygons) for me in bpy.data.meshes),
      'file_images', len(images), 'text_curves', 0, 'thumbnail', prefs.file_preview_type,
      'bytes', output.stat().st_size if output else 0, flush=True)
