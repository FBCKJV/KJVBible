# Flat spot illustration (日系扁平小插画)

`lib/spotillo.py` · `SpotIllustration` · examples: `examples/spotillo_rainy_saturday.py`

Japanese-style spot illustrations of everyday life: several small vignettes floating on white with generous space between them — no ground, no background, at most a puddle or a sliver of shadow. Every shape is one flat, opaque colour with no gradient or shading, only a faint print grain; its outline is pushed in and out by a periodic wobble before it is cut, so edges are slightly irregular, never vector-perfect. A restrained palette — navy, slate and powder blue, mustard, olive and forest green, greys, near-black hair, skin left as the paper — with one warm red that recurs as the accent in every vignette (an umbrella, a pot, a bowl, a mug, a pair of socks). Lines are few: `gap=` cuts a thin white gap round a shape so an arm reads against a sweater of the same colour, `fold()` cuts folds and seams in white into dark cloth (a shade darker on pale cloth), and thin dark lines draw only a profile, fingers and furniture legs. People are built from simple parts in a fixed back-to-front order by `person()` — a pose preset ('stand', 'walk', 'sit', 'crouch', 'reach'), joints overridden in head units, the whole figure turned to lie down, hooks to slip a prop between the layers — with paper-white faces (a profile line and a dot eye), lumpy hair blobs with white strands cut in and mitten hands with red finger lines. Little hand marks tell the action: steam squiggles, three dashes of surprise, z's, rain

## Example notes

| 日系扁平小插画 · Flat Spot Illustration | `lib/spotillo.py` · `SpotIllustration` | `examples/spotillo_rainy_saturday.py` 雨天的星期六 · A Rainy Saturday（1500×2000 的白纸上散着五幅小画，讲两个人下雨的星期六：一个人撑着红伞出门，托特包里探出一根大葱和一截法棍，一脚踩进水洼溅起几道水花，伞外斜斜地下着雨；一个人系着米色围裙，在橱柜台面上用木勺搅一锅红珐琅锅里的汤，三缕热气卷上来；沙发上午睡，红袜子搭在扶手边，一本书扣在胸口，z z，黑猫在沙发前团成一团也睡着；一个人蹲下来把一碗猫粮放到地上，黑猫刚发现，头顶三道惊讶的短线；一个人窝在橄榄绿的扶手椅里低头看书，小凳上一只红马克杯冒着热气；每幅一个红色的东西（伞、锅、袜子、碗、马克杯），平涂色块、手剪似的边、白线刻出的衣褶和同色之间的白缝，脸是白纸加侧脸线和一点眼；一幅一幅画，最后统一加雨、热气、惊讶线和 z；`--layout wide` 把同样五幅排成 1920×1080（动图和画廊的宽页用），`--stages` 出空纸和五幅小画 6 个阶段加成品） | 约 1 秒 |

## API

**日系扁平小插画 `SpotIllustration`**：
- 思路：照日系 spot illustration 的做法，几幅小画散在白纸上，每幅各自从后往前叠平涂的不透明色块（远处的腿和胳膊 → 近处的腿 → 脖子和上衣 → 头和头发 → 近处的胳膊和手，道具用 `hooks` 插在中间），最后统一加小记号（雨、热气、惊讶线、z）；不画地面和背景，至多一个水洼或一道小影子。
  - 形状：一块颜色就是一条闭合轮廓（点列）。下刀前先按弧长重采样，再沿法向推一个周期的低频起伏加一层细的（`wobble` 是幅度，单位 px × k；`lumps` 是波长，头发用短的，鼓包更多），圆有点鼓包、直边会「呼吸」；Pillow 在 3 倍超采样、只有包围盒大小的小块（`Patch`）里填，再拿细噪声对边缘取阈值，边缘毛一点点。颜料不透明：新 = 旧 + 遮罩 ×（颜色 − 旧）；`clip=` / `avoid=` 让一块只画在别的块里面 / 外面。
  - 白缝：`gap=` 在落一块颜色之前先在它周围刻一道白缝——同色两块之间露出来的纸（毛衣上的胳膊、外套下的裤腿、沙发上的坐垫和扶手）；白缝是这块的遮罩模糊后按中尺度噪声取阈值，所以有宽有窄，`gap_keep` 之外的那部分边上没有缝。
  - 线：两头收尖、圆头的细带，沿略抖的路径，4 倍超采样。`fold()` 自己看底下是什么颜色：深色和中间色的布料上刻白线（亮度 < 0.74），浅色布料上画深一号的线；`cut()` 就是白线。
  - 人：用简单零件按从后往前的顺序拼（远腿、远胳膊和手、近腿、脖子和上衣、头和头发、近胳膊和手；蹲着时近腿在上衣前面）：`limb()` 袖子或裤腿是一根粗管子，袖口 / 裤口平切；`torso()` 宽松的方上衣，在自己的坐标系里搭（所以躺着也对）；`head()` 白纸的脸、一道侧脸线（鼻头、嘴唇、下巴）、一点眼、一块鼓包的头发和两三根刻进去的白发丝；`hand()` 像连指手套的白手，前沿四个指头鼓包，细轮廓，指缝是红线；`shoe()` 球鞋，或只穿袜子的脚。`person()` 从姿势预设（'stand' 'walk' 'sit' 'crouch' 'reach'）画一整个人：`rel` 以头高为单位改任意关节，`rot` 转整个人（-90 就是仰面躺下、头朝左），肘、膝、小腿和下摆自动加衣褶，`hooks` 在两层之间插进道具（伞柄在近处的手下面、书在近处的胳膊下面、扶手椅的扶手盖住坐着的人）。
  - 道具和记号：马克杯、碗、锅、托特包、伞、自行车、长椅、椅子、扶手椅（近处的扶手单独返回、画完人再画）、沙发、小凳、桌子、灶台 / 橱柜、盆栽、书（打开、合上、扣着）、坐着的猫、团着睡的猫、窗；热气的 S 形、惊讶的三短线、z、雨点、运动短线、一道小影子。
  - 收尾：`finish()` 只记参数、在 render 里加（每张阶段快照都和成品一致，要在画第一笔之前调用）：颜色里一层软的斑驳和细颗粒、零星几个发白的小点、空白纸上极淡的纸纹（空白纸角上约 0.5 级，参考图 0.44–0.48 级）、极轻的柔化。
