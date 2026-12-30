---
name: claude-drawing
description: Paint pictures with Python code (numpy + Pillow, no image model, no API key) in 83 styles, such as stained glass, illuminated manuscript, Roman mosaic, watercolour, oil, linocut, letterpress, storybook, chalkboard and flat vector, with optional draw-on GIFs. Use when the user asks for an illustration, painting, drawing or decorative background made by code, says "draw it yourself", or names claude-drawing. Not for charts, app UI, icons or editing photos.
---

# Claude Drawing

Paints pictures stroke by stroke with a small Python library in `lib/`. It runs offline on the CPU and costs nothing. The same random seed gives the same picture.

Trimmed copy of cloveric/claude-drawing-skill (MIT, see `LICENSE`). The library, examples and style notes are the author's; this page is ours. Most style notes are in Chinese: read them, but talk to the user in English.

## Steps

1. **Pick the style** from the table below. If the user named none, choose the one that suits the subject and say which.
2. **Read that style's file only**, in `references/styles/`. It has the example names, the API and the known faults. Don't load the others.
   Lines on the same style in `references/principles.md` can be found with grep; don't read that file whole.
3. **Plan the picture** before any code: far, middle, subject and foreground; where the eye should land; enough empty space; one or two accent colours; where any lettering goes. The picture should show the subject itself, not a generic scene.
4. **Write a scene script** by adapting the closest file in `examples/`. Keep it in the scratchpad, not in this skill's folder. Start it with:
   ```python
   import sys; sys.path.insert(0, "<this skill's folder>/lib")
   ```
   Work far to near and large to small, with lettering last.
5. **Render and look**: `python3 scene.py out.png`, then open the picture with Read and check it against that style's known faults. Fix the most obvious fault and render again, usually 2 to 4 rounds.
6. **Deliver** a JPG at quality 92 (PNG for pixel art or flat colour). Put it in the project only if the user asked for that.

For animation, pass `--stages DIR` to an example, or call `stage('name')` and `save(path, stages_dir)`, then blend the stages into a GIF. See `references/animation.md`. The GIF-making scripts it mentions belong to the author and aren't included.

## Lettering

- Many examples carry Chinese lettering, seals or captions. Replace or remove them unless the user wants them.
- Set a font with `INKPAINT_FONT_<STYLE>=/path/to/font.ttf`. Check spelling in the finished picture.
- Scripture is KJV only, copied exactly from `bible/<Book>.json` when working in the KJV Bible repo. For a long verse, leave clear space in the painting and set the words afterwards in HTML or Pillow.

## Setup

Needs `numpy>=1.24` and `Pillow>=10`. If they are missing: `pip install -r requirements.txt`.
Sample pictures were left out to keep the repo small. To see a style, run its example.

## Styles

