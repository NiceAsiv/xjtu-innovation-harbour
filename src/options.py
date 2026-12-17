# SPDX-FileCopyrightText: 2026 NiceAsiv
# SPDX-License-Identifier: GPL-3.0-or-later
"""Command-line options for an isolated Blender session."""
import argparse
import sys
from pathlib import Path

periods = {
    'day': (1, 1800), 'rain': (529, 780), 'snow': (745, 1020),
    'gold': (988, 1668), 'blue': (1632, 1800)
}
parser = argparse.ArgumentParser(description='离线构建 V4 校园场景')
parser.add_argument('--look', choices=periods, default='day')
parser.add_argument('--route', choices=['slow', 'classic'], default='slow',
                    help='慢飞 25 镜或早期连续航线')
parser.add_argument('--procedural', action='store_true', help='不用素材包，改用程序材质和天空')
target = parser.add_mutually_exclusive_group(required=True)
target.add_argument('--output', type=Path, help='指定新的 .blend 文件')
target.add_argument('--check-only', action='store_true', help='仅在内存构建并检查，不写工程文件')
args = parser.parse_args(sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else [])
MODE = args.look
route_mode = args.route
procedural = args.procedural or not (Path(__file__).resolve().parents[1] / 'assets').is_dir()
print('Surface detail:', 'procedural' if procedural else 'Poly Haven assets', 'route:', route_mode)
first, last = periods[MODE]
output = None
if not args.check_only:
    output = args.output.resolve()
    if output.suffix.lower() != '.blend' or output.exists() or args.output.is_symlink():
        parser.error('输出必须是尚不存在的 .blend 文件')
    base = Path(__file__).resolve().parents[1]
    if any(output.is_relative_to(base / d) for d in ('assets', 'src', 'tools', '.git')):
        parser.error('请把输出放在独立目录，例如 out/day.blend')
