#!/bin/bash
# bash render_todo.sh movil|pc  -> mudo_*.mp4 (en tramos: si borras uno, solo se repite ese)
for ((a=0;a<2700;a+=180)); do o=$(printf seg_$1_%05d.mp4 $a); [ -f $o ] || python3 render.py $1 video $a $((a+180)); done
ls seg_$1_*.mp4 | sed "s/^/file /" > lista_$1.txt
ffmpeg -v error -y -f concat -safe 0 -i lista_$1.txt -c copy mudo_$1.mp4 && echo FIN $1
