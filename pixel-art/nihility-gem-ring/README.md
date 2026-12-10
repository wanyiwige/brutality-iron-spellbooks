# 虚无学派宝石戒指 · 静态试稿

2026-12-11。用于审看戒指造型，尚未注册成物品、替换资源或部署游戏。

- 原图：`nihility_gem_ring_16.png`，16×16、RGBA、硬透明边缘。
- 透明放大：`nihility_gem_ring_8x.png`，128×128，最近邻8倍。
- 展示预览：`nihility_gem_ring_preview.png`，320×320，最近邻20倍，中性灰底。
- 重建：`python build.py`，使用本机 pixel-art-studio 的 pixelstudio 库。

参考本项目现有 `nihility_rune`、`nihility_upgrade_orb`、`scroll_nihility`、`void_tome_inventory` 的冷灰、蓝紫灰、浅白高光及黑色负形。戒圈和镶座为本次新绘制，保持左上切面宝石、右下戒孔的倾斜构图。

V1审看记录：第一遍检查发现透明图形叠印不能擦除戒孔，改为逐像素擦除；第二遍检查确认戒孔与镶座分开，并补足下边缘暗面、底部1px透明边界。V1为11种可见颜色，原图与构建脚本保留在 `v1`。

V2按用户意见缩小宝石镶座，扩大戒环与指孔，增加宝石中央的黑色面积；保留冷银灰与蓝紫切面。最终16×16、10种可见颜色、无半透明、包围盒(1,1,15,15)。带 `_v2_` 名称的原图与展示预览也单独导出，便于区分。

V3根据用户提供的参考重新制作外形：保留左上方的近方形宝石镶座、细戒臂、大戒孔和原参考的透明轮廓。用户明确仅参考外形，颜色不沿用参考的青灰银与亮色宝石；改用虚无学派冷蓝紫银、黑色中心。原图 `nihility_gem_ring_v3_16.png`，20倍预览 `nihility_gem_ring_v3_preview.png`。16×16、11色、无半透明；逐像素核对参考形状记录的透明蒙版一致。V2源文件和基础输出归档在 `v2`。

V4在宝石周围加入虚无卷轴风格的环，采用卷轴原图中的冷白、灰紫色。静态稿为 `_v4_`；应用户随后要求增加动效，最终动画由 `animate.py` 独立重建。

- 游戏动画：`nihility_gem_ring_animated.png`，16×640，40帧，每帧16×16。
- 动画元数据：同名 `.png.mcmeta`，`frametime: 2`、`interpolate: false`，循环4秒。
- 动态预览：`nihility_gem_ring_animated_preview.gif`，20倍最近邻、中性底。
- 首帧：`nihility_gem_ring_animated_first_16.png`；逐帧总览：`animation_contact.png`。
- 环围绕宝石转动，按深度分成后、前两部分。后环被宝石遮挡；黑色核心持续保留。本体下半部各帧逐像素一致，戒孔持续透明。使用逐帧总览检查相邻变化；原生贴图与GIF时长另作解码校验。尚未注册游戏物品或部署。
