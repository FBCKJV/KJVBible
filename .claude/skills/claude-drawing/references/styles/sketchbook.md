# Sketchbook doodle (手账线描)

`lib/sketchbook.py` · `Sketchbook` · examples: `examples/sketchbook_kite_day.py`, `examples/sketchbook_reading_hour.py`

a page from an illustrator's sketchbook: warm off-white paper with a faint blush, mostly left empty, one small character and two or three sparse props floating on it — no ground, no background. The drawing is hair-thin dark ink: every line is smoothed, pushed sideways by a slow hand wobble and a tiny tremor, tapers in where the nib lands and out in a long flick, drifts in width and ink flow, and now and then lifts for a few px; `contour()` draws a closed shape as one to three strokes that leave a gap or run past each other at the joins. Lines are cut into runs of constant width and darkness, drawn by Pillow into a 4× supersampled layer and multiplied in (ink is transparent). Hair is a `hair()` lock: many separate strands interpolated between guide curves, waving in phase with their neighbours and thinning to long tips, paper showing between them. Faces are tiny: `eye_closed()` arcs with a few lashes or `eye_dot()`s, a one-stroke nose, a small red `mouth()`, two round `blush()` dots. Clothes are filled with `stripes()`: loose bands of colour pencil and marker laid along stroke coordinates (long streaks, an elongated grain, pigment catching the tooth or lying flat), each band with its own colour, width, tilt and grain, two independently wandering edges and ends that overrun the ink line or stop short of it; bands follow an angle, bow into a smile or wrap round a sleeve's centre-line, and colours multiply (red over yellow turns orange). Props are thin coloured lines: `leaf()` with herringbone vein hatching (or veins left white in the fill), `flower()`, multi-line `tree()`s, a `steam()` curl, `ticks()` for fur and grass, a tiny `squiggle()` (never fake writing)

## Example notes

| 手账线描 · Sketchbook Doodle | `lib/sketchbook.py` · `Sketchbook` | `examples/sketchbook_reading_hour.py` 读书的午后 · The Reading Hour（1600×1600 的速写本一页，大片暖米白纸空着，画都在下半部：一个女孩坐在小木凳上读书，双手把书举在胸前，低着头、闭着眼，读得入了神；中分的黑色长发一根根垂过肩膀，一侧别着一朵橙色小雏菊发夹；彩虹条纹毛衣（红、黄、青绿、橙、品红、蓝，条与条之间留着纸白，袖子上的条纹绕着胳膊转，有的冲出墨线、有的够不到），红色罗纹领口、芥末黄袖口；书是青绿色封面，上面画着一个小太阳，手指搭在封面边上，书拿得有点歪；蓝色百褶裙，白袜子、红鞋，一只脚垂得高一点、两只脚尖朝里；她的灰色虎斑猫在旁边地上团成一团睡着，旁边一杯冒热气的马克杯，热气一直卷到空白的纸上；另一边一盆植物伸出几片叶子（一片只用墨线画出人字形叶脉、一片蓝色的叶脉留白）和一个红花苞；右上方飘下一片黄叶；不画地面和背景；照速写本插画的顺序：空纸 → 细墨线线稿（脸、脖子、毛衣和袖子、书和手指、裙子、腿、鞋、后面的凳子）→ 一根根的头发 → 彩铅 / 马克笔的条纹 → 其他颜色（裙子、领口袖口、书皮、鞋、凳子）→ 猫 → 植物 → 马克杯和热气 → 脸（闭眼、鼻子、腮红、小嘴）→ 飘落的叶子和一个小涂鸦；`--stages` 出 9 个阶段加成品）；`examples/sketchbook_kite_day.py` 放风筝 · Kite Day（1920×1080 的宽页，给讲解片用：一个穿条纹上衣、芥末黄短裤的小男孩站在空白页的左边，一只胳膊举着线轴，仰着头冲他的风筝笑；风筝飞在右上方，是红、黄、青绿、蓝四块的菱形，拖着一条挂着小蝴蝶结的长尾巴，一根发丝细的风筝线横穿整页；他身后两棵红线和绿线画的细树（绿的那棵点着粉色花苞），右边远处一棵小黄树，几丛草，两片叶子被风吹着走，两道轻轻的风；`--stages` 出 8 个阶段加成品） | 约 2.4 秒 / 约 1.4 秒 |

