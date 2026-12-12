import json,os,sys,time,subprocess,urllib.request
key=os.environ['FISH_API_KEY']
L=json.load(open('guion.json'))
out='voz'; os.makedirs(out, exist_ok=True)
for i,l in enumerate(L):
    f=f'{out}/l{i:02d}.wav'
    if os.path.exists(f): continue
    body=json.dumps({"text":l["v"],"reference_id":"bd35c17b29c54d3e9d2663863a28d212","format":"wav","normalize":True}).encode()
    for a in range(6):
        try:
            r=urllib.request.Request('https://api.fish.audio/v1/tts',data=body,headers={'Authorization':'Bearer '+key,'Content-Type':'application/json','model':'s2.1-pro-free'})
            d=urllib.request.urlopen(r,timeout=120).read()
            open(f+'.raw','wb').write(d)
            subprocess.run(['ffmpeg','-v','error','-y','-i',f+'.raw','-af','silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse','-ar','44100','-ac','1',f],check=True)
            os.remove(f+'.raw'); print('ok',i,flush=True); break
        except Exception as e:
            print('retry',i,e,flush=True); time.sleep(9)
