#!/bin/bash
# Rebuild the church TV preview: one HTML file with everything inside.
#   .claude/skills/fbckjv-pwa/church-tv/build.sh <empty work folder>
# Needs python3 with Pillow and numpy, ffmpeg (VP9) and curl. Takes about a minute.
# Scenes are painted by the claude-drawing skill; photos come from backgrounds/; verses from bible/.
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"; REPO="$(cd "$HERE/../../../.." && pwd)"; W="$1"
[ -n "$W" ] || { echo "Give a work folder"; exit 1; }
mkdir -p "$W"/{raw,stages,a,f}; W="$(cd "$W" && pwd)"; P="$REPO/.claude/skills/claude-drawing/examples"; export PYTHONDONTWRITEBYTECODE=1
cd "$W/f"; for p in im-fell-english crimson-pro inter; do
  u=$(curl -fsS https://registry.npmjs.org/@fontsource/$p/latest | python3 -c "import json,sys;print(json.load(sys.stdin)['dist']['tarball'])")
  curl -fsS "$u" -o $p.tgz; mkdir -p $p; tar xzf $p.tgz -C $p; done
cd "$W"; pids=()
python3 $P/dreamhills_long_walk.py raw/hills.png --layout wide >/dev/null & pids+=($!)
python3 $P/dreamhills_long_walk.py raw/noon.png --preset noon --layout wide >/dev/null & pids+=($!)
python3 $P/sunlitgreen_stream_steps.py raw/stream.png --layout wide >/dev/null & pids+=($!)
python3 $P/sunlitgreen_window_seat.py raw/room.png --layout wide >/dev/null & pids+=($!)
python3 $P/watercolor_autumn.py raw/autumn.png --stages stages >/dev/null & pids+=($!)
for p in "${pids[@]}"; do wait $p; done
i=(); f=""; n=0; for s in stages/0*.png; do i+=(-loop 1 -t 2.6 -i $s); f="$f[$n:v]scale=1280:720,fps=24,format=yuv420p[v$n];"; n=$((n+1)); done
c="[v0]"; for k in $(seq 1 $((n-1))); do o=$(python3 -c "print(round($k*1.6,2))"); f="$f$c[v$k]xfade=transition=fade:duration=1:offset=$o[x$k];"; c="[x$k]"; done
V=(-an -c:v libvpx-vp9 -b:v 0 -crf 39 -row-mt 1 -cpu-used 4)
ffmpeg -v error -y "${i[@]}" -filter_complex "${f%;}" -map "$c" "${V[@]}" a/paint.webm
ffmpeg -v error -y -loop 1 -i raw/noon.png -t 10 -vf "scale=2304:1296,crop=1920:1080:x='(iw-ow)*t/10':y='(ih-oh)*(1-t/10)',scale=1280:720,fps=24,format=yuv420p" "${V[@]}" a/walk.webm
python3 "$HERE/build.py" "$HERE" "$REPO" "$W"
