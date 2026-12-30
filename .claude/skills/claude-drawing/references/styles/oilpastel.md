# Oil-pastel portrait (油画棒肖像)

`lib/oilpastel.py` · `OilPastel` · examples: `examples/oilpastel_warm_cup.py`

a figure drawn with oil pastels (wax crayons) on white, toothy cold-press paper and left floating as a vignette — no background, at most a smear of sky or a dry-brushed cast shadow. The palette is tight and high-chroma: saffron and marigold, a teal navy and black, one cool blue, orange blush and red-orange lips. Big masses (a coat, a scarf, a hat) are laid in with parallel dry strokes of a constant-width stick; the wax catches on the peaks of an equalised paper tooth and skips the pits, so every mass is peppered with crisp white specks pulled into streaks along the stroke (the tooth is pre-dragged along 8 directions). The stick's worn face is split into lanes, each with its own pressure, value and end, so a stroke starts blunt and full and ends in a hard comb of uneven teeth; `spill` lets strokes run out past a shape by a different distance along every stretch of its edge. Black crayon (`crayon()`: a wobbling line in overlapping pieces of different weight) is kept for the eyes, brows, a nostril and a few contour and fold marks. Faces are the paper itself with peach on the shadow side, hatched orange `blush()` patches, flat `lips()` and heavy-lidded black `eye()`s; hair is a few long tapering `hair()` strokes; knit stripes are short bold `dashes()`. Strokes use the same per-segment id map as the pastel vignette. The tooth showing through the wax and a little waxy relief at the edges of the deposit are added in `render()`

## Example notes

| 油画棒肖像 · Oil-Pastel Portrait | `lib/oilpastel.py` · `OilPastel` | `examples/oilpastel_warm_cup.py` 捧着一杯热的 · Something Warm to Hold（1600×1600 的白纸人物小像，油画棒干刷：冬天早上的露天市集，一个年轻女人把黑头发松松地挽成一个髻，双手捧着一个纸杯举到胸前，低头看着它，热气从杯口卷上来、飘过她的脸边；脸颊、鼻尖和耳朵冻得发红（两块排线的橙色腮红、一点橙红的鼻尖），平涂的橙红嘴唇，压低的厚眼皮下一对黑眼睛；藏红花黄的粗针织围巾在脖子上绕两圈、围到下巴，一头垂在胸前，上面是一段段藏青的短色条，末端一排流苏；藏青大衣用一道道长的平行干笔铺满，满是顺着笔拉长的纸纹白点，下摆一道道收成长短不一的梳齿；冷蓝的露指针织手套，一只手的四根手指绕在牛皮纸杯套前面，另一只手的拇指搭在上面，黑色塑料杯盖；没有背景，人浮在白纸上；照油画棒画家的顺序画：白纸 → 大衣和袖子 → 围巾 → 头发 → 肤色（背光一侧的桃色、脖子、耳朵、手指）→ 杯子和手套 → 条纹和罗纹 → 黑色蜡笔的点睛 → 五官 → 热气和最后几笔飞出来的头发；`--stages` 出 9 个阶段加成品） | 约 6 秒 |

## API

