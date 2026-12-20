# Une video + voces (en el segundo exacto de cada escena) + música, normaliza volumen. Uso: DIA=108 python3 mix.py v  |  DIA=108 python3 mix.py h
import json,subprocess,sys,os
n=sys.argv[1]; R=json.load(open(f'{n}.json')); W,H=(1080,1920) if n=='v' else (1920,1080)
L=R['log']; t0=R['start']+(L[0][1]-R['p0'])/1000-0.25
end=R['start']+(L[-1][1]-R['p0'])/1000+ float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','vz/cierre.wav']))+1.2
dur=end-t0
ins=['-ss',f'{t0:.3f}','-t',f'{dur:.3f}','-i',R['v'],'-f','f32le','-ar','44100','-ac','1','-i','musica.f32']
fl=[]; lab=[]
for i,(k,t) in enumerate(L):
    ins+=['-i',f'vz/{k}.wav']; d=int((t-L[0][1])+250)
    fl.append(f'[{i+2}:a]aresample=44100,aformat=channel_layouts=mono,adelay={d}[a{i}]'); lab.append(f'[a{i}]')
fl.append(''.join(lab)+f'amix=inputs={len(lab)}:normalize=0[vo]')
fl.append(f'[1:a]atrim=0:{dur:.3f},volume=0.13,afade=t=out:st={dur-1.5:.3f}:d=1.5[mu]')
fl.append('[vo][mu]amix=inputs=2:normalize=0,loudnorm=I=-15:TP=-1.5,aformat=channel_layouts=stereo[out]')
fl.append(f'[0:v]scale={W}:{H}:flags=lanczos,fps=30,format=yuv420p[vv]')
out='dia-'+os.environ.get('DIA','XX')+('-movil' if n=='v' else '-pc')+'.mp4'
subprocess.run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',';'.join(fl),'-map','[vv]','-map','[out]','-c:v','libx264','-preset','veryfast','-crf','21','-c:a','aac','-b:a','160k','-ar','44100','-movflags','+faststart','-t',f'{dur:.3f}',out],check=True)
print(out,dur)
