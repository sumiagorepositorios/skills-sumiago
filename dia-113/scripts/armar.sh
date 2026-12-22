#!/bin/bash
# Une la animación, la línea de tiempo y la fuente en i.html
npx esbuild escena.js --bundle --outfile=b.js --log-level=warning
echo "<!doctype html><meta charset=utf-8><style>@font-face{font-family:P;src:url(Poppins-Bold.ttf)}@font-face{font-family:SgPoppins;font-weight:400;src:url(Poppins-Regular.ttf)}@font-face{font-family:SgPoppins;font-weight:500;src:url(Poppins-Medium.ttf)}@font-face{font-family:SgPoppins;font-weight:700;src:url(Poppins-Bold.ttf)}body{margin:0;font-family:P}</style><body>x<script>window.TLD=$(cat tl.json)</script><script>const q=new URLSearchParams(location.search);window.FMT=q.get('f');window.GS=+q.get('gs')||1;window.NC=!!q.get('nc')</script><script src=qrcode.min.js></script><script src=b.js></script>" > i.html
