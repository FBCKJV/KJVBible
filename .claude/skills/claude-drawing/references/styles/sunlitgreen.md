# Sunlit greenery (夏日光绿)

`lib/sunlitgreen.py` · `SunlitGreen` · examples: `examples/sunlitgreen_stream_steps.py`, `examples/sunlitgreen_window_seat.py`

bright, high-key summer daylight as an anime background painter or a digital-gouache illustrator paints it — no outlines, hard-edged flat shapes, a faint paper tooth. The leaves carry it: `canopy()` packs every mass with small sub-clump domes that each catch the sun, cuts that light into a few flat greens (deep teal-green, mid green, yellow-lime, a pale glint) and paints them darkest first, each tone as one shape (solid for far trees, leaves only for near ones) whose whole edge is stamped with leaf clusters pointing outward, so sunlit leaves lie over shaded ones with crisp, leafy edges; some leaves swap a tone (`mottle`), the outer zone thins into separate sprays (`airy`), and small holes show the sky and twigs. `spray()` paints near branches of big leaves, each two flat halves split at the midrib. Leaf shadows (`leaf_shadow()`: shadow masses fringed with leaf clusters, loose sprays, sun flecks) are laid over sunlit surfaces as a blue-grey multiply or cut out of warm, window-shaped sun patches, so sun-bleached whites are warm cream in the light and cool blue-grey in the shade; `soft()` puffs any outline into a few flat tones (cushions, pots, faceted boulders with moss caps and a thin warm terminator). Clear water: a pebbled bed under transparent teal, the scene mirrored with every thin band shifted sideways, smeared, flattened to a few paints and cut into horizontal strokes, with boulders standing in it that have their own broken reflections and a ripple line. Every shape goes through a 2× supersampled id-map rasteriser, so one picture holds tens of thousands of leaves

## Example notes

| 夏日光绿 · Sunlit Greenery | `lib/sunlitgreen.py` · `SunlitGreen` | `examples/sunlitgreen_window_seat.py` 窗边的座位 · The Window Seat（1152×2048 的 9:16 手机壁纸：一间白色的屋子，一扇白框高窗里满是夏天的树，透出干净的蓝天和一小团积云——近处一棵树的树冠一片叶子一片叶子地画，外圈散成一簇簇、透出天空和细枝，后面是平涂的树团和远处的树林；窗下一张内嵌的窗边座，门板凹进去，亚麻坐垫上靠着藏青格子、白色和橙色三个靠垫，一本摊开的书、一杯茶，靠垫上落满冷蓝色的叶影；窗边一幅半透明的纱帘，左边一盆树冠用叶簇画的小榕树，天花板上垂下一盆垂叶植物，右下角一丛深色大叶探进画面，凳子上两本书；左墙上一块带窗格十字和叶影的暖色光斑，从窗里照进来的阳光铺在木地板上，碎成叶影；`--preset late` 是同一间屋子的傍晚金光（薰衣草色的墙、琥珀色的光斑、叶子偏金，只用来做动图）；`--layout wide` 把同一间屋子排成 1920×1080，`--stages` 出空纸、天、远树、近树、墙和窗、墙上的光斑、地板、窗边座、照进来的光 9 个阶段加成品）；`examples/sunlitgreen_stream_steps.py` 溪边石阶 · Steps Down to the Stream（1152×2048：两棵树的树冠框出一块蓝天和一小团积云，下面一段浅色石阶从溪边爬上绿坡、钻进阳光下的灌木丛，阶面上落着叶影；前景是一条清澈的溪——透明的青绿下看得见卵石，树、天和石头的倒影碎成横向的笔触——几块晒白的大石头立在水里，顶上暖奶油色、背光处冷蓝灰，头上长着苔藓，水线处一道亮的涟漪；右边一枝大叶探进来；`--layout wide` 排成 1920×1080，`--stages` 出空纸、天、远处的树林、绿坡和石阶、灌木和草、树干和树冠、溪水、水里的石头 8 个阶段加成品） | 约 4 秒 / 6 秒 |

## API

