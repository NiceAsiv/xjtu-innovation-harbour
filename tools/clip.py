# SPDX-FileCopyrightText: 2026 NiceAsiv
# SPDX-License-Identifier: GPL-3.0-or-later
"""Check a marked shot in Blender. Only --render starts Cycles and FFmpeg."""
import argparse
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

import bpy


def gpu_only(scene):
    prefs = bpy.context.preferences.addons['cycles'].preferences
    for backend in ('OPTIX', 'CUDA', 'HIP', 'METAL', 'ONEAPI'):
        try:
            prefs.compute_device_type = backend
            prefs.refresh_devices()
        except (TypeError, RuntimeError, ValueError):
            continue
        devices = [dev for dev in prefs.devices if dev.type == backend]
        if devices:
            for dev in prefs.devices:
                dev.use = dev.type == backend
            scene.render.engine = 'CYCLES'
            scene.cycles.device = 'GPU'
            print('CYCLES_GPU', backend, [d.name for d in devices], flush=True)
            return
    raise RuntimeError('未检测到支持的 Cycles GPU，已停止')


def select(scene, key):
    if '航线版本' not in scene:
        raise ValueError('需要慢飞版工程')
    first = 1
    for row in json.loads(Path(__file__).with_name('route.json').read_text('utf8')):
        length = round(row['seconds'] * 30)
        if row['id'] == key:
            if row['look'] != scene.get('look'):
                raise ValueError(f"请使用 {row['look']}.blend")
            last = first + length - 1
            for frame in (first, (first + last) // 2, last):
                scene.frame_set(frame)
                if not scene.camera or not scene.camera.name.startswith('慢飞 · ' + key + ' '):
                    raise ValueError('工程与 route.json 的镜头不匹配，请按当前航线重新构建')
            return first, last
        first += length
    raise ValueError('没有该镜头，请查阅 docs/route.md')


def main():
    args = sys.argv[1:sys.argv.index('--')] if '--' in sys.argv else []
    if not (bpy.app.background and bpy.data.filepath and
            {'--factory-startup', '--disable-autoexec', '--offline-mode'}.issubset(args)):
        raise RuntimeError('请按使用说明传入 Blender 工程和后台参数')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--shot', required=True)
    parser.add_argument('--render', action='store_true', help='显式开启 GPU 渲染')
    parser.add_argument('--output', type=Path)
    parser.add_argument('--width', type=int, choices=(1280, 1920, 3840), default=1920)
    parser.add_argument('--samples', type=int, default=16)
    opt = parser.parse_args(sys.argv[sys.argv.index('--') + 1:])
    scene = bpy.context.scene
    first, last = select(scene, opt.shot)
    print('SHOT_OK', opt.shot, first, last, last-first+1, 'frames', flush=True)
    if not opt.render:
        print('Check only. No GPU query or render.')
        return
    if not opt.output or opt.output.suffix.lower() != '.mp4' or not 1 <= opt.samples <= 4096:
        parser.error('需要新的 .mp4 文件和 1 至 4096 之间的采样数')
    ffmpeg = shutil.which('ffmpeg')
    if not ffmpeg:
        raise RuntimeError('请先将 FFmpeg 加入 PATH')
    dest = opt.output.absolute()
    if dest.exists() or dest.is_symlink():
        raise FileExistsError(dest)
    dest.parent.mkdir(parents=True, exist_ok=True)
    gpu_only(scene)
    scene.cycles.samples = opt.samples
    scene.frame_start, scene.frame_end, scene.frame_step = first, last, 1
    scene.frame_set(first)
    r = scene.render
    r.resolution_x, r.resolution_y = opt.width, opt.width * 9 // 16
    r.resolution_percentage = 100
    r.fps, r.fps_base = 30, 1
    r.image_settings.file_format, r.image_settings.color_mode = 'PNG', 'RGB'
    r.image_settings.color_depth, r.image_settings.compression = '8', 15
    r.use_file_extension = True
    # Keep the frames for recovery, even if FFmpeg is interrupted.
    folder = Path(tempfile.mkdtemp(prefix=opt.shot + '-', dir=dest.parent))
    r.filepath = str(folder / 'frame_####')
    print('FRAMES', folder, flush=True)
    if 'FINISHED' not in bpy.ops.render.render(animation=True):
        raise RuntimeError('渲染未完成')
    for f in range(first, last + 1):
        if not (folder / f'frame_{f:04d}.png').is_file():
            raise RuntimeError(f'缺少第 {f} 帧')
    subprocess.run([ffmpeg, '-nostdin', '-n', '-v', 'error', '-framerate', '30',
                    '-start_number', str(first), '-i', str(folder / 'frame_%04d.png'),
                    '-frames:v', str(last-first+1), '-c:v', 'libx264', '-pix_fmt', 'yuv420p',
                    '-vf', 'scale=out_color_matrix=bt709', '-colorspace', 'bt709',
                    '-color_primaries', 'bt709', '-color_trc', 'bt709', '-crf', '16',
                    '-metadata', 'comment=Model: NiceAsiv (CC BY 4.0) | Map data © OpenStreetMap contributors https://www.openstreetmap.org/copyright',
                    '-movflags', '+faststart', str(dest)], check=True)
    print('MOVIE_OK', dest, flush=True)


if __name__ == '__main__':
    main()
