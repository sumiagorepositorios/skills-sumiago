#!/bin/bash
# Une la animación, la línea de tiempo y las fuentes en i.html
npx esbuild escena.js --bundle --minify --loader:.json=json --outfile=b.js --log-level=warning
echo "<!doctype html><meta charset=utf-8><style>@font-face{font-family:P;src:url(Poppins-Bold.ttf)}@font-face{font-family:Poppins;font-weight:700;src:url(Poppins-Bold.ttf)}@font-face{font-family:Poppins;font-weight:500;src:url(Poppins-Medium.ttf)}@font-face{font-family:AB;src:url(archivo.woff2)}body{margin:0}</style><body><script>window.TLD=$(cat tl.json);const q=new URLSearchParams(location.search);window.FMT=q.get('f');window.NC=!!q.get('nc')</script><script src=b.js></script>" > i.html
