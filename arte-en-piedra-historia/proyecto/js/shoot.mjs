import {chromium} from 'playwright-core';import {spawn} from 'child_process';import fs from 'fs';
const [,,fmt,mode,...r]=process.argv;const [w,h]=fmt=='v'?[1080,1920]:[1920,1080];
const b=await chromium.launch({executablePath:process.env.CHROME||'/usr/bin/google-chrome',args:['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await b.newPage({viewport:{width:400,height:400}});p.on('console',m=>/error/i.test(m.type())&&console.log(m.text()));p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto(`http://127.0.0.1:8123/index.html?w=${w}&h=${h}`);await p.waitForFunction('window.ready',null,{timeout:60000});
const f=async(t,q=.95)=>Buffer.from((await p.evaluate(([t,q])=>{renderAt(t);return shotJpg(q)},[t,q])).split(',')[1],'base64');
if(mode=='still'){for(const t of r){const s=Date.now();fs.writeFileSync(`../chk/${fmt}_${t}.jpg`,await f(+t));console.log(t,Date.now()-s)}}
else{const [a,z,out]=r;const n0=Math.round(a*30),n1=Math.round(z*30);const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','12','-pix_fmt','yuv420p',out+'.tmp.mp4'],{stdio:['pipe','inherit','inherit']});
for(let n=n0;n<n1;n++){const d=await f(n/30);if(!ff.stdin.write(d))await new Promise(k=>ff.stdin.once('drain',k))}ff.stdin.end();await new Promise(k=>ff.on('close',k));fs.renameSync(out+'.tmp.mp4',out);console.log('done',out)}
await b.close();