## API

**手账线描 `Sketchbook`**：
- 思路：照画速写本小画的顺序画（空纸 → 细墨线线稿 → 一根根的头发 → 彩铅 / 马克笔的条纹 → 其他颜色 → 道具 → 脸 → 飘着的小东西），画只占纸的一小块，其余都空着：不画地面、不画背景、不加边框。
  - 纸：暖米白、带一点粉（`#f2e9e1`），直方图均衡过的细纸纹 `T`（彩铅挂在纸纹上，墨线在最深的纸坑里断一点），极淡的大尺度斑驳和零星几根纤维；空白纸角上的明暗起伏约 1.9 级（参考图 0.1–3.0 级），纸色均值 (242, 233, 225)，落在参考图的范围里。
  - 墨线：路径先过样条、按 1 px 重采样，再沿法向推一个慢的手抖（`wobble` px，`wscale` 是它的长度）加一点快的颤（`tremor`）；起笔有一小段从细到粗（`taper[0]`），收笔一长段挑出细尖（`taper[1]`），中间粗细 ±12 % 慢慢变，墨色深浅也慢慢变（`flow`）；`gaps` 让笔偶尔抬起来、断开几 px。很多根线一次画：按颜色分组，每根线切成粗细和深浅都不变的几段，Pillow 在 4 倍超采样的图层里一段一段画（`joint='curve'`），box 缩回原尺寸，在最深的纸坑里断一点（`grain`），再正片叠底进画面——墨是透明的，底下的颜色还在，压在颜色上的线照样黑。`clip` / `avoid` 让线只画在某块里、或绕开前面的东西（`grow()` 把前面东西的遮罩扩几 px，线就停在它前面一点）。`contour()` 把一个闭合轮廓画成一到三笔，接口要么留一个小缺口、要么两笔搭过头，不是一个严丝合缝的矢量圈。
  - 彩铅 / 马克笔：给一块覆盖率目标（一条色带、一个形状），沿笔的方向建 (u, s) 坐标，查一张可平铺的噪声纹理：沿笔拉得很长的道子（每一道自己的压力）加一层顺笔拉长的细颗粒；颜料挂在纸纹凸起上（`grain` 高：彩铅，留白点）或者平平地铺着（`grain` 低：马克笔，只有道子）；`hatch` 叠一层看得见的平行排线（每 `spacing` px 一道）。颜色正片叠底，所以红压黄会变橙，和真的彩铅一样。
  - 条纹：`stripes()` 沿坐标 `s` 排一条条色带——`across` 给角度（90 = 横条从上往下排），`bend` 把条纹弯成微笑（+）或皱眉（−），`path` 给一条中心线（袖子：条纹绕着胳膊转，s 是投影到中心线上的弧长）；每条带取下一个颜色（`order='cycle'` 或 `'random'`）、`band` 里的宽度（或 `widths` 列表）、`gap` 里的纸白间隔、自己的一点倾斜（`tilt`）、自己的颗粒和压力；上下两条边各自按一条噪声游移（`rough` px）；两头在衣服遮罩的模糊版上按自己的阈值重新取边，所以每条都冲出墨线一点或够不到一点（约 `overrun` px），整层还可以 `shift` 几 px（套色错位）。
  - 道具：`leaf()` 一片叶子：墨线或彩色线的轮廓（叶尖留个小缺口）、主脉、一对对斜向叶尖的侧脉（人字形排线），可选错开一点的彩铅填色，或者在填色里把叶脉留白（`vein='white'`）；`flower()` 一朵小花：'rose' 涂鸦式的螺旋加两片松的花瓣，'daisy' 一圈花瓣圈加一个黄点，'tulip' 彩铅填的三尖杯形，可带茎和小叶；`tree()` 一棵细线树：几根大致平行、各自抖动的线组成树干，往上分出枝和小杈，枝头一个小分叉，可点几颗花苞；`steam()` 一缕热气：懒洋洋的 S 形往上，顶上卷一个松的圈（`curl` 是圈数），`strands` 大于 1 时再加几缕更淡、更短、不卷的；`ticks()` 在一块里撒短毛刺（猫毛、草）；`squiggle()` 空白纸上的小涂鸦：螺旋、四芒小星或一个小圈——不写假字。
  - 五官：`eye_closed()` 一道往下弯的弧（闭着的眼）加外眼角几根往下往外的睫毛；`eye_dot()` 一个小黑点；`mouth()` 马克笔涂的小红嘴（上唇两个小峰、下唇圆一点、中间一道深一点的线）；`blush()` 一颗圆粉腮红：边缘清楚但不硬，细颗粒，边上深一点（`rim`）；`hair()` 一绺头发：在两条或多条导线（从发根到发梢，按横过这一绺的顺序）之间插出 n 根细线，每根从发根附近出发（`start`），在自己的长度处结束（`length`），按 `wave`（振幅 px，周期 px）起伏——相邻的线相位差不多（`cohere` 是横过这一绺相位转几圈），所以一起起伏、不乱成一团——起伏从发根（`wave_root`）到发梢慢慢变大，发梢一长段收尖；`stray` 是飞出去的几根。
  - 收尾：`finish()` 只记参数、在 render 里加（每张阶段快照都和成品一致，要在画第一笔之前调用）：极淡的纸面颗粒和极轻的柔化。