**油画棒肖像 `OilPastel`**：
- 思路：照画油画棒的顺序画一张白纸上的人物小像（白纸 → 大块颜色：大衣、围巾、头发 → 肤色 → 道具和手套 → 条纹 → 黑色蜡笔的点睛 → 五官 → 热气和飞出来的发丝），画到边上就停：没有背景色块、没有边框，下摆用笔触本身收成一道道干的梳齿。
  - 纸：白色冷压纸，直方图均衡过的纸纹 `T`（0–1 均匀分布），所以「蜡挂在纸纹高于 1 − 压力的地方」直接就是覆盖率；预先算好沿 8 个方向拖开的纸纹（存成 uint8，拖得比色粉长），每一笔按自己的方向取，漏掉的纸坑顺着笔拉成短的白道。空白纸上留着约 4 级的纸纹明暗（参考图 3.6–4.3 级），不是一张平的数码白。
  - 一笔：中心线在方向场里积分出来（方向按 mod π 处理），棒的宽度不变（`taper` 才让它往笔尾收窄，头发用），两侧略有摆动。几千笔一次画完：Pillow 把每一笔的每一段按序号画进 2 倍超采样的整数 id 图，numpy 查回这一段，算出沿笔位置和横向位置。棒用秃了的那一面分成几「道」：每道有自己的压力（顺着笔的深浅条纹）、自己的一点明暗（`mix` 还能让几道换成第二种颜色）和自己的终点——在最后 `dry` 那一截里一道一道断掉，所以笔尾是一把长短不一的硬梳齿，不是软的渐隐；起笔钝而饱满。蜡只落在压力够得着的纸纹上，阈值很陡（白点是脆的，不是一层软颗粒）；纸上已经有蜡的地方吃得进更多蜡（第二层盖得住第一层），但光着的纸坑仍然光着。bincount 汇回像素；一批太大就按 y 分带（每带 `band_px` 个子像素）。
  - 混色：蜡近乎不透明：新 = 旧 + 覆盖 ×（目标 − 旧），目标 =（1 − opacity）× 旧 × 颜色 / 纸色 + opacity × 颜色；`smear` 让一笔按蜡量 `F` 把底下已有的蜡带进自己的颜色一点。
  - 边：一块颜色按遮罩裁切时，遮罩的软边按中尺度噪声加纸纹取阈值（`edge`），边像拖过去的蜡棒一样断开；`spill=(dx, dy)` 让笔触朝那个方向冲出形状，每一段边冲出去的距离各不相同（一张 26 px 尺度的噪声），下摆是参差的梳齿，不是一条尺子画的线。
  - 点睛：`crayon()` 是有点毛的黑色蜡笔线：路径抖一点，切成长短不一、互相搭接的几段（手抬起来又按下去），每段粗细、压力各不相同，偶尔断开、偶尔在旁边补一笔更细的。`blush()` 是一块参差椭圆里的平行排线；`dashes()` 沿路径排一段段短而粗的色条（针织条纹、罗纹、流苏）；`smear()` 是干刷的投影或一抹天色；`wisp()` 是往上卷的一缕热气。
  - 五官：`eye()` 是黑色蜡笔的眼睛：压低的上眼皮（`lid`，往下看）和下眼皮之间的开口，开口里才看得见的大而黑的虹膜，留一小块纸白当高光，一道在外眼角加粗、挑出去的上眼皮重线，一道淡的桃色双眼皮和一道轻的下眼线；`brow()` 一笔粗的蜡笔加几根短毛；`lips()` 用短而密的笔铺出平涂的橙红嘴唇和一道深一点的唇缝；`hair()` 从一条发根线（或一块区域）出发、顺着方向场、带很大弯曲、往笔尾收尖的长笔触。
  - 收尾：`finish()` 只记参数、在 render 里加（每张阶段快照都和成品一致，要在画第一笔之前调用）：蜡下面透出来的纸纹、蜡的边缘一点左上受光的厚度（浅色的蜡最弱）、很淡的颗粒、极轻的柔化。
