#!/bin/bash
# Uso: bash armar.sh   (dentro de una COPIA de esta carpeta)
set -e
mkdir -p seg chk out
(cd js && npm install --silent)
python3 audio.py
(cd js && exec python3 -m http.server 8123 --bind 127.0.0.1 >/dev/null 2>&1) & SRV=$!
trap "kill $SRV" EXIT; sleep 1
for f in v h; do
  (cd js; for s in "a 0 14.7" "b 27.8 31.5" "c 34 36.8" "d 43.1 48.05" "e 49.4 60"; do set -- $s; node shoot.mjs $f film $2 $3 ../seg/${f}_$1.mp4; done)
  python3 comp.py $f
done
(cd js && node mini.mjs) && python3 mini.py
mv final_v.mp4 out/arte-en-piedra-historia_9x16.mp4; mv final_h.mp4 out/arte-en-piedra-historia_16x9.mp4
