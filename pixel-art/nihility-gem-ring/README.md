# 虚无学派宝石戒指 · 静态试稿

2026-12-11。用于审看戒指造型，尚未注册成物品、替换资源或部署游戏。

- 原图：`nihility_gem_ring_16.png`，16×16、RGBA、硬透明边缘。
- 透明放大：`nihility_gem_ring_8x.png`，128×128，最近邻8倍。
- 展示预览：`nihility_gem_ring_preview.png`，320×320，最近邻20倍，中性灰底。
- 重建：`python build.py`，使用本机 pixel-art-studio 的 pixelstudio 库。

参考本项目现有 `nihility_rune`、`nihility_upgrade_orb`、`scroll_nihility`、`void_tome_inventory` 的冷灰、蓝紫灰、浅白高光及黑色负形。戒圈和镶座为本次新绘制，保持左上切面宝石、右下戒孔的倾斜构图。

审看记录：第一遍检查发现透明图形叠印不能擦除戒孔，改为逐像素擦除；第二遍检查确认戒孔与镶座分开，并补足下边缘暗面、底部1px透明边界。最终检查16×16、11种可见颜色、无半透明、主体包围盒(1,1,15,15)。
