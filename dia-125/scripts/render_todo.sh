#!/bin/bash
# bash render_todo.sh movil|pc  -> mudo_*.mp4 (en tramos y en paralelo: si borras uno, solo se repite ese)
seq 0 160 1919 | xargs -P${P:-2} -I{} bash -c 'a={}; o=$(printf seg_'$1'_%05d.mp4 $a); [ -f $o ] || python3 render.py '$1' video $a $((a+160))'
ls seg_$1_*.mp4 | sed "s/^/file /" > lista_$1.txt
ffmpeg -v error -y -f concat -safe 0 -i lista_$1.txt -c copy mudo_$1.mp4 && echo FIN $1
