#!/bin/bash
# bash render_todo.sh movil|pc  -> mudo_*.mp4 (en tramos, para poder repetir solo uno)
for a in 0 900 1800; do o=$(printf seg_$1_%05d.mp4 $a); [ -f $o ] || python3 render.py $1 video $a $((a+900)); done
for a in 00000 00900 01800; do echo "file seg_$1_$a.mp4"; done > lista_$1.txt
ffmpeg -v error -y -f concat -safe 0 -i lista_$1.txt -c copy mudo_$1.mp4 && echo FIN $1