- 构造：`SpotIllustration(W, H, seed, keep_stages=True, stages_dir=None)`，先 `finish()` 再 `paper(tone)`。坐标是整张画布的像素；`k` = min(W, H) / 1000，缩放默认线宽和起伏；人的尺寸 `u` 是一个头高（px），姿势预设里的关节都以 u 为单位、原点在两脚之间的地面上、面朝右（`facing=-1` 镜像）。
- 轮廓：`ellipse(cx, cy, rx, ry, rot)`、`rrect(x0, y0, x1, y1, r)`、`blob(cx, cy, rx, ry, rough, rot)`、`curve(pts)`（闭合样条）、`tube(path, widths, cap)` 返回点列。
- 上色：`shape(pts, colour, smooth, wobble, rough, gap, gap_keep, clip, avoid, alpha, lumps)` 返回 `Patch`；`knock(pts)` 白纸色的形状；`line(path, width, colour, taper, wobble, clip, avoid, smooth, closed, tip)`；`cut(path, width)`；`fold(path, width, colour, clip)`；`dot(x, y, r, colour)`；`union(*patches)`、`grow(patch, px)`、`under(path)`（路径下面的平均颜色）。
- 人：`limb(path, widths, colour, cap, gap, gap_keep)`；`torso(sh_back, sh_front, hem_back, hem_front, colour, facing, collar, bulge, gap, hood)`；`head(cx, cy, r, facing, turn, tilt, hair, hair_colour, eye, ear, strands, skin, line, mouth, fringe, hat)` 返回脸上几个点（下巴、后颈、眼、鼻、嘴、头顶）；`hair(head, style, colour, strands, fringe, hat)`（'bob' 'short' 'bun' 'long' 'cap'）；`neck(top, bottom, w)`；`hand(x, y, angle, size, pose, facing, finger)`（'grip' 'fist' 'open' 'flat' 'cup'）；`shoe(x, y, angle, size, colour, facing, sole, line, laces)`（`line=None` 是只穿袜子的脚）；`pose(name, x, y, u, facing, rot, rel, **joints)` 返回关节；`person(x, y, u, facing, pose, outfit, hooks, rel, rot, J, order, folds, **joints)`，`outfit` 里给 top bottom hair hair_style shoes sole laces socks eye turn tilt skin hood sleeve apron hand_n hand_f strands fringe hat（`shoes=None` 只穿袜子，`hand_n=None` 不画那只手）。
- 道具：`mug(x, y, h)`、`bowl(x, y, w, fill)`、`pot(x, y, w)`、`bag(x, y, w, h)`、`umbrella(x, y, r, angle, handle_len)`、`bicycle(x, y, size, facing)`、`bench(x0, x1, y, h)`、`chair(x, y, h, facing)`、`armchair(x, y, w, h, facing)`（返回的 `'arm'` 是一个函数，画完人再调用）、`sofa(x0, x1, y, h)`、`stool(x, y, w, h)`、`table(x0, x1, y, h)`、`stove(x0, x1, y, h)`、`plant(x, y, h, pot, leaf)`、`book(x, y, w, angle, open_)`（`open_` 取 True / False / 'tent'）、`cat_sit(x, y, h, facing, head_down, eye)`、`cat_curl(x, y, w)`、`window(x0, y0, x1, y1)`；家具的 `y` 都是地面。
- 记号：`steam(x, y, h, n)`、`bang(x, y, r, angle)`、`zzz(x, y, size)`、`rain(x0, y0, x1, y1, n, slant)`、`ticks(x, y, r, angle, n)`、`shadow(cx, cy, rx, ry)`。
- 收尾：`finish(grain, speckle, soft)`；`render()`、`composite()`、`stage(name)`、`save(path, stages_dir)`；`save('x.jpg')` 默认 quality 92、4:4:4 色度。
- 颜色用 `PAINTS` 里的名字（paper white ink line black；navy_deep navy blue slate powder powder_light；mustard mustard_light olive green sage；grey_light grey grey_mid grey_dark cream skin wood wood_light；red red_deep red_line pink）或 '#rrggbb'。
- 范例的每幅小画是一个函数 `f(s, x, y, u)`（原点在地面、u 是头高），所以同样五幅可以排成竖幅（`--layout sheet`，1500×2000）或 16:9（`--layout wide`，1920×1080）；雨、热气、惊讶线和 z 先收进 `MARKS`，五幅都画完再统一加。

