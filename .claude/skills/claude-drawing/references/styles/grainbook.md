# Grainy picture book (颗粒童书)

`lib/grainbook.py` · `GrainBook` · examples: `examples/grainbook_duck_pond.py`, `examples/grainbook_snow_walk.py`

the sweet, grainy mid-century children's-book look: a full-bleed page — no margin, no vignette — in a small, saturated palette (cobalt and ultramarine skies or a dusty-blue ground, vermilion and tomato red, orange, pine green, cream, peach snow, black hair). Everything is one big flat shape laid with a dry, chalky brush: `fill()` thresholds the shape's softened mask against a streak texture (made once per 7.5° of stroke direction and read at a random offset), the paper tooth and a mid-scale noise, so every edge frays into a crumbly fringe along the stroke and is a shade darker there; a pressure that falls off toward the edge skips the tooth, so the cream underlayer shows through in specks; the colour drifts lighter and darker along faint dry streaks over a sandy grain. No outlines — shapes meet colour to colour, with a few dark crayon accents (window bars, a lead, a smile). Skies are painted in steps by `bands()`, each colour dry-brushed up into the one above (`blend`), never a digital gradient; light is a lighter dry scumble, shadows are flat multiplied shapes. Sweet faces from parts — big round black-and-white eyes or dot eyes, coral cheeks, a button or triangle nose, a tiny mouth — and `child()` standing, walking or sitting on an edge, with bob, long, short or bun hair and a knitted hat; props for a red cottage with lit windows, feathery pines, small far firs, round trees, shrubs, a cup, a parcel, a paper bag, reeds, a lamp, a dog and ducks; snow, stars, a crescent moon, chimney smoke, ripples, footprints

## Example notes

| 颗粒童书 · Grainy Picture Book | `lib/grainbook.py` · `GrainBook` | `examples/grainbook_snow_walk.py` 雪夜遛狗 · The Evening Walk（1600×2000 的满幅童书竖页：下雪的晚上，天从顶上的深藏青一级一级亮到山边的亮钴蓝，层与层之间干笔交错，一弯奶油色的月牙，雪点飘着；坡上一座朱红小屋，屋顶积着桃粉色的雪，窗里亮着黄灯、窗格是两道棕色蜡笔，烟囱冒出三团粉笔似的淡烟，小屋两边和画面两侧是羽状的野松，远处山脊上一排小冷杉；前面桃粉色的雪地上，一个戴芥末黄毛线帽、围红围巾、穿亮蓝外套的小孩牵着一只姜黄色的小狗往家走，红牵绳垂成一道弧，身后一串脚印，脚下一块平的淡紫投影，两个下角是几丛松枝；每块颜色都是干的颗粒笔刷铺出来的，碎边、细沙颗粒、顺笔的干条纹，没有描线；`--layout wide` 把同一页排成 1920×1080（动图用），`--stages` 出空页、天、山脊、小屋和松树、雪地、小孩、小狗、牵绳 8 个阶段加成品）；`examples/grainbook_duck_pond.py` 喂鸭子 · Feeding the Ducks（1920×1080 的黄昏跨页：天从钴蓝经过一道浅色转成杏色和橙色，番茄红的太阳落到对岸的深色树后面，在水面上碎成一道道橙色的短笔；左边一条木码头伸进灰蓝的池塘，一个黑长发、黑白大圆眼、圆腮红的小女孩坐在码头尽头，两条腿悬在水上，身边一个牛皮纸袋，手一扬撒出一串面包屑；三只鸭子朝她游过来，身后荡开几道涟漪；右下角睡莲叶和芦苇，天上两只归鸟） | 约 10 秒 / 5 秒 |

## API

