# Finds every spoken chunk in a raw render and transcribes it with the offline Moonshine model. usage: segs.py wav [noise_db] [min_gap]
import sys,subprocess,re,os,numpy as np
from moonshine_voice import Transcriber, ModelArch, get_assets_path
f=sys.argv[1]; nd=sys.argv[2] if len(sys.argv)>2 else "-38"; mg=sys.argv[3] if len(sys.argv)>3 else "0.14"
err=subprocess.run(["ffmpeg","-i",f,"-af",f"silencedetect=noise={nd}dB:d={mg}","-f","null","-"],capture_output=True,text=True).stderr
ss=[float(x) for x in re.findall(r"silence_start: ([\d.]+)",err)]; se=[float(x) for x in re.findall(r"silence_end: ([\d.]+)",err)]
x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-f","f32le","-ac","1","-ar","16000","-"],capture_output=True).stdout,np.float32)
tr=Transcriber(model_path=os.path.join(str(get_assets_path()),"tiny-en"),model_arch=ModelArch.TINY)
if ss and ss[0]<.02: ss=ss[1:]
else: se=[0]+se
for a,b in zip(se,ss):
    if int(b*16000)-int(a*16000)<10: continue
    s=np.concatenate([np.zeros(4000,np.float32),x[int(max(0,a-.08)*16000):int((b+.1)*16000)],np.zeros(6000,np.float32)])
    print(f"{a:.3f},{b:.3f}  pk {np.abs(x[int(a*16000):int(b*16000)]).max():.2f}  "+" ".join(l.text for l in tr.transcribe_without_streaming(s.tolist(),16000).lines))
