# Volumen de la voz por cuadro (30 por segundo) -> env.json, para mover la boca del personaje
import json,numpy as np
from scipy.io import wavfile
sr,x=wavfile.read('voz.wav');x=x.astype(float);n=int(len(x)/sr*30);e=[float(np.sqrt((x[max(0,int(i/30*sr)-400):int(i/30*sr)+700]**2).mean())) for i in range(n)];m=np.percentile(e,92);json.dump([round(min(1,v/m),3) for v in e],open('env.json','w'))
