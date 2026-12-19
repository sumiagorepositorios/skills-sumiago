# Genera las voces en Fish Audio con los tiempos de cada palabra. Clave en FISH_API_KEY.
import json,os,sys,base64,subprocess,requests
G=json.load(open('guion.json'));K=os.environ['FISH_API_KEY'];M=os.environ.get('FISH_MODEL','s2.1-pro-free')
def tts(txt,v,out):
    if os.path.exists(out+'.json'):return
    for _ in range(4):
        r=requests.post('https://api.fish.audio/v1/tts/stream/with-timestamp',headers={'Authorization':'Bearer '+K,'model':M},json={'text':txt,'reference_id':v,'format':'mp3'},timeout=240)
        r.encoding='utf-8';a=b'';segs=[]
        for l in r.text.splitlines():
            if not l.startswith('data:'):continue
            try:d=json.loads(l[5:])
            except ValueError:continue
            a+=base64.b64decode(d.get('audio_base64') or '')
            al=d.get('alignment')
            if al:segs=[x for x in segs if x['c']!=d.get('chunk_seq')]+[dict(w=s['text'],a=s['start']+d['chunk_audio_offset_sec'],b=s['end']+d['chunk_audio_offset_sec'],c=d.get('chunk_seq')) for s in al['segments']]
        if r.ok and len(a)>4000 and segs:break
        print('reintento',r.status_code,r.text[:150])
    open(out+'.mp3','wb').write(a);json.dump(segs,open(out+'.json','w'),ensure_ascii=False)
    print(out,round(segs[-1]['b'],2),'s')
if __name__=='__main__':
    os.makedirs('voz',exist_ok=True)
    nar=' '.join(t for _,q,t in G['lineas'] if q=='N')
    tts(nar,G['voces']['N'],'voz/N')           # una sola toma: el mismo tono en todo el video
    for c,q,t in G['lineas']:
        if q!='N':tts(t,G['voces'][q],'voz/'+c)
