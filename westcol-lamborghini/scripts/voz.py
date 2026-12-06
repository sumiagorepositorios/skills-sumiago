import json,sys,os,subprocess,time,urllib.request
KEY=os.environ['FISH_API_KEY']; VOZ='bd35c17b29c54d3e9d2663863a28d212'
if not os.path.exists('frases.json'):
    json.dump([l.strip() for l in open('guion.txt',encoding='utf-8') if l.strip()],open('frases.json','w'),ensure_ascii=False)
P=json.load(open('frases.json'))
os.makedirs('voz',exist_ok=True)
for i,t in enumerate(P):
    out=f'voz/{i:02d}.mp3'
    if os.path.exists(out) and os.path.getsize(out)>2000: continue
    for intento in range(4):
        req=urllib.request.Request('https://api.fish.audio/v1/tts',data=json.dumps({'text':t,'reference_id':VOZ,'format':'mp3','latency':'normal'}).encode(),headers={'Authorization':'Bearer '+KEY,'Content-Type':'application/json','model':'s2.1-pro-free'})
        try:
            d=urllib.request.urlopen(req,timeout=120).read()
            if len(d)>2000: open(out,'wb').write(d); break
        except Exception as e: print(i,'err',e); time.sleep(3)
    dur=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',out],capture_output=True,text=True).stdout.strip()
    print(i,dur,len(t))
