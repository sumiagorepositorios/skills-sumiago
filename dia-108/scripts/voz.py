# Genera la voz de cada escena con Fish Audio. Clave en la variable FISH_API_KEY (nunca en un archivo).
# Uso: python3 voz.py [velocidad]   (107 usa 1.2, 108 usa 1.25)
import json,os,subprocess,sys,time,urllib.request
K=os.environ['FISH_API_KEY']; V=os.environ.get('FISH_VOICE_ID','bd35c17b29c54d3e9d2663863a28d212'); M=os.environ.get('FISH_MODEL','s2.1-pro-free')
VEL=sys.argv[1] if len(sys.argv)>1 else '1.2'
F='silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse'
os.makedirs('voz',exist_ok=True); os.makedirs('vz',exist_ok=True)
for g in json.load(open('guion.json')):
    out=f"voz/{g['k']}.wav"
    if not os.path.exists(out):
        for _ in range(6):
            r=urllib.request.Request('https://api.fish.audio/v1/tts',data=json.dumps({'text':g['text'],'reference_id':V,'format':'wav','normalize':True}).encode(),headers={'Authorization':'Bearer '+K,'Content-Type':'application/json','model':M})
            try: open(out+'.raw','wb').write(urllib.request.urlopen(r,timeout=120).read()); break
            except Exception as e: print('reintento',g['k'],e); time.sleep(9)
        subprocess.run(['ffmpeg','-v','error','-y','-i',out+'.raw','-af',F,'-ar','44100',out],check=True); os.remove(out+'.raw')
    subprocess.run(['ffmpeg','-v','error','-y','-i',out,'-af','atempo='+VEL,f"vz/{g['k']}.wav"],check=True); print('ok',g['k'])
