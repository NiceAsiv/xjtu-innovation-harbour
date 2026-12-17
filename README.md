# 飞越创新港 · Blender 校园复原

用 Python 在 Blender 里从空场景搭起西安交通大学中国西部科技创新港。跟着 25 个慢飞机位，从畅园西门走到风帆广场，穿过敏行楼双院，再飞向东北组团和亮灯的涵英楼。

**[复制从零建模提示词](docs/prompt.md)　·　[按建筑找镜头](docs/route.md)　·　[模型许可与署名](LICENSE-MODEL.md)　·　[数据和素材](ASSETS.md)**

这是 NiceAsiv 的非官方校园复原项目。仓库只放代码、航线、说明和一份开放地物摘录。**无需地图密钥、云端账号、外部贴图或已建好的模型，就能生成可编辑的工程。** 完整材质模型和展示视频另行打包，获取方式以作者发布的视频说明为准。

## 先打开一栋楼

准备 [Blender 4.3.2](https://download.blender.org/release/Blender4.3/)，下载本仓库 ZIP 并解压，在含 `src` 的目录打开终端。以下使用 Blender 自带 Python。若 `blender` 不在 PATH，换成完整路径。PowerShell 中带空格的程序路径前加 `&`。

```sh
blender -b --factory-startup --disable-autoexec --offline-mode --python-exit-code 1 -P src/build.py -- --look day --output out/day.blend
```

看到 `BUILD_OK` 后，用 Blender 打开 `out/day.blend`。把时间轴移到 **2221 帧**，按小键盘 **0** 看 19 号泓润楼西门，**2431 帧**切到 20 号泓德楼东门。没有小键盘时，用「视图 → 摄像机 → 活动摄像机」。在大纲视图搜索楼名，选中构件并按小键盘句点可聚焦。

这一步只构建工程，不渲染、不联网。请给每次构建指定新的文件名。默认模式使用程序材质，几何仍是完整校园，内存占用和构建时间取决于设备。若只想测试构建，把 `--output out/day.blend` 换成 `--check-only`。

## 三种用法

| 目标 | 操作 |
| --- | --- |
| 做自己的校园 | 先复制[提示词](docs/prompt.md)。移植时要改楼栋模块、坐标和相机。只换地图文件不能自动生成另一所学校 |
| 看雨雪和暮色 | 将命令里的 `day` 换成 `rain`、`snow`、`gold` 或 `blue`，同时改输出文件名。可选[素材包](ASSETS.md)包含天空、地表和灌木 |
| 做游戏或网页场景 | 用下面的导出命令生成静态 GLB。保留米制几何和顶点色，用简化植被，省略相机、行人、细草和天气。碰撞、室内与导航需要另做 |

```sh
blender -b --factory-startup --disable-autoexec --offline-mode out/day.blend --python-exit-code 1 -P tools/export_glb.py -- --output out/Campus.glb
```

## 试拍一段 7 秒慢飞

先检查镜头，默认不会启动渲染或查询显卡。

```sh
blender -b --factory-startup --disable-autoexec --offline-mode out/day.blend --python-exit-code 1 -P tools/clip.py -- --shot s15
```

需要实际出片时，在获准使用的渲染机上准备支持 libx264 的 FFmpeg 和 Cycles 支持的 GPU，再显式加入 `--render`。下例输出 1280 × 720、30 帧每秒、无声的 H.264 视频。没有合适 GPU 时脚本会停止。序列帧保存在输出文件旁的独立目录中。

```sh
blender -b --factory-startup --disable-autoexec --offline-mode out/day.blend --python-exit-code 1 -P tools/clip.py -- --shot s15 --render --width 1280 --samples 16 --output out/s15.mp4
```

将 `--width` 设为 `1920` 或 `3840` 可提高分辨率。先检查首、中、尾帧的树冠遮挡和建筑透视，再考虑整条航线。不要把夕照工程的中间空档重复拼进影片，具体分段见[时间表](docs/route.md)。

## 模型细节

- 敏行楼内场用圆角草坪、中央石板路和树岛。源居楼保留连续折板、斜翼和屋面天窗。
- 涵英楼东西停车庭院有花带、树池和车棚。东北组团重建了 19、20 号楼的六跨门厅以及与 21 号楼相关的连廊、采光棚和院落。
- 保留阅览中心西侧月洞门、畅园西门、泓理楼南门、公交调度站、田径场与膜顶看台。尺寸、种植、车位和灯光含估算。仅适合室外视觉创作。
- 社区版省去了校徽、牌匾文字、旗面、部分纪念装饰及相关字体轮廓，保留建筑和地名用于检索。展示视频取自带标识的原工程，和本版有可见差异。

### 改哪里

| 文件 | 内容 |
| --- | --- |
| [src/build.py](src/build.py) | 场景装配、关键网格检查、贴图内嵌与保存 |
| [src/geometry.py](src/geometry.py) · [src/grounds.py](src/grounds.py) | 几何工具与道路地块。米制，Z 向上，本地 +Y 方位角约 329.06° |
| [敏行楼](src/minxing_fix.py) · [源居楼](src/yuanju_fix.py) · [东北组团](src/northeast_fix.py) | 各楼的体量、楼板、门窗和庭院 |
| [停车与种植](src/parking_fix.py) · [体育场](src/stadium_fix.py) · [公交站房](src/bus_fix.py) | 重点场地 |
| [tools/route.json](tools/route.json) · [tools/flight.py](tools/flight.py) | 25 镜的机位和 139 秒时间轴。另可用 `--route classic` 构建早期航线 |

**成片进度**　V3 有完整 60 秒原速版和约 69 秒慢飞版。V4 有 20 秒 4K 东北组团片段。139 秒是 V4 相机时间轴长度，后续镜头仍需渲染。

## 来源与限制

| 范围 | 许可 |
| --- | --- |
| 原创 Python 源码 | © 2026 NiceAsiv，[GNU GPL v3](LICENSE) 或任一后续版本，SPDX `GPL-3.0-or-later` |
| 可授权的原创模型与相机动画 | [CC BY 4.0](LICENSE-MODEL.md)，署名 NiceAsiv |
| 地物数据 | © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright)，[ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) |
| 可选天空、纹理和灌木 | [Poly Haven，CC0](ASSETS.md) |
| 现有展示视频、音轨与封面 | 仅供观看，不随代码和模型授权 |

学校及第三方的标识、作品等权利由各自权利人保留。本项目未获校方认证。自行公开新工程前，请检查素材权利和 Blender 可能保留的本机路径。
