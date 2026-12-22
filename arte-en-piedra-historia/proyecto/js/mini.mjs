import {chromium} from 'playwright-core';import fs from 'fs';
const b=await chromium.launch({executablePath:process.env.CHROME||'/usr/bin/google-chrome',args:['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
for(const [f,w,h] of [['v',1080,1920],['h',1920,1080]]){const p=await b.newPage();await p.goto(`http://127.0.0.1:8123/index.html?w=${w}&h=${h}`);await p.waitForFunction('window.ready');
for(const n of [0,1]){const d=await p.evaluate(n=>{window.noSt=n;renderAt(14.69);return shotJpg(.97)},n);fs.writeFileSync(`../chk/m${f}${n}.jpg`,Buffer.from(d.split(',')[1],'base64'))}}
await b.close();
