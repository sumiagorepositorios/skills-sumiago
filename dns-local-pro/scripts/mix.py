"""Música hecha por código (baja cuando habla la voz), whoosh entre escenas, une video y audio.
Uso: python mix.py dns-local-pro.mp4 0.1
"""
import numpy as np, json, wave, subprocess, sys
T=json.load(open('timing.json'));total=T['total'];sr=48000;N=int(total*sr)
bpm=108;beat=60/bpm;out=np.zeros(N);rng=np.random.default_rng(2)
for k in np.arange(0,total,beat):
    i=int(k*sr);n=min(int(.35*sr),N-i);x=np.arange(n)/sr
    out[i:i+n]+=.55*np.sin(2*np.pi*(50+90*np.exp(-x*30))*x)*np.exp(-x*9)
for k in np.arange(beat/2,total,beat):
    i=int(k*sr);n=min(int(.06*sr),N-i);h=np.diff(np.concatenate([[0],rng.standard_normal(n)]))
    out[i:i+n]+=.08*h*np.exp(-np.arange(n)/sr*60)
ch=[[220,261.6,329.6],[174.6,220,261.6],[261.6,329.6,392],[196,246.9,293.7]];bar=beat*4
for j,s in enumerate(np.arange(0,total,bar*2)):
    i=int(s*sr);n=min(int(bar*2*sr),N-i);x=np.arange(n)/sr;e=np.minimum(1,x/.4)*np.minimum(1,(bar*2-x)/.4)
    for f in ch[j%4]: out[i:i+n]+=.07*e*(np.sin(2*np.pi*f*x)+.3*np.sin(2*np.pi*f*2*x+.5))
for s in np.arange(0,total,beat):
    i=int(s*sr);n=min(int(beat*.9*sr),N-i);x=np.arange(n)/sr;f=ch[(int(s/(bar*2)))%4][0]/2
    out[i:i+n]+=.18*np.sin(2*np.pi*f*x)*np.exp(-x*3)
for st,sd in T['scenes'][1:]:
    c=int(st*sr);n=int(.5*sr);i=max(0,c-n//2);w=np.convolve(rng.standard_normal(n),np.ones(30)/30,'same')*np.sin(np.pi*np.arange(n)/n)**2
    out[i:i+n]+=.5*w[:N-i]
fo=int(1.2*sr);out[-fo:]*=np.linspace(1,0,fo);out=out/np.abs(out).max()*.8
d=(out*32767).astype(np.int16);d=np.stack([d,d],1)
with wave.open('music.wav','wb') as w:w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes(d.tobytes())
sc=T['scenes'];inp=[];fl=[];LEAD=float(sys.argv[2])
for k,(st,sd) in enumerate(sc):
    inp+=['-i',f'l{k+1}.mp3'];ms=int((st+LEAD)*1000);fl.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={ms}|{ms}[a{k}]")
m=len(sc)
fc=';'.join(fl)+';'+''.join(f'[a{k}]' for k in range(m))+f"amix=inputs={m}:normalize=0,apad,atrim=0:{total}[v];[v]asplit[v1][v2];[{m}:a]volume=0.3[mu];[mu][v1]sidechaincompress=threshold=0.05:ratio=6:attack=20:release=300[duck];[duck][v2]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5[aout]"
subprocess.run(['ffmpeg','-y','-loglevel','error']+inp+['-i','music.wav','-filter_complex',fc,'-map','[aout]','-ar','48000','-c:a','aac','-b:a','192k','mix.m4a'],check=True)
open('sc/list.txt','w').write(''.join(f"file 's{k}.mp4'\n" for k in range(m)))
subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i','sc/list.txt','-c','copy','v.mp4'],check=True)
subprocess.run(['ffmpeg','-y','-loglevel','error','-i','v.mp4','-i','mix.m4a','-map','0:v','-map','1:a','-c:v','copy','-c:a','copy','-shortest','-movflags','+faststart',sys.argv[1]],check=True)
