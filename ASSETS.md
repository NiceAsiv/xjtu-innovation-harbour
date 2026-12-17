# 素材索引

GitHub 版默认使用程序天空、程序材质和简化灌木。可选模型包中的以下素材来自 [Poly Haven](https://polyhaven.com/)，使用 [CC0 许可](https://polyhaven.com/license)。上游原件曾核对官方文件接口的 MD5。打包时仅清除了两份灌木工程中保留的工作目录和库引用路径，原始 MD5 不适用于处理后的副本。天空使用 4K HDR，地表采用 2K 色彩图、1K 位移图。灌木采用 LOD0 和原有 1K 贴图。

| 用途 | 资源 | 作者 |
| --- | --- | --- |
| 白天 | [Kloofendal 48d Partly Cloudy (Pure Sky)](https://polyhaven.com/a/kloofendal_48d_partly_cloudy_puresky) | Greg Zaal、Jarod Guest |
| 雨天 | [Kloofendal Overcast (Pure Sky)](https://polyhaven.com/a/kloofendal_overcast_puresky) | Greg Zaal |
| 雪天 | [Snow Field (Pure Sky)](https://polyhaven.com/a/snow_field_puresky) | Jarod Guest、Sergej Majboroda |
| 落日 | [Qwantani Sunset (Pure Sky)](https://polyhaven.com/a/qwantani_sunset_puresky) | Greg Zaal、Jarod Guest |
| 暮色 | [Qwantani Dusk 2 (Pure Sky)](https://polyhaven.com/a/qwantani_dusk_2_puresky) | Greg Zaal、Jarod Guest |
| 草坪大尺度变化 | [Grass Ground](https://polyhaven.com/a/grass_ground) | Charlotte Baglioni |
| 草坪与运动场 | [Leafy Grass](https://polyhaven.com/a/leafy_grass) | Charlotte Baglioni |
| 广场砖缝 | [Concrete Tiles 02](https://polyhaven.com/a/concrete_tiles_02) | Charlotte Baglioni |
| 院楼红砖 | [Brick Wall 09](https://polyhaven.com/a/brick_wall_09) | Rob Tuytel、Matterfield |
| 步道铺石 | [Rectangular Paving](https://polyhaven.com/a/rectangular_paving) | Dimitrios Savva |
| 林下小灌木 | [Shrub 03](https://polyhaven.com/a/shrub_03) | Rico Cilliers |
| 绿篱与树池 | [Shrub 02](https://polyhaven.com/a/shrub_02) | Rico Cilliers |

## 地理数据与参考资料

地图数据 © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright)，适用 [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/)。[src/osm.json](https://github.com/NiceAsiv/xjtu-innovation-harbour/blob/main/src/osm.json) 保留了 558 条地物，共 4,909 个折点。已筛选校园和周边的道路、铁路、建筑、用地等要素，投影、旋转到本地米制坐标。每项依次存放类别、子类、名称和折点，部分建模脚本也使用了从这些数据拟合的坐标。数据文件及相关数据库保留原许可。

场景布局和外观曾参照[校区地图](https://vi.xjtu.edu.cn/cxg/cxgdt.htm)、卫星视图、实景照片和航拍画面。此处提供独立建模成果，未附商业地图瓦片、底图、参考照片、原始航拍、校徽图稿、字体文件或样例音轨。程序材质版不需要申请地图 API。

用于展示视频的地图署名可写作 **Map data © OpenStreetMap contributors, https://www.openstreetmap.org/copyright**。发布视频时与作品说明一起保留，参见 [OSMF 指南](https://osmfoundation.org/wiki/Licence/Attribution_Guidelines)。

## 使用可选素材

将模型包内的 `assets/` 原样放到源码根目录，与 `src/`、`tools/` 平级，并保留 `assets/textures/` 子目录。构建脚本会把实际使用的图片嵌入新工程。若使用的是已构建的社区版 .blend，可直接打开。
