# Dreamy hills (柔光草丘)

`lib/dreamhills.py` · `DreamHills` · examples: `examples/dreamhills_long_walk.py`

the minimalist, dreamy hills wallpaper: a tall 1:2 picture with a clean, deep sky over half of it, giant soft hills below, and one person a few pixels tall walking on a crest for scale. Each hill is a Catmull-Rom ridge painted back to front; every pixel gets a pseudo normal that is the silhouette's outward normal on the ridge and turns toward the viewer down the face while keeping the side the swell faces, bent by a noise height field laid out along the ridge, so soft bands of light follow every hill. It is lit by a key (`key_dir`) and a sky fill, a crest rim, and a trough occlusion above every nearer ridge that takes the key away first, so troughs cool as well as darken; the light becomes a value through 1 − exp(−E), and the colour is a `warm` ramp at that value mixed toward a `cool` ramp by the sky's share — the two ramps are the luminous, surreal colour field (lavender / apricot, saffron / pink, ember / navy, grass green). Over a slightly darker base go tens of thousands of fine, tapered, bent grass blades that follow the slope (the silhouette normal on the crest, so the fringe stands against the sky, then up, plus wind and a slow swirl), each lit with its own jittered normal, cool at the root and warm at the tip; they are splatted with bilinear `np.bincount` and composited back to front in jittered chunks. The sky is a smooth multi-stop gradient with a sun glow; `cloud()` builds a cumulus from soft puffs on a dome with rounded heads, smooths and slope-limits the height field so the puffs melt together, and lights it with a warm key and cool crevices; at night `stars()`, `milky_way()` and `comet()`. Plus small far trees, a band of tall backlit grass with five-petal wildflowers along the bottom, a walker drawn at 8x with a rim light, a shadow and an optional glowing lantern, bloom and a fine film grain that also dithers the sky

## Example notes

| 柔光草丘 · Dreamy Hills | `lib/dreamhills.py` · `DreamHills` | `examples/dreamhills_long_walk.py` 走过草丘 · The Long Walk（1200×2400 的 1:2 手机壁纸，同一个脚本三个时辰：`--preset dawn` 破晓（默认）——薰衣草紫和杏色：低低的太阳在右边远山后面，照到的坡都是暖的杏色，其余的草被天光照成丁香紫，谷里偏冷；天占上半幅，从深蓝渐变到地平线上的桃粉，太阳那边一团暖光，一团柔软团块堆出来的积云向阳一面泛杏色，低处一团小云，最远的山脊上一排小树；中间最大的那座山顶上一个穿蓝衣服的人往右走（34 像素高），底边一条深紫的高草带，开着白色和蓝色的小花；`--preset night` 星夜——深蓝夜空里满天星、一条斜穿画面的银河、一颗彗星，焦橙色的山被画外左边的光照亮、另一侧沉进藏青的阴影，每道山脊上方的谷里泛冷蓝；最高的山顶上一个穿白衣服、提着一盏发光小灯的人；`--preset noon` 正午——藏红花黄的山丘、淡蓝的天和地平线上的一排积云，人从一道山肩上走下来，底下一条开满蓝色矢车菊的深色草带；`--layout wide` 把同一幅画排成 1920×1080（动图和视频用）；`--stages` 出空白画布、天空、云或星空、每一座山（小人和他那座山一起）共 7–8 个阶段加成品） | 约 6 秒 |

## API