**夏日光绿 `SunlitGreen`**：
- 思路：照日本动画背景美术和数码水粉那类「夏天满眼绿」的插画：所有东西都是硬边的平涂形，先远后近一层层画（天、远树、中树、近树、屋子、光、近处的植物）；绿植是成千上万片清晰的平涂叶子按明暗一层层叠出来的；白色的东西先画受光的颜色、再盖冷色叶影（或者先画背光、再挖出暖色光斑）；水最后画，照着已经画好的东西出倒影。
  - 光栅器：一批多边形按序号画进 2 倍超采样的 id 图（Pillow），id 查颜色和不透明度，再 2×2 平均回原尺寸：边是硬的、有抗锯齿；列表顺序就是覆盖顺序；一片叶子几微秒，一幅画几万片叶子。多边形的边先细分再轻轻抖一下（`_wobble`），是画出来的边、不是尺子画的。
  - 叶团 `canopy()`：团块 (cx, cy, rx, ry[, shade]) 是大穹顶，里面排满小团块（半径约 `sub` 片叶子），每个小团块是一个向阳一面亮的小穹顶；小团块法线和大穹顶法线混合，加噪声、越往下越暗、缝里遮挡，得到明度，按 `levels` 切成几种平涂绿（`tones`，深 → 亮）。每个色阶从暗到亮各画一层：`fill=1`（远树、中树）是一整块实心的形，`fill=0`（近处的树）只用叶子铺（最暗的一层总是实心的底）；每层的整条边都盖一圈朝外的小叶簇，所以亮的叶团压在暗的上面、边是一片片叶子，轮廓也全是叶子；`mottle` 把一部分叶子换成上下一个色阶（亮叶暗叶交错）；`airy` 用粗噪声把团块外圈掏空，边缘散成一簇簇、中间透出天空；`holes` 在里面打天空小洞（取那个高度的天色、提亮），洞边再压几片叶子，`twigs` 在洞里露出细枝；`glint` 在最亮的叶子上撒浅色高光；`hole_colour` 给室内的植物用墙色代替天色。
  - 近处的叶子 `spray()`：枝条（点列，从根到梢）上一片片大叶子，梢头一圈莲座叶；每片叶子沿中脉分成两半平涂，朝阳的一半亮一个色阶，向阳的叶子有浅色中脉和一道细的暖边，背阴的叶子中脉是深的；先画背阴的、再画向阳的。`grass()` 一丛丛平涂草叶；`limb()` 树干和枝，向阳一侧一条亮带，`bark` 加顺纹理的树皮笔触。
  - 光：`leaf_shadow()` 出一张斑驳的叶影遮罩——低频场给出大块阴影，阴影边缘是一圈朝外的尖叶簇，阳光里散着几簇叶影，阴影里打出小光斑；`squash` 把它压扁给透视里的地板用。`shade()` 在画好的东西上盖冷色阴影（乘一个蓝灰：奶油色变蓝灰、暖石头变紫灰、黄绿草变青绿）；`sunlight()` 盖暖色阳光（和奶油色做滤色，`tint` 再乘一点颜色，给傍晚更深的琥珀色）；`dapple()` 在一块区域上一步做完。两种用法：先画受光的颜色、再盖叶影（`mode='shade'`），或者先画背光、再盖一块光斑（比如窗的形状）、光斑里挖出叶影（`mode='sun'` 或直接 `sunlight()`）。
  - 实体 `soft()`：任意轮廓先鼓成高度场（边上像枕头，`dome` 更圆，`facets` 用几个随机平面切出石头的面），打光后切成几个平涂色阶；`levels='q'` 按分位数切、保证每个色阶都出现；`warm` 在明暗交界画一道细暖线；`clean` 把小到看不出形体的色块岛并掉（不然像洞）。基于它的有 `rock()`（晒白的大石头和苔藓帽；`wet=` 时站在水里：水下的部分染上水色，有自己的碎倒影和水线一道亮涟漪）、`cushion()`（鼓鼓的靠垫，可画条纹或格子）、`pot()`（按圆柱分的竖色带）；还有 `box()`、`panel()`（凹进去的门板）、`face()`、`window()`（白窗框：受光面加冷色的侧面，返回玻璃的遮罩）、`curtain()`（半透明纱帘的褶）、`boards()`（一点透视的木地板）、`book()`、`mug()`、`gradient()`、`strokes()`（一块区域里看得见的笔触）。
  - 水 `water()`：先画卵石床，透过透明的青绿（离观者越远越深越蓝）；再把 `line` 以上已经画好的画面倒过来（`reflect_scale` 拉长），每条细横带各自左右错开一点，横向抹开、压成十几种颜色，再用一层横向的尖头笔触去裁：远处连成一片镜面，近处稀疏成簇、露出水底；最后几道浅色的天光。要先画完它要倒映的东西。
  - 天：`sky()` 三段渐变（会记住，树冠里的天空小洞按高度取色）；`cloud()` 小积云：团块排在平底的穹顶上，高度场融开，沿噪声扭过的边界切成三个平涂色阶，边是硬的、略碎，小洞会被填上。
  - 收尾：`finish()` 只记参数、在 render 里加（每张阶段快照都和成品一致，要在画第一笔之前调用）：最亮处的泛光、往浅色空气提一点、很淡的纸纹和细颗粒。
