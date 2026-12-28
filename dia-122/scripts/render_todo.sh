#!/bin/bash
# python3 render.py en tramos: bash render_todo.sh movil|pc
for a in 0 495 990 1485; do e=$((a+495)); o=$(printf seg_$1_%05d.mp4 $a); [ -f $o ] || python3 render.py $1 video $a $e; done
for a in 00000 00495 00990 01485; do echo "file seg_$1_$a.mp4"; done > lista_$1.txt
ffmpeg -v error -y -f concat -safe 0 -i lista_$1.txt -c copy mudo_$1.mp4 && echo FIN $1