- 构造：`OilPastel(W, H, seed, keep_stages=True, stages_dir=None)`（总像素不超过 4096²），先 `finish()` 再 `paper(tone, tooth, drag)`。坐标是整张画布的像素；给方向场传一个数就是角度（度，0 向右、90 向下），方向场数组是弧度，也可以直接传 f(x, y) → 度（只在用到的点上求值）。
- 遮罩：`poly(pts, smooth)`、`ellipse(cx, cy, rx, ry, rot)`、`blob(cx, cy, rx, ry, rough)`、`tube(path, w0, w1)`（`w0` 可以是一串沿路径的宽度）、`rect(x0, y0, x1, y1)`、`below(xs, ys, invert)` 返回画布大小的浮点遮罩；`spot(cx, cy, rx, ry, rot, solid)` 软的场；`soften(mask, sigma)` 只在形状附近模糊。
- 方向场：`flow(角度, 扰动, 尺度)`、`field(f(x, y) → 度)`、`radial(cx, cy, offset)`、`contour(mask, sigma, offset, fallback)`、`blend(f1, f2, w)`、`rotate()`。
- 笔触：`fill(region, field, colour, length, width, density, pressure, alpha, dry, streak, smear, opacity, mix, spill, edge, passes, clip, avoid, fade)` 用平行的干笔铺满一块（`region` 是落笔概率遮罩或 (x0, y0, x1, y1)；`colour` 给颜料、一串颜料（随机取）、{颜料: 权重}、'canvas' 或 f(x, y) → (N, 3)；`pressure` 越低白点越多；`dry` 笔尾断成梳齿的那一截；`streak` 道与道之间的深浅；`avoid` 要绕开的东西；默认分 3 遍）；`lines(paths, colour, width, pressure, …)` 画给定的折线；`stroke(path, width, colour, …)` 一笔。
- 点睛：`crayon(path, width, colour, pressure, wobble, seg, gap, double)`；`blush(cx, cy, rx, ry, colour, angle, strength)`；`dashes(path, colour, spacing, length, width, angle, along)`（`angle=90` 横过路径，`along` 让色条往一边挂出去，流苏用）；`smear(region, colour, angle, length, width)`；`wisp(x, y, height, sway, colour, width)`。
- 五官：`eye(cx, cy, w, h, look, lid, side, rot, lower, lash, iris, crease)`（`side` 是外眼角朝哪边，`look` 取 -1..1）；`brow(path, width)`；`lips(cx, cy, w, h, smile, rot, side, parting)`（`side` 让唇峰偏向一边，四分之三侧脸用）；`hair(region, flow, colours, n, length, width, bend, pressure, dry, taper, roots, clip)`。
- 收尾：`finish(tooth, relief, grain, soft)`；`render()`、`composite()`、`stage(name)`、`save(path, stages_dir)`；`save('x.jpg')` 默认 quality 88、4:4:4 色度。
- 颜色用 `PAINTS` 里的名字（paper white black charcoal warmgrey grey；navy_deep navy navy_light indigo cobalt cool_deep cool cool_light mist；saffron_deep saffron marigold yellow butter orange ochre；skin_pale peach_light peach peach_deep skin_tan skin_brown skin_deep blush blush_light vermilion lip lip_dark；olive moss kraft kraft_dark rust）或 '#rrggbb'。
- 范例的场景脚本先把所有形状的遮罩算好（`plan()`），再按从前往后的遮挡算出每块「看得见的部分」（手指 > 近处的手套 > 拇指 > 杯子和杯盖 > 远处的手套 > 两只袖子 > 围巾垂下的一头 > 两圈围巾 > 脸 > 耳朵 > 脖子 > 头发 > 大衣），每一层只往自己看得见的部分上画；大衣下摆和袖子用 `spill` 冲出去，同时 `avoid` 它们前面的东西（不然会冲进手套和杯子留出来的空里）；遮罩一赋值就存成 uint8，算完遮挡就删掉后面用不到的整形状。

## Known faults to check for

**油画棒肖像**