**颗粒童书 `GrainBook`**：
- 思路：照 Midjourney 上那类「甜美童书插画」的做法：满幅的一页，先铺一层奶油色的底，再从后往前一大块一大块地铺颜色（天 → 远山 → 小屋和树 → 雪地 → 人物 → 动物 → 点睛线 → 飘雪），每块颜色都是一次「干的粉笔颗粒笔刷」填色；没有描线，形状和形状色块相接，只有几笔深色蜡笔点睛；亮面是一侧更浅的干笔擦扫，投影是压在上面的一块平的深色。
  - 纹理：每页一次算好共用的纹理——纸齿 `T`（直方图近似均衡、uint8）、颗粒 `G`（像素噪声加约 1 px 成团的一层）、边缘游走的中尺度噪声、大斑驳、斑点图；笔触方向的条纹纹理按 7.5° 一档、用到才生成并缓存：在格子很细长的随机网格上（约 26 × 3.6、11 × 1.6、80 × 13 px × k）双三次放大，每格变成一道条纹，三层叠加后转到笔触角度，存成比画面大的 uint8 方块，每次填色从随机偏移处读，所以同一个角度的两块颜色条纹不重样。
  - 形状：`Region` 是包围盒大小的浮点遮罩加偏移（小形状只占小数组），Pillow 2 倍超采样填多边形再平均回来；`|` 并、`&` 交、`-` 挖掉。
  - 填色 `fill()`：在加了边的包围盒里，遮罩轻轻模糊后对「条纹 + 纸齿 + 中尺度噪声」取阈值，边缘碎成顺着笔触的毛边（笔头笔尾出须、顺笔的边起伏），碎边那一圈颜色深一点（`rim`）；压力从里往边上掉（`dry`，`dry_px` 是范围），和纸齿 / 条纹的混合（`skip` 是条纹的比重）比，颜色在里面零星跳过、在边上变薄，露出底下那层；颜色本身在亮条纹上偏向浅一点的 `hi`、暗条纹上偏向深一点的 `lo`（`streak`），再加细颗粒和大斑驳。不透明：新 = 旧 + A ×（颜色 − 旧）；`mode='multiply'` 是压在上面的投影，`'screen'` 是光。
  - 天和地：`bands()` 一级一级分层上色，层边是起伏的干笔毛边，每一层的颜色再往上干扫一段（`blend`），所以是画出来的分层、不是数码渐变；`mottle()` 一片片松散的第二种颜色；`scumble()` 低压力、顺着条纹跳的干笔擦扫（亮面、屋顶的雪、雪地上的浅色）；`shadow()` 一块平的正片叠底投影；`glow()` 两级干边的滤色光圈。
  - 线：`brush()` 一笔两头收尖的干笔（沿自己的方向填）；`crayon()` 深色蜡笔点睛：路径微抖、粗细起伏、被纸齿打断；`dots()` 毛茸茸的颗粒小点（雪、星、面包屑）。
  - 收尾：`finish()` 只记参数、在 render 里加（每张阶段快照都和成品一致，要在画第一笔之前调用）：整页细颗粒、稀疏的深浅斑点（深色上多亮点、浅色上多暗点）、极轻的柔化。