**柔光草丘 `DreamHills`**：
- 思路：照 Midjourney 上那类「极简梦幻草丘壁纸」的做法：一张 1:2 竖幅，天占一大半，下面几座巨大的山从远到近一座座铺（远的短草、加雾，近的长草），每座山先铺一层发光的色场，再盖几万根顺坡的草叶笔触；山脊上放一个很小的人，最后是底边的高草带和野花、泛光和胶片颗粒。
  - 山：`ridge(pts)` 是一条过几个控制点的 Catmull-Rom 山脊，按列采样（`.y`、坡度 `.dy`、`.at(x)`）；`hill(ridge, front=[更近的山脊])` 从后往前画，靠 `front` 知道自己在哪里被挡住（挡住的地方不画、不长草）、谷在哪里。
  - 光：每个像素一个伪法线——山脊上是轮廓的外法线（在画面内），往下沿 1 − exp(−d / `foot`) 转向观者，同时保留这座山朝哪一边（用在坡面上平滑过的山脊斜率，圆丘的左半边一路朝左）；`swell` 再用一张按 (x, 到山脊的距离) 铺的噪声高度场把法线掰弯，等高线和山脊平行，就是顺着每座山走的柔和明暗带。两盏光：主光 `key_dir`（x 右、y 上、z 朝观者，z 为负是逆光）加包裹的漫反射，天光随法线朝上而增强；坡顶向光一侧一道边缘光；每道更近的山脊上方是谷底遮挡，先挡主光（ao²）、天光少挡，所以谷里不只变暗、还变冷。光照总量经 1 − exp(−E × `expo`) 成为明度，颜色取调色板 `warm` 色带在这个明度上的颜色，再按天光所占的比例（smoothstep，夜里收得很窄）混向 `cool` 色带——这两条色带就是发光的超现实色场：薰衣草 / 杏色、藏红花 / 粉、焦橙 / 藏青。
  - 草毛：先铺一层比草暗一点的底色（上边缘从山脊往下缩一点），再盖笔触：方向在山脊上是轮廓法线（毛边立在天空前），往下转向竖直，加风向和慢慢转的涡旋；每根草用自己的法线打光（表面法线按调色板的 `jitter` 抖一下，所以同一片草暖冷相间），根部主光被挡一半（暗、冷），尖端往主光那边偏一点。笔触不是用 Pillow 一根根画的，是「撒点」：沿每根草（宽于 1 px 时也横着）取样点，双线性权重，`np.bincount` 累加成覆盖率和颜色和；按根部的 y 排序（再抖动约一根草长，不然分块会成横条纹），一块块从山后往山前合成，近处的草压在远处的上面。
  - 天：`sky()` 多段竖直渐变（线性光里混，轻微游走）加可选的太阳光晕；`cloud()` 积云：团块排在一个穹顶的正面，穹顶高度沿 x 起伏成一两个圆头，底部一排重叠的大团块撑起整体，大的在下、小的在上，再从上半部冒出小团块（只在贴着主体的地方，不会悬空）；每个像素取最高的那个球，高度场轻微模糊并限制斜率（团块互相融开，前后遮挡处是软的而不是一道深折痕），主光包裹漫反射、缝隙变暗、下半部偏冷；覆盖率取每个团块自己软边圆盘的并集，底部切平。`stars()` 幂律亮度的星，最亮几颗有四芒星芒；`milky_way()` 一条弯的云状光带，中间更亮、带一道暗裂和星尘；`comet()` 带星芒的亮头加一条变宽、由细颗粒条纹组成的尾巴。
  - 收尾：`finish()` 只记参数、在 render 里加（每张阶段快照都和成品一致，要在画第一笔之前调用）：极轻的柔化、最亮处的泛光、按亮度加权的细胶片颗粒和一点彩色颗粒（顺便给天空抖动，渐变不会出色带）。
- 构造：`DreamHills(W, H, seed, palette='lilac', keep_stages=True, stages_dir=None)`，`palette` 取 'meadow' 'lilac' 'saffron' 'ember' 或照 `PALETTES` 格式的 dict（天空色标、`key_dir`、`warm` / `cool` 两条色带、边缘光、雾、云的亮暗色、前景草、花、小人衣服、各项权重）；先 `finish()` 再画。坐标是画面像素，y 向下；`k` = min(W, H) / 1000。画布一开始是暖灰的空白（动图的第一帧）。
- 天：`sky(stops, sun_xy, glow, glow_r, glow_strength, wander)`；`cloud(cx, base, w, h, seed, n, detail, light, lit, shade, warm, warm_k, alpha, wisp, flat, towers)`（`base` 是平的云底，`h` 是底上的高度，`light` 是光的方向，`warm` 给向阳面上暖色）；`stars(n, y0, y1, x0, x1, size, bright, spikes, colour, fade, seed)`（`fade=(y_a, y_b)` 往地平线变稀）；`sparkle(x, y, size, colour, strength, angle)`；`milky_way(p0, p1, width, bend, strength, colour, warm, rift, stars, seed)`；`comet(x, y, angle, length, width, colour, head, strength, spread, seed)`（角度 0° 向右、90° 向下，是尾巴的方向）。
- 山：`ridge(pts)` 返回 `Ridge`；`hill(ridge, front, foot, blade, density, warm, cool, haze, swell, swell_scale, rim, rim_w, trough, trough_w, wind, flow, lean, seed, jitter, tip, root, base_dark, fur)`——`blade` 草长（px，远山 3–6、近山 10–18），`foot` 法线转向观者的距离，`swell` / `swell_scale=(沿山脊, 往下)` 明暗带，`rim` 坡顶边缘光，`trough` 谷底遮挡，`wind` 草往哪边倒（度），`flow` 涡旋，`lean` 坡顶毛边跟轮廓法线的程度，`warm` / `cool` 可单独给这座山换色带。
- 其他：`trees(ridge, xs, h, colour, light, haze, kind, seed)`（远山上的小树，'round' / 'tall'）；`foreground(top, bottom, density, blade, colour, tip, flowers, flower_colours, flower_size, wind, blur_px, seed, curve)`（底边的高草带：根暗、尖逆光，越高越亮，花开在最高的草尖上，整条带轻微虚焦）；`walker(x, y, h, facing, shirt, trousers, skin, hair, stride, rim, shadow, grass, bag, lamp, lamp_glow)`（脚在 (x, y)、高 h px，8 倍超采样画头、头发、衣服、迈步的腿、摆动的手臂再缩小，向光一侧一道边缘光，草上一片软影子，`grass=颜色` 在脚前补几根草，`lamp=颜色` 手里提一盏发光的小灯、照暖周围的草）。
- 输出：`render()`、`composite()`、`stage(name)`、`save(path, stages_dir)`；`save('x.jpg')` 默认 quality 92、4:4:4 色度。
- 颜色用 `PAINTS` 里的名字（天：navy night midnight cobalt azure sky sky_pale cornflower lavender lilac mist peach_sky apricot_sky rose_sky；地：grass grass_deep moss cream peach apricot saffron marigold ember rust violet indigo plum；光：white warm_white gold pink_light ice；人和花：shirt_blue shirt_red shirt_white shirt_yellow trousers skin hair cornflower_blue flower_white flower_coral flower_yellow）或 '#rrggbb'。
- 走过草丘把三个时辰 × 两种版式收在 `SCENES` 里（天空色标、云或夜空、从远到近的山脊控制点和每座山的参数、远处小树、小人在哪座山上、前景草带），同一个 `scene()` 画竖版壁纸（`--layout page`，1200×2400）或 16:9（`--layout wide`，1920×1080）。