| 问题 | 改法 |
|---|---|
| 第一版人太小；头发是一顶头盔，后面垂下一条黑飘带；脸上一层淡肤色在蜡的厚度下像石膏 | 正方形画布里画半身像，脸放大（脸的局部单位到画布的比例 0.92 → 1.25）；头发不再从耳后垂到脖子；脸不铺底色，就是纸，只在背光一侧和下巴下面放桃色；蜡的厚度按颜色深浅减弱（浅色最弱），幅度 ±7% → ±5%，模糊 1.1 → 1.5 |
| 手套像两块半透明的浅蓝玻璃，里面透出大衣的笔触，杯口也有藏青的道子 | 大衣用 `spill` 往下冲出下摆时是把遮罩整体往下平移，连手套和杯子留出来的「洞」的上沿也一起冲了进去：大衣的铺色加 `avoid`（它前面所有东西的并集） |
| 压力加到 1.0 还有两成白，第二层盖不住第一层 | 笔尾变干原来不管 `dry` 都在最后 22% 降压，改成按 `dry` 缩放（`dry=0` 就不干）；同一批里上面那笔说了算，它的软边和干尾会把下面那笔挖白，所以 `fill()` 默认分 3 遍，两侧降压 0.2 → 0.12；纸上已有蜡的地方吃蜡系数 0.3 → 0.55。同一块实测：白 23% → 6–15%（看 `dry` 和 `streak`） |
| 大衣满是雪花：白点太多、太大 | 纸纹里 9 px 尺度那层的权重 0.3 → 0.18；块身的压力 0.84 → 0.96–0.97，只在下摆另铺一层更干的（0.88、`dry` 0.42）冲出去 |
| 眼睛是两个小黑块，直勾勾地瞪着人 | 重写 `eye()`：上眼皮按 `lid` 压下来，虹膜放大到眼宽的 0.42、只画在开口里，外眼角加粗挑出；往下看靠压低的眼皮，不靠挪虹膜 |
| 眉毛像钢笔线：细、光、两头尖 | `brow()` 收尖 0.55 → 0.4，两侧降压 0.45，宽 13 → 17–19 px |
| 头发像一顶贝雷帽：前额一道横的硬边，笔触横着往右扫，左边鼓出脸外一大块 | 头发外轮廓在远侧贴着额头；方向场瞄准发髻左上方一点（不是发髻本身），前额的笔触先往上再往后；底色密度 2.4 → 1.8，再从发际线出发画 70 笔收尖的长发丝，裁到稍微放大过的头发遮罩里（轮廓参差但不炸开）；太阳穴垂一绺 |
| 手指是一排白板条加黑线，像条形码 | 每根手指是带圆头的管子，先铺一层浅桃色，下沿压一道桃色，指尖一笔深桃色，黑线只画在手指下沿；手指搭在颜色深一点的牛皮纸杯套上 |
| 手套是两个浅蓝的椭圆 | 颜色加深（cool / cool_deep 各半），近处那只改成手背到手腕的楔形，加几行浅色短色条当针脚、外侧一道黑线、袖口罗纹 |
| 两圈围巾的两头像毛刷 | 方向场原来顺着轮廓转，到两头笔触变成横的、梳齿正对着外面：每圈改用一个固定的竖向方向场（-86° / -90° 加一点扰动） |
| 下摆停在一条尺子画的横线上 | `spill` 原来冲出去的地方一样长：改成每段边各冲各的距离（26 px 尺度的噪声），袖子也冲 |
| 脸的近侧一大片桃色（侧面、脖子、耳朵连成一块），耳朵上压着一根黑线 | 侧面的桃色只留贴着轮廓的一条、密度 1.4 → 1.0，加一条桃色的下颌线；围巾近侧往上提、贴着下颌，脖子只露一小块；耳朵上那绺头发截短到耳朵上方 |
| 杯子下面两道黑色竖条像两条腿 | 下摆那层不再混黑，只用藏青和深藏青 |
| 热气是一串断开的虚线 | `wisp()` 断口的概率 0.25 → 0.1，分段 40–110 → 70–160 px，线宽 8 → 15 |
| 大衣两侧下角多出一块方角（肘部） | 袖子遮罩乘上大衣遮罩；大衣轮廓的闭合样条在下角过冲，补几个点 |
| 峰值内存 0.99 GB | 场景里画布大小的遮罩从 float16 改存 uint8，算完遮挡只留看得见的部分和几个后面要用的整形状；光栅化每带 0.9M → 0.6M 子像素：0.76 GB，成品和改之前只差 p99 6 级 |