- 构造：`GrainBook(W, H, seed, keep_stages=True, stages_dir=None)`，先 `finish()` 再 `paper(tone)`。坐标是画面像素，角度 0° 向右、90° 向下；`k` = min(W, H) / 1000，缩放默认宽度和纹理尺度。
- 形状：`poly(pts, smooth)`、`ellipse(cx, cy, rx, ry, rot)`、`blob(cx, cy, rx, ry, rough, rot, seed)`、`rect(x0, y0, x1, y1)`、`tube(path, w0, w1, taper)`、`below(xs, ys)` / `above(xs, ys)`（曲线以下 / 以上）、`full()`，都返回 `Region`；`wavy(x0, x1, y, amp, period, seed, slope)` 给一条起伏的地平线 `(xs, ys)`。
- 上色：`fill(region, colour, angle, streak, grain, mottle, pressure, dry, edge, soft, hi, lo, alpha, clip, avoid, mode, seed, dry_px, rim, skip)`；`scumble(region, colour, angle, cover)`；`shadow(region, colour, depth, angle)`；`glow(region, colour, strength)`；`bands(region, colours, ys, angle, wave, period, blend)`；`mottle(region, colour, scale, cover, angle)`；`brush(path, width, colour, taper)`；`crayon(path, width, colour, pressure, taper, wobble)`；`dots(pts, r, colour)`。
- 脸：`face(cx, cy, r, turn, eyes, look, skin, cheeks, mouth, nose, brows, ears, eye_size)` 返回头、下巴、眼、鼻、嘴的位置（`eyes` 取 'big' 'dot' 'closed'）；`eye_big(cx, cy, w, h, look, highlight, lid)`、`eye_dot(cx, cy, r)`、`cheek(cx, cy, r)`、`nose(cx, cy, size, kind)`（'button' 'tri' 'line' 'dot'）、`mouth(cx, cy, w, kind)`（'smile' 'lips' 'o' 'open'）、`brow(cx, cy, w, tilt)`；`hair(cx, cy, r, style, colour, turn, layer, length)`（'bob' 'long' 'short' 'bun'，`layer` 先 'back' 后 'front'）；`beanie(cx, cy, r, colour, band, pompom, turn)`。
- 人：`limb(path, w0, w1, colour)`、`mitten(x, y, r, colour, angle, thumb)`、`boot(x, y, w, colour, facing)`；`child(x, y, h, facing, pose, outfit, hooks, **joints)` 画一个约 h 高的小孩（`pose` 取 'stand' 'walk'，原点在两脚之间的地面；'sit' 原点在臀下的座沿，腿悬着），`outfit` 给 coat sleeve legs boots hair hair_style hair_len hat hat_band scarf mittens skin eyes eye_size mouth nose turn look collar buttons brows，`hooks` 在 'behind' 'hand_far' 'before_head' 'hand_near' 'end' 插东西，关节可以按 h 为单位改，返回关节（含 `face` 的各点）。
- 道具：`house(x, y, w, h, wall, side, roof, snow, depth, window, door, chimney)`（返回屋脊、烟囱口、窗）、`pine(x, y, h, w, colour, light, snow, lean)`、`fir_far(x, y, h, w, colour)`、`round_tree(x, y, h, w, crown, light, trunk)`、`bush(x, y, w, h, colour, light)`、`shrub(x, y, h, w, colour, light, snow)`、`cup(x, y, w, colour, inside, rim, handle, light, steam)`、`parcel(x, y, w, h, colour, top, string, bow)`、`bag(x, y, w, h, colour)`、`potted(x, y, h, pot, leaf)`、`reeds(x, y, h, n, colour, head, spread)`、`tuft(x, y, w, h, colour)`、`lamp(x, y, h, colour, light, glow)`、`dog(x, y, s, facing, colour, patch, ear, collar)`（返回项圈、鼻子、头）、`duck(x, y, s, facing, colour, wing, beak)`、`fence(x0, x1, y, h, colour)`。
- 天和小记号：`snow(x0, y0, x1, y1, n, r, colour, alpha, avoid)`、`stars(x0, y0, x1, y1, n, colour)`、`moon(x, y, r, colour, halo, crescent)`、`smoke(x, y, h, colour, n, drift, alpha)`、`wisp(x, y, h, colour)`、`ripples(x, y, w, n, colour)`、`footprints(pts, size, colour, depth)`。
- 收尾：`finish(grain, speckle, soft)`；`render()`、`composite()`、`stage(name)`、`save(path, stages_dir)`；`save('x.jpg')` 默认 quality 92、4:4:4 色度。
- 颜色用 `PAINTS` 里的名字（paper cream white cream_dark；navy cobalt_deep cobalt cobalt_bright ultramarine sky_pale dusty dusty_light dusty_dark teal ice；vermilion tomato red_deep brick orange orange_light apricot；pine pine_mid green moss olive sage；mustard window lamp gold；snow snow_light snow_shade snow_blue；skin skin_shade cheek nose lip；hair black ink brown brown_light wood wood_dark kraft coffee shadow shadow_blue）或 '#rrggbb'。
- 雪夜遛狗把所有位置收在 `LAYOUTS` 里，同一个 `scene()` 画竖页（`--layout page`，1600×2000）或 16:9（`--layout wide`，1920×1080）；飘雪 `avoid=` 小孩的脸，雪点不落在眼睛上。

