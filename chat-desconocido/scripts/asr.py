import json, subprocess, urllib.request, os, sys
K=os.environ['FISH_API_KEY']; g=json.load(open('dialogo.json')); out={}
for i in range(len(g)):
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'vt/{i:02d}.wav','-b:a','64k','/tmp/a.mp3'],check=True)
    r=subprocess.run(['curl','-s','-m','120','https://api.fish.audio/v1/asr','-H','Authorization: Bearer '+K,'-F','audio=@/tmp/a.mp3','--form-string','language=es','--form-string','ignore_timestamps=false'],capture_output=True,text=True)
    d=json.loads(r.stdout); out[i]=[[s['text'],round(s['start'],2),round(s['end'],2)] for s in d['segments']]
    print(i, d['text'])
json.dump(out,open('palabras.json','w'),ensure_ascii=False)
