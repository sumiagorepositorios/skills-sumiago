import json,subprocess,os
K=os.environ.get('FISH_API_KEY','')
L=["Un papá le limpia el camino a su hijo. El otro lo deja tropezar. ¿Cuál de los dos va a salir adelante?",
"A los cinco, el de arriba oye: Tranquilo, yo te la quito. El de abajo oye: ¡Arriba, campeón, tú puedes!",
"A los doce, el primero no conoce ni una caída. El segundo lleva seis... ¡pero se levanta cada vez más rápido!",
"Llegan los dieciocho. El primero tropieza una sola vez, y ahí se queda: Papá, ¿y ahora qué hago?",
"El segundo salta la piedra, y sigue solo: ¡Mírame, papá, ya puedo!",
"¿Y sabes qué? Para los dos casos hay solución. Se llama Sumiago, la red social de negocios.",
"Aquí, tú y tu hijo aprenden marketing digital con inteligencia artificial. ¡Juntos, en familia!",
"Toman una foto, crean el anuncio, y venden en el Marketplace lo que ya no usan, o lo que hacen en casa.",
"¿Tiene entre doce y diecisiete años? Crea tú primero tu cuenta, firma el permiso que está en su perfil, y súbanlo con su documento. ¡Y listo!",
"Tu hijo aprende a emprender, tú lo acompañas, y el negocio es de toda la familia.",
"¿Qué esperas? Comenta Sumiago, o entra al enlace de mi perfil, y comiencen hoy, ¡tú y tus hijos!"]
def d(f): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
if __name__=='__main__':
  tot=0
  for i,t in enumerate(L):
    f=f'l{i}.wav'
    if not os.path.exists(f):
        for k in range(4):
            c=subprocess.run(['curl','-s','-o','r.wav','-w','%{http_code}','-X','POST','https://api.fish.audio/v1/tts','-H',f'Authorization: Bearer {K}','-H','Content-Type: application/json','-H','model: s1','-d',json.dumps({"text":t,"reference_id":"bd35c17b29c54d3e9d2663863a28d212","format":"wav","normalize":True})],capture_output=True,text=True).stdout
            if c=='200':break
        assert c=='200',(c,open('r.wav','rb').read()[:300])
        subprocess.run(['ffmpeg','-v','error','-y','-i','r.wav','-af','silenceremove=start_periods=1:start_threshold=-42dB,areverse,silenceremove=start_periods=1:start_threshold=-42dB,areverse,loudnorm=I=-16:TP=-1.5,aresample=44100','-ac','1',f],check=True)
        a=subprocess.run(['curl','-s','-X','POST','https://api.fish.audio/v1/asr','-H',f'Authorization: Bearer {K}','-F',f'audio=@{f}','-F','language=es','-F','ignore_timestamps=false'],capture_output=True,text=True).stdout
        json.dump(json.loads(a),open(f'a{i}.json','w'),ensure_ascii=False)
    j=json.load(open(f'a{i}.json'));tot+=d(f);print(i,round(d(f),2),len(j['segments']),j['text'])
  print(tot)