- 构造：`Sketchbook(W, H, seed, keep_stages=True, stages_dir=None)`（总像素不超过 4096²），先 `finish()` 再 `paper(tone, tooth, mottle, fibres)`。坐标是整张画布的像素，角度用度（0 向右、90 向下）。
- 遮罩：`poly(pts, smooth)`、`ellipse(cx, cy, rx, ry, rot)`、`blob(cx, cy, rx, ry, rough)`、`tube(path, w0, w1)`（`w0` 可以是一串沿路径的宽度）返回画布大小的浮点遮罩；`tube_pts()`、`ellipse_pts()`、`closed_pts()` 返回轮廓点（拿去给 `ink()` / `contour()` 描线）；`soften(mask, sigma)`、`grow(mask, px)`。
- 线：`ink(path, width, colour, alpha, wobble, wscale, tremor, taper, wvar, flow, grain, gaps, smooth, closed, clip, avoid)`；`inks(paths, …)` 一次画很多根（`width` / `alpha` 可以是 (lo, hi) 或每根一个的列表，`colour` 可以是每根一个的名字列表或随机取的一组）；`contour(pts, pieces, gap, overlap, p_gap, smooth, closed, …)`。
- 上色：`stripes(mask, colours, across, path, bend, band, gap, tilt, rough, overrun, grain, streak, pressure, shift, start, order, widths, clip, avoid)` 返回各条带的 (s0, s1, 颜色)；`tint(mask, colour, angle, strength, grain, streak, pressure, hatch, spacing, overrun, shift, edge, clip, avoid)`；`blush(cx, cy, r, colour, strength, ry, grain, rim)`；`dots(pts, r, colour, strength)`。
- 五官：`eye_closed(cx, cy, w, sag, lashes, side, rot, width)`（`side` 是外眼角朝哪边）；`eye_dot(cx, cy, r)`；`mouth(cx, cy, w, h, colour, rot, smile)`；`hair(guides, n, width, colour, wave, wave_root, length, start, spread, stray, alpha, taper, jitter, cohere, clip, avoid)`。
- 道具：`leaf(base, tip, width, fill, line, veins, vein, vein_colour, bend, asym, stem, lw, fill_shift, strength, grain, hatch, rib)` 返回叶子的遮罩；`flower(x, y, r, colour, kind, stem, stem_colour, leaves, lw)`；`tree(x, y, height, colour, lines, branches, lean, spread, width, trunk, blossoms, n_blossom)`；`steam(x, y, height, colour, sway, curl, width, alpha, strands, lean)`；`ticks(mask, n, length, angle, spread, width, colour, alpha)`；`squiggle(x, y, size, colour, kind)`。
- 收尾：`finish(grain, soft)`；`render()`、`composite()`、`stage(name)`、`save(path, stages_dir)`；`save('x.jpg')` 默认 quality 88、4:4:4 色度。
- 颜色用 `PAINTS` 里的名字（paper paper_light white；ink ink_soft sepia graphite grey forest_ink；red scarlet vermilion coral orange yellow gold mustard teal turquoise aqua blue cobalt navy sky magenta pink rose violet；cheek blush lip；leaf olive sage moss forest terracotta ochre tan wood cream ginger stone）或 '#rrggbb'。
- 范例的场景脚本先把所有形状的遮罩算好（`plan()`，存成 uint8），描每一层的线时把它前面所有东西的遮罩 `grow()` 一点传给 `avoid`（书和手指 > 袖子 > 头发 > 脸 > 脖子 > 毛衣 > 裙子 > 腿和鞋 > 凳子），上色时也 `avoid` 前面的东西；头发只绕开「看得见的脸」（脸的椭圆减去发际线以上），所以额头上方被头发盖住；浅色要放在深色上时（黑发里的小雏菊发夹、青绿书皮上的黄太阳）先在深色里把位置留出来，因为颜色是正片叠底，叠上去只会更暗。