- 构造：`SunlitGreen(W, H, seed, keep_stages=True, stages_dir=None, light=(-0.55, -0.7, 0.45))`，`light` 是指向太阳的方向（x 右、y 下、z 朝观者）；先 `finish()` 再画。坐标是画面像素，y 向下；`k` = min(W, H) / 1000。画布一开始是暖白的纸色（动图的第一帧）。
- 天：`sky(top, mid, bottom, y0, y1, mid_at)`、`sky_at(y)`；`cloud(cx, base, w, h, seed, light, tones, n, levels, rough, merge)`（`base` 是平的云底）。
- 植物：`canopy(clumps, tones, leaf, light, holes, far, sub, levels, noise, bottom_dark, blend, haze, edge_leaves, sprinkle, width, shape, hole_size, fill, glint, mottle, twigs, twig_colour, hole_colour, airy, seed)`——`leaf` 叶长（× k，远树 7–10、近树 20–24），`far` 往雾色里混；`spray(stems, leaf, width, tones, rosette, along, droop, bend, light, rim, rim_w, midrib, stem, stem_w, far, seed, lit_bias)`；`grass(x0, x1, y, h, n, tones, lean, width, far, curve, seed, ys)`；`limb(path, w0, w1, colour, lit, lit_w, alpha, bark, seed)`。
- 光：`leaf_shadow(box, cover, leaf, squash, scale, flecks, seed)` 返回遮罩；`shade(mask, tint, strength, add, add_k)`；`sunlight(mask, colour, strength, tint)`；`dapple(region, cover, leaf, squash, scale, flecks, mode, strength, tint, colour, seed)` 返回用到的遮罩。
- 实体：`soft(pts, tones, light, bevel, levels, noise, wobble, warm, warm_w, facets, flat, dome, clean, seed, clip)`、`rock(cx, cy, rx, ry, tones, facets, rough, flat_base, moss, warm, bevel, wet, seed, light)`、`face(pts, colour, alpha, wobble, seed)`、`box(front, top, side, tones)`（返回三个面的遮罩）、`panel(x0, y0, x1, y1, colour, lit, shade, bevel)`、`window(x0, y0, x1, y1, cols, rows, frame, bar, colour, lit, shade, depth)`（`rows` 可以是横档位置的列表）、`cushion(cx, cy, w, h, tones, round_, tilt, bulge, stripes, light, bevel, seed)`（`stripes=(颜色, 条数, 宽度, 角度[, True 再加一组横的成格子])`）、`curtain(x0, x1, y0, y1, folds, tones, alpha, sway, seed)`、`boards(y0, y1, vp, n, x_span, tones, gap, gap_w, seed)`、`pot(cx, top, w, h, colour, rim, light)`、`book(cx, cy, w, h, open_, cover, tilt)`、`mug(cx, base, w, h, colour, handle, tea)`；还有 `fill`、`poly`、`mask`、`gradient`、`strokes`。
- 水：`water(box, line, mask, deep, mid, shallow, reflect, near_reflect, stroke, density, pebbles, pebble_size, ripple, sky_glints, reflect_scale, seed)` 返回水面遮罩。
- 输出：`render()`、`composite()`、`stage(name)`、`save(path, stages_dir)`；`save('x.jpg')` 默认 quality 92、4:4:4 色度。
- 颜色用 `PAINTS` 里的名字（天：sky_top sky sky_low sky_hole haze cloud cloud_half cloud_shade；叶：leaf_deep leaf_shade leaf_mid leaf_light leaf_sun leaf_glint；树皮：bark bark_light；白：white_sun white white_half white_shade white_deep；木头：wood_sun wood wood_shade wood_deep；石头：stone_sun stone stone_half stone_shade stone_deep warm_edge；苔藓：moss_sun moss moss_shade；水：water_deep water water_shallow pebble；点睛：blue_cloth orange_cloth terracotta book_red book_teal book_mustard paper）或 '#rrggbb'；叶子的色阶用 `LEAVES` 的名字（'summer' 'gold' 'moss'）或一个从暗到亮的颜色列表。
- 两个范例都把版式收在 `LAYOUTS` 里（`page` 1152×2048、`wide` 1920×1080：窗、屋里的东西、各团树的位置），同一个 `scene()` 画两种版式；窗边的座位另有 `PRESETS`（`noon` 正午、`late` 傍晚金光：天色、阳光颜色和 `tint`、墙色、叶子色阶）。

