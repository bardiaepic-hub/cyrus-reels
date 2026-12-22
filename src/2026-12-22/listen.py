# Independent word check: transcribes an audio or video file phrase by phrase and in short groups with the offline Moonshine tiny-en model
# (pip install moonshine-voice==0.0.68, the model is inside the wheel). usage: listen.py file delay_offset
import sys,json,subprocess,re,numpy as np
from moonshine_voice import Transcriber, ModelArch, get_assets_path
import os
T=json.load(open("src/2026-12-22/timings.json"))["phrases"]; off=float(sys.argv[2])
x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",sys.argv[1],"-f","f32le","-ac","1","-ar","16000","-"],capture_output=True).stdout,np.float32)
tr=Transcriber(model_path=os.path.join(str(get_assets_path()),"tiny-en"),model_arch=ModelArch.TINY)
cl=lambda s:re.sub(r"[^a-z0-9' ]","",s.lower().replace("-"," ")).split()
def hear(a,b):
    s=x[int(max(0,a-off)*16000):int((b-off)*16000)]; s=np.concatenate([np.zeros(4000,np.float32),s,np.zeros(6000,np.float32)])
    return " ".join(l.text for l in tr.transcribe_without_streaming(s.tolist(),16000).lines)
ok=0
for t,a,b in T:
    h=hear(a-.08,b+.1); g=cl(h)==cl(t); ok+=g; print("OK  " if g else "DIFF",f"{a:6.2f}",t,"|",h)
print("exact",ok,"of",len(T)); print("--- groups")
k=0
while k<len(T): print(" / ".join(t for t,_,_ in T[k:k+3]),"=>",hear(T[k][1]-.08,T[min(k+2,len(T)-1)][2]+.1)); k+=3