## Known faults to check for

**柔光草丘**

| 问题 | 改法 |
|---|---|
| 草毛满是一道道横条纹 | 笔触按根部 y 排序后分块合成，每块的草尖连成一条亮线；排序键加 ±1.2 根草长的抖动，分块不再是笔直的行 |
| 暖的主光和冷的天光在 RGB 里直接相加，整座山成了一片发灰的藕粉色 | 改成两条色带：光照只算明度，颜色取 `warm` 色带，再按天光的占比混向 `cool` 色带 |
| 曝光太高，明度全挤在色带顶端，山丘白得发虚 | `expo` 1.45 → 0.62（薰衣草）/ 0.6（焦橙）；明度大多落在 0.3–0.75 |
| 大山的整片坡面一个颜色，看不出朝哪边 | 法线的侧向分量原来往下一个 `foot` 就消失了；改成保留坡面平滑后的山脊斜率，圆丘的左半边一路朝左 |
| 明暗带的高度场按整数距离取值，山坡上一道道竖着的细纹 | 在距离方向上线性插值 |
| 谷底只是变暗，仍是同一种橙色，看不出山和山之间隔着空气 | 谷底遮挡先挡主光（ao²）、天光只挡一次，谷里变冷（夜里泛藏青，破晓泛丁香紫） |
| 夜里阴影那一侧撒满橙色的草，明暗分界糊成一片 | 每根草的法线抖动太大，又碰上收得很窄的暖冷分界；`jitter` 改成按调色板给（薰衣草 0.24，焦橙 0.07），草尖往主光偏 0.3 → 0.1 |
| 夜里的山像白天：所有正面一样亮 | 主光从正面改成从侧后方掠过（−0.85, 0.38, −0.05），朝左的坡亮、正面和右边沉进藏青 |
| 积云是一排球摞起来的棉花团，中间几道竖缝 | 团块排在一个有一两个圆头的穹顶正面，底部一排重叠的大团块撑住，上半部冒小团块；用模糊过的高度场算法线 |
| 积云上一道道深色细折痕 | 前面团块自己的软边让天空从它边上透出来；覆盖率改成所有团块软边圆盘的并集，高度场斜率限制在 2.2 |
| 小云上方飘着几个离开主体的小球 | 小团块只放在贴着主体的地方（离最近的大团块边缘不超过 0.2 个自身半径） |
| 提灯的人周围有一个方形的亮框 | 光晕在补丁边缘前用 smoothstep 收到 0 |
| 夜空几乎看不到星星 | 星的亮度低了约 10 倍（0.06 → 0.5），银河星尘 0.02 → 0.28 |
| 前景的草又细又透，像一把稻草，花只是几个色点 | 草宽 2.6–6 px × k、不透明度增益 1.6，颜色只在草尖那一段变亮（`tpow` 2.2），越高的草越亮；花 13 px × k、开在最高的草尖上 |
| 正午远处一大片加了蓝雾的山，成了灰粉色 | 藏红花的雾改成暖白，中间补一座中景山 |
| 小人迈步太小，看起来是站着 | `stride` 0.5 → 0.9 |
