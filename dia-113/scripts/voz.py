import json,subprocess,os,re,sys
K=os.environ['FISH_API_KEY']
L=json.load(open('guion.json'))
def d(f): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
tot=0
for i,t in enumerate(L):
    f=f'l{i}.wav'
    if not os.path.exists(f):
        for k in range(5):
            c=subprocess.run(['curl','-s','-o','r.wav','-w','%{http_code}','-X','POST','https://api.fish.audio/v1/tts','-H',f'Authorization: Bearer {K}','-H','Content-Type: application/json','-H','model: '+os.environ.get('FISH_MODEL','s1'),'-d',json.dumps({"text":t,"reference_id":"bd35c17b29c54d3e9d2663863a28d212","format":"wav","normalize":True})],capture_output=True,text=True).stdout
            if c=='200':break
            import time;time.sleep(4)
        assert c=='200',c
        subprocess.run(['ffmpeg','-v','error','-y','-i','r.wav','-af','silenceremove=start_periods=1:start_threshold=-42dB,areverse,silenceremove=start_periods=1:start_threshold=-42dB,areverse,loudnorm=I=-16:TP=-1.5,aresample=44100','-ac','1',f],check=True)
    a=subprocess.run(['curl','-s','-X','POST','https://api.fish.audio/v1/asr','-H',f'Authorization: Bearer {K}','-F',f'audio=@{f}','-F','language=es','-F','ignore_timestamps=false'],capture_output=True,text=True).stdout
    j=json.loads(a);json.dump(j,open(f'a{i}.json','w'),ensure_ascii=False)
    tot+=d(f);print(i,round(d(f),2),len(j['segments']),j['text'])
print(tot)
print(json.load(open('a0.json'))['segments'][:4])