## Known faults to check for

**手账线描**

| 问题 | 改法 |
|---|---|
| 头发从中缝往两边分，头顶却是一块光秃秃的圆额头，两绺头发像两只角 | 中缝落在额头上的那一点往下挪（y 527 → 548），发际线从这里斜着扫过额头到太阳穴，像两片窗帘；头发只绕开「看得见的脸」（脸的椭圆减去发际线以上），不再绕开整张脸 |
| 头发一卷一卷像烫过：振幅 4.2 px、周期 64 px，横过一绺相位转 2.5 圈 | 周期 110 px、振幅 5 px，`wave_root` 0（头顶上是直的，越往下越弯），`cohere` 0.6；每侧 34 根 |
| 手指是一排白色大爪子（每只手 4 根，18–23 px 长、13 px 粗） | 每只手 3 根，13–15 px 长、约 9 px 粗，随书一起歪 |
| 青绿书皮上的黄太阳变成了绿色；黑发里的黄色小花发夹看不见 | 颜色是正片叠底，浅色压在深色上只会更暗：先在书皮的填色和头发里留出那一块（`avoid=`），再画太阳和发夹 |
| 凳子中间那条后腿从她两条腿之间露出来，像她长了第三条腿 | 去掉，凳子只画前面两条腿和一根横档 |
| 袖子用 `tube_pts()` 的闭合轮廓描线，起头那一端在肩上横着画了一道 | 袖子的轮廓画成一根不闭合的线（两条边加袖口），起头藏在肩里 |
| 叶子的侧脉从叶子里戳出去、射到很远 | 侧脉终点写成「叶缘点 × w + 主脉点 × 0.1」，权重加起来不是 1，点被拉向原点：改成 w 和 1 − w |
| 整个人左右完全对称（两只袖子、两条腿、两只鞋互为镜像），像一个矢量图标 | 一条腿垂得高一点、往外一点，两只脚尖朝里；书歪 −4°；右胳膊单独给坐标，不镜像 |
| 两缕热气都在顶上卷一个小圈，像两根弹簧 | 只有第一缕卷，卷的半径跟着高度走（至少高度的 9 %），其余几缕更淡、更短、不卷 |
| 腮红像一团抹开的淡粉（强度 0.72、边缘模糊 0.9 px） | 强度 0.95、边缘模糊 0.7 px：一颗边缘清楚的圆粉点 |
| 放风筝的男孩：几绺头发各画各的，头顶露缝，像一顶假发；红嘴唇在男孩脸上像口红 | 一次 `hair()` 用六条导线从后颈一路扇到刘海，相邻导线之间都有头发（两边分开的地方自然翘起一撮）；嘴改成一道上弯的线加线下一点红 |
| 正方形整页缩到动图的 405 px（0.25 倍），发丝细的墨线淡得几乎看不见 | 动图先裁出画周围 1100×1100 的一块再缩（0.37 倍），见第四节 |
