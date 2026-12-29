#!/bin/bash
# Une la animación, la línea de tiempo y las fuentes en i.html
npx esbuild escena.js --bundle --minify --outfile=b.js --log-level=warning
echo "<!doctype html><meta charset=utf-8><style>@font-face{font-family:P;src:url(Poppins-Bold.ttf)}@font-face{font-family:Pm;src:url(Poppins-Medium.ttf)}@font-face{font-family:AB;src:url(archivo.woff2)}body{margin:0}</style><body><script>window.TLD=$(cat tl.json);const q=new URLSearchParams(location.search);window.NC=!!q.get('nc')</script><script src=qrcode.min.js></script><script src=b.js></script>" > i.html