## Known faults to check for

**夏日光绿**

| 问题 | 改法 |
|---|---|
| 叶子撒成满树均匀的彩色碎片，像噪点、像西兰花 | 改成按色阶一层层画的形：每个色阶是一整块，只在边上盖朝外的叶簇；明暗来自大团块里排的小团块，各自向阳一面亮 |
| 色阶的实心块边是糊的，叶子下面露出圆滚滚的平滑团块 | 实心块改成阈值后只做约 1 像素的抗锯齿；近处的树 `fill=0` 只用叶子铺，只有最暗的一层是实心底 |
| 天空小洞是一块块直边的蓝色多边形，像漏了颜色 | 洞的颜色往浅天色里提，洞边再压三片叶子，洞的轮廓变成叶子围出来的凹边 |
| 「碎片」形状的叶子像水晶、像菱形 | 换成带尖的卵形叶子和 9 边的圆叶混用 |
| 亮的叶团是一整片均匀的黄绿 | `mottle`：一部分叶子换成上下一个色阶，亮叶暗叶交错 |
| 树冠是一个满满当当的圆球 | `airy`：粗噪声把团块外圈掏空，边缘散成一簇簇、透出天空；噪声太细（不到 4 片叶子的尺度）会被边上的叶子重新填满，看不出来 |
| 积云是一串叠起来的小球，有一朵中间有个洞 | 团块的高度场先融开再算法线、切三个色阶；覆盖率做一次闭合，填掉小洞 |
| 屋子灰扑扑的，墙上的光斑几乎看不见 | 墙的底色用偏冷的浅灰蓝（背光），光斑用暖奶油色滤色、强度 1，明暗才分得开 |
| 地板的叶影像一滩泼出来的颜料、像一个个小动物剪影 | 阴影块的边改成一圈朝外的尖叶簇，叶子放大到 34 px × k，散在阳光里的叶影减到一半 |
| 窗台上的阳光是一条直边的白带，把靠垫拦腰截断 | 靠垫直接画成受光的颜色，再用 `dapple(mode='shade')` 盖冷蓝的叶影 |
| 靠垫是一块扁平的板，中间只有一个颜色 | `soft()` 加 `dome` 让中间也有起伏，`levels='q'` 按分位数切色阶 |
| 花盆底角一块孤立的深蓝椭圆，石头底部几个蓝色小圆点，像破洞 | 花盆改成按圆柱的竖色带；`soft(clean=…)` 把太小的色块岛并掉 |
| 树皮笔触是一个个水滴形的深点，像豹纹 | 改成又细又长、顺着树干、颜色只差一点的纹理 |
| 水面是均匀的绿色碎横线，看不出倒影 | 倒影改成整个画面倒过来、每条横带左右错开、横向抹开再压成十几种颜色，用横笔触去裁；远处连成镜面，近处稀疏 |
| 水是一片发灰的灰绿，看不到天光 | 水底改成橄榄青绿加饱和的卵石，近处的倒影覆盖率 0.08 → 0.32，`reflect_scale` 1.4，天的蓝色映到近处 |
| 水里的石头像浮在水面上 | `wet=`：水下部分染上水色、石头自己的碎倒影、水线一道亮涟漪 |
| 石阶像悬在空中的梯子横档 | 石阶嵌进一块绿坡，两边的灌木压住石阶两端，每级下面一道深色的缝，阶面盖叶影 |
| 前景的盆栽像一架挂满塑料叶的梯子 | 换成树冠用 `canopy()` 画的小榕树（`hole_colour` 用墙色），近处只留一丛深色大叶 |
| 傍晚的光斑在浅色墙上还是淡奶油色 | `sunlight(tint=…)`：滤色之后再乘一点琥珀色 |
