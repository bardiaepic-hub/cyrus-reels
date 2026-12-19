# Transcribes one stretch of audio at five speeds and three paddings and counts what is heard. usage: vote.py file start:end [start:end ...]
import subprocess,os,sys,numpy as np
from collections import Counter
from moonshine_voice import Transcriber, ModelArch, get_assets_path
tr=Transcriber(model_path=os.path.join(str(get_assets_path()),"tiny-en"),model_arch=ModelArch.TINY)
for r in sys.argv[2:]:
    a,b=map(float,r.split(":")); c=Counter()
    for sp in (.85,.92,1,1.08,1.14):
        x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",sys.argv[1],"-af",f"atempo={sp}","-f","f32le","-ac","1","-ar","16000","-"],capture_output=True).stdout,np.float32)
        for pre in (.05,.12,.2):
            s=x[int(max(0,a-pre)/sp*16000):int((b+.12)/sp*16000)]; s=np.concatenate([np.zeros(4000,np.float32),s,np.zeros(6000,np.float32)])
            c[" ".join(l.text for l in tr.transcribe_without_streaming(s.tolist(),16000).lines)]+=1
    print(r,c.most_common())