| Style | Notes |
|---|---|
| Ink wash (水墨) | [inkpaint](references/styles/inkpaint.md) |
| Watercolour | [watercolor](references/styles/watercolor.md) |
| Paper collage | [papercut](references/styles/papercut.md) |
| Coloured pencil (Korean style) | [colorpencil](references/styles/colorpencil.md) |
| Anime (Japanese) | [anime](references/styles/anime.md) |
| Editorial (risograph) | [editorial](references/styles/editorial.md) |
| Impasto oil | [oilpaint](references/styles/oilpaint.md) |
| Ukiyo-e woodblock | [ukiyoe](references/styles/ukiyoe.md) |
| Pixel art | [pixelart](references/styles/pixelart.md) |
| Stop-motion clay | [clay](references/styles/clay.md) |
| Cyanotype (sun print) | [cyanotype](references/styles/cyanotype.md) |
| Cross-stitch embroidery | [stitch](references/styles/stitch.md) |
| Vintage instrument panel | [panel](references/styles/panel.md) |
| Sticker collage × receipt | [sticker](references/styles/sticker.md) |
| Lab notebook × stickers | [notebook](references/styles/notebook.md) |
| Chalkboard | [chalk](references/styles/chalk.md) |
| Cyberpunk | [cyberpunk](references/styles/cyberpunk.md) |
| Hand-drawn cartoon | [cartoon](references/styles/cartoon.md) |
| Isometric 2.5D | [isometric](references/styles/isometric.md) |
| Continuous line art | [lineart](references/styles/lineart.md) |
| Soft 3D | [soft3d](references/styles/soft3d.md) |
| Shape morph | [morph](references/styles/morph.md) |
| Newspaper collage | [newscollage](references/styles/newscollage.md) |
| Aurora glassmorphism | [aurora](references/styles/aurora.md) |
| Bauhaus geometric | [bauhaus](references/styles/bauhaus.md) |
| Retro synthwave | [synthwave](references/styles/synthwave.md) |
| Perler beads | [perler](references/styles/perler.md) |
| Petroglyph | [petroglyph](references/styles/petroglyph.md) |
| Egyptian tomb painting | [tomb](references/styles/tomb.md) |
| Roman mosaic | [mosaic](references/styles/mosaic.md) |
| Stained glass | [stainedglass](references/styles/stainedglass.md) |
| Illuminated manuscript | [illuminated](references/styles/illuminated.md) |
| Leonardo codex | [codex](references/styles/codex.md) |
| Silhouette | [silhouette](references/styles/silhouette.md) |
| Letterpress poster | [letterpress](references/styles/letterpress.md) |
| Soviet constructivism | [constructivism](references/styles/constructivism.md) |
| Art Deco | [artdeco](references/styles/artdeco.md) |
| Golden-age comic | [comic](references/styles/comic.md) |
| Pop silkscreen | [popart](references/styles/popart.md) |
| ASCII art (line printer) | [lineprinter](references/styles/lineprinter.md) |
| Low poly (1999 3D) | [lowpoly](references/styles/lowpoly.md) |
| Stencil graffiti | [stencil](references/styles/stencil.md) |
| Embroidered patches | [patch](references/styles/patch.md) |
| Blueprint | [blueprint](references/styles/blueprint.md) |
| Children's crayon | [crayon](references/styles/crayon.md) |
| Green-screen CRT terminal | [crt](references/styles/crt.md) |
| Thermal camera | [thermal](references/styles/thermal.md) |
| Delft tiles | [delft](references/styles/delft.md) |
| Cave painting (ochre) | [cave](references/styles/cave.md) |
| 1-bit paint program | [macpaint](references/styles/macpaint.md) |
| Greek black-figure vase | [blackfigure](references/styles/blackfigure.md) |
| Graphite pencil | [graphite](references/styles/graphite.md) |
| X-ray | [xray](references/styles/xray.md) |
| 1930s rubber hose | [rubberhose](references/styles/rubberhose.md) |
| Linocut | [linocut](references/styles/linocut.md) |
| VHS home video | [vhs](references/styles/vhs.md) |
| Flat vector | [flatvector](references/styles/flatvector.md) |
| Storybook animation | [storybook](references/styles/storybook.md) |
| Ballpoint doodle | [ballpoint](references/styles/ballpoint.md) |
| Overlay sheets (tracing paper on a light box) | [overlay](references/styles/overlay.md) |
| Pastel UI (product-film interface) | [pastelui](references/styles/pastelui.md) |
| Exam grading (an answer sheet marked in red) | [grading](references/styles/grading.md) |
| Shadow puppetry (皮影戏) | [shadowpuppet](references/styles/shadowpuppet.md) |
| Pen & wash (钢笔淡彩) | [penwash](references/styles/penwash.md) |
| Retro gouache (复古水粉) | [gouache](references/styles/gouache.md) |
| Blue picture book (蓝调绘本) | [bluebook](references/styles/bluebook.md) |
| Jiangnan garden (江南园林) | [jiangnan](references/styles/jiangnan.md) |
| Dry-brush blocks (干刷色块) | [drybrush](references/styles/drybrush.md) |
| Twilight storybook (暮色微缩绘本) | [twilight](references/styles/twilight.md) |
| Hatched nocturne (排线夜景) | [nocturne](references/styles/nocturne.md) |
| Obsidian UI (笔记应用界面) | [obsidianui](references/styles/obsidianui.md) |
| Canvas board (白板卡片) | [canvasboard](references/styles/canvasboard.md) |
| Flexoki paper (Flexoki 纸面) | [flexoki](references/styles/flexoki.md) |
| Warm pencil storybook (暖调彩铅绘本) | [pencilbook](references/styles/pencilbook.md) |
| Colour town (彩色小镇) | [colortown](references/styles/colortown.md) |
| Pastel vignette (色粉小像) | [pastelvignette](references/styles/pastelvignette.md) |
| Poetic Halloween (诗意万圣夜) | [poetichalloween](references/styles/poetichalloween.md) |
| Oil-pastel portrait (油画棒肖像) | [oilpastel](references/styles/oilpastel.md) |
| Sketchbook doodle (手账线描) | [sketchbook](references/styles/sketchbook.md) |
| Flat spot illustration (日系扁平小插画) | [spotillo](references/styles/spotillo.md) |
| Grainy picture book (颗粒童书) | [grainbook](references/styles/grainbook.md) |
| Dreamy hills (柔光草丘) | [dreamhills](references/styles/dreamhills.md) |
| Sunlit greenery (夏日光绿) | [sunlitgreen](references/styles/sunlitgreen.md) |