#!/bin/bash
# bash fin.sh movil|pc nombre
ls seg_$1_*.mp4 | sed "s/^/file /" > l_$1.txt; ffmpeg -v error -y -f concat -safe 0 -i l_$1.txt -c copy mudo_$1.mp4
ffmpeg -v error -y -i mudo_$1.mp4 -i mix.wav -map 0:v -map 1:a -c:v libx264 -preset fast -crf 21 -maxrate 5000k -bufsize 10000k -c:a aac -b:a 192k -af "loudnorm=I=-14:TP=-1.2:LRA=9,aresample=44100" -t 64 -movflags +faststart $2.mp4
