#!/bin/bash
# bash fin.sh movil|pc -> out/dia-125-*.mp4 (menos de 50 MB) y versión liviana
A="volume=1.8dB,aresample=176400,alimiter=limit=.8:level=0,aresample=44100"
[ $1 = movil ] && L=540:960 || L=960:540
ffmpeg -v error -y -i mudo_$1.mp4 -i mix.wav -map 0:v -map 1:a -c:v libx264 -preset medium -crf 21 -maxrate 5200k -bufsize 10400k -pix_fmt yuv420p -c:a aac -b:a 192k -af "$A" -t 64 -movflags +faststart out/dia-125-$1.mp4
ffmpeg -v error -y -i out/dia-125-$1.mp4 -vf scale=$L -c:v libx264 -preset fast -crf 27 -maxrate 900k -bufsize 1800k -c:a aac -b:a 80k -movflags +faststart out/dia-125-$1.lite.mp4