## Known faults to check for

**颗粒童书**

| 问题 | 改法 |
|---|---|
| 大片天空里的条纹又长又硬，像斜着下雨 | 条纹格子从 60 × 3 缩到 26 × 3.6 px × k，条纹调色的斜率 3.2 → 2.2，`streak` 默认 0.35 → 0.28，天空用 0.3 |
| 形状的边是干净的矢量边，不像参考图那样毛 | 边缘阈值的噪声原来几乎只有条纹和中尺度噪声，改成条纹 0.42 + 纸齿 0.6 + 中尺度 0.35，模糊 1.7 → 2.2 px × k，阈值区间 0.40–0.60 → 0.35–0.65；碎边那一圈颜色深 7 %（`rim`） |
| 颗粒加粗、斑点加多以后，整页像撒了一层沙子 | 纸齿退回 1 px 级的细颗粒，`G` 里只加一层约 1 px 成团的；斑点率从亮 1.2 %、暗 0.9 % 降到 0.5 %、0.35 %；`scumble` 的跳色主要看条纹（`skip=0.8`），不再是椒盐点 |
| 天空分层是一条条横着的硬边，像一面旗 | `bands(blend=)`：每一层的颜色再往上干扫一段（约 40 px × k，覆盖 0.4），层边碎开 |
| `mottle` 的大斑块像迷彩，一块块浮在天上和雪地上 | 斑块边缘放宽（阈值 ±0.015 → ±0.05，`edge` 1.8、`soft` 2.5、`dry` 0.55），和底色差得少一点；地上的浅色改用 `scumble` |
| 两侧的松树又齐又尖、上面挂着雪点，像圣诞树 | `pine()` 每层枝长随机 0.62–1.22 倍、14 % 的枝空着、角度抖 ±9°，深色树干只露底下一截；飘雪的总量减到约一半 |
| 小孩戴红帽子、白帽檐、白绒球，像圣诞老人的帽子 | 帽子改芥末黄，红色留给围巾和手套 |
| 烟囱的烟是一串斜线小团，像涂鸦 | `smoke()` 改成三团大而淡的圆，条纹 0.15，边上干，从烟囱口挨着往上长 |
| 窗里的灯光在雪地上铺成几块方形，像水里的倒影 | 去掉 |
| 从小屋到画面底下踩出来的一条路，像一道光柱 | 去掉，雪地上改成大块、淡的深色斑 |
| 小狗身子长、腿直，像一张桌子；白肚皮像贴了一块胶布 | 身子缩到 0.33 倍、对角腿一前一后小跑，白色挪到胸口 |
| 雪点正好落在小孩的眼睛上 | `snow(avoid=脸)` |
| 走路时围巾尾巴横着飞出去，像一只翅膀 | 尾巴从远处的肩上往后下方垂 |
| 大眼睛的黑眼珠几乎填满眼白，像两颗黑纽扣 | 眼珠半径 0.27 ×（宽 + 高）→ 0.25 × 宽 |
| 长发是一大块黑色的帘子，脸像嵌在假发里 | 发量往转头的反方向（背后）偏，脸前一侧窄，发梢参差；坐着的女孩 `hair_len` 0.75 |
| 扬起来撒面包屑的手像在竖大拇指 | 改成一个掌心朝上、往前倾的扁椭圆，不画拇指 |
| 穿红外套的小孩站在红房子前面，融进墙里 | 外套换对比色（范例里是亮蓝） |
| 颜色比参考图灰（平均色度 87 / 78，参考图 72–134） | 钴蓝、朱红、橙、桃粉色的雪都往参考图实测的颜色推，平均色度到约 100 |
| 远处山脊上的小冷杉只有几个像素高，看不出来 | 竖页 70 → 95 px，宽页 46 → 66 px |