## Known faults to check for

**日系扁平小插画**

| 问题 | 改法 |
|---|---|
| 头飘在领口上面，中间一根细棍似的脖子 | 姿势预设里头往下挪（站姿头心 −5.5 → −5.2 个头高），脖子是一截白纸色的短管，前面只有一小段细线；下巴几乎贴着领口 |
| 近处的胳膊和同色的毛衣连成一片，看不出胳膊 | 近处的胳膊和腿加 `gap`（白缝），胳膊 `gap_keep` 0.92、腿 0.85；第一版白缝的阈值比较写反了，只有约 8 % 的边上有缝，改过来 |
| 头顶两道平行的白弧，像后脑勺上一双闭着的眼睛 | 白发丝改成短的、几乎是直的，位置错开，顺着头发往脸的方向 |
| 肘弯里的白色 Z 字衣褶像闪电 | 弯的内侧一道软弧，旁边再加一道短的 |
| 手是爪子：手套尖上几道发散的红线 | 握着东西的手前沿做出四个指头鼓包，细轮廓沿鼓包走，红线从指缝往回画到指根 |
| 头发是一顶光滑的头盔 | 头发轮廓起伏的波长 80 → 34（`lumps`），后颈加两撮收尖的发梢；下巴旁边那撮在躺着的人身上像鬓角，去掉 |
| 灶台是一个灰盒子上两个大黑点，像一张脸 | 改成橱柜：木色台面、门缝、一排小旋钮、两个把手 |
| 扶手椅的靠背像一块冲浪板；加了扶手又像一大块垫子盖住整个腿，下面一条深色底边很重 | 靠背压矮、上沿圆；扶手变薄变短，画完人再盖上去（`armchair()` 返回 `'arm'`）；底座和椅子同色，只用白缝分开 |
| 睡着的人胸口竖着一本打开的书，像个盒子 | `book(open_='tent')`：扣着的书是一个低矮的实心「人」字（封底），脚下一条浅色的书页，书脊一道白线；第一次没生效是因为 'tent' 也是真值，先走进了打开的书那一支 |
| 红袜子的脚像一双红靴子 | 只穿袜子时画一只更细、脚尖更圆、没有鞋底和轮廓的脚，0.44 个头高 |
| 两个 z 叠成一个大 Z | z 改小、拉开间距，每个是一笔 |
| 猫粮和碗里的底色是同一个颜色，看不见 | 底色 `wood_light`，猫粮 `wood` |
| 雨只下在左边，还落在托特包上 | 两边都下，伞底下的一整条不下，包、大葱和腿周围留一块不下 |
| 长椅的 `y` 是座面，和椅子、凳子、桌子（`y` 是地面）不一样 | 统一成 `y` 是地面、`h` 是座高 |
| 'cap' 发型和短发分不出来 | 短发上面加一顶自己颜色（`hat`）的帽子：帽顶、帽檐、一道接缝和顶上的小纽 |
| 空白纸转成 JPG 后是一张平的数码白（标准差 0） | 纸纹 0.6 % → 1.2 %：空白纸角上 0.49 级（参考图 0.44–0.48 级） |
| 第一版 16:9 排成 3 + 2 的格子、头高 64 px，小画太小，中间一大块空 | 高的撑伞那幅单独占左边一列，其余四幅排成右边的 2 × 2，头高 84 px |
