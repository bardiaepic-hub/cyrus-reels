# Transcribes given stretches of a file with the offline Moonshine tiny-en model. usage: hear.py file a:b [a:b ...]
import sys,subprocess,os,numpy as np
from moonshine_voice import Transcriber, ModelArch, get_assets_path
tr=Transcriber(model_path=os.path.join(str(get_assets_path()),"tiny-en"),model_arch=ModelArch.TINY)
x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",sys.argv[1],"-f","f32le","-ac","1","-ar","16000","-"],capture_output=True).stdout,np.float32)
for r in sys.argv[2:]:
    a,b=map(float,r.split(":")); s=np.concatenate([np.zeros(4000,np.float32),x[int(a*16000):int(b*16000)],np.zeros(6000,np.float32)])
    print(r," ".join(l.text for l in tr.transcribe_without_streaming(s.tolist(),16000).lines))
