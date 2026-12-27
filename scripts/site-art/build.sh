#!/bin/bash
# 麻雀のアプリ 3 本の入口の絵を描く（ほかのアプリは写真と画面。compose.py）
#   bash scripts/site-art/build.sh <画面の置き場> [slug ...]
# 画面の置き場: <slug>-01.png …（スマホの画面だけの PNG）。作り方は README の「アプリの専用 HP」
cd "$(dirname "$0")" || exit 1
SC="$1"; shift; W="$PWD/work"; mkdir -p "$W"
[ $# = 0 ] && set -- combo-keisan takken mahjong-league
for s in "$@"; do
  blender -b --python-exit-code 1 -P scenes.py -- "$s" wide "$W/$s-wide.png" 2400 1350 110 "$SC" > "$W/log" 2>&1 || { echo "NG $s wide"; tail -5 "$W/log"; }
  blender -b --python-exit-code 1 -P scenes.py -- "$s" tall "$W/$s-tall.png" 1170 2000 110 "$SC" > "$W/log" 2>&1 || { echo "NG $s tall"; tail -5 "$W/log"; }
  [ "$s" = takken ] && for v in river wall hand tile; do blender -b --python-exit-code 1 -P scenes.py -- takken $v "$W/takken-$v.png" 1100 860 110 "$SC" > "$W/log" 2>&1 || echo "NG takken $v"; done
done
rm -rf __pycache__; rm -f "$W/log"
