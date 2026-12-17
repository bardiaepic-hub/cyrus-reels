# Decodes the exported MP4 and compares it phrase by phrase with the voice stem and the bed.
import subprocess, numpy as np, json
SR=16000
def dec(f,af=None):
    c=["ffmpeg","-v","error","-i",f]+(["-af",af] if af else [])+["-f","f32le","-ac","1","-ar",str(SR),"-"]; return np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.float32)
mix=dec("reels/2026-12-17.mp4"); vo=dec("src/2026-12-17/vo_tight.wav","adelay=200|200,loudnorm=I=-14:TP=-1.5"); bed=dec("src/2026-12-17/sfx.wav","volume=-17dB")
T=json.load(open("src/2026-12-17/timings.json"))["phrases"]
n=min(len(mix),len(vo)); xc=np.fft.irfft(np.fft.rfft(mix[:n],2*n)*np.conj(np.fft.rfft(vo[:n],2*n))); lag=int(np.argmax(xc)); lag=lag-2*n if lag>n else lag
print("len",len(mix)/SR,"global lag ms",lag/SR*1000,"peak dBFS",20*np.log10(np.abs(mix).max()),"clipped",int((np.abs(mix)>=.999).sum()))
bad=0; db=lambda x:20*np.log10(np.sqrt(np.mean(x**2))+1e-9)
for txt,a,b in T:
    i,j=int(a*SR),int(b*SR); v=vo[i:j]; m=mix[i+lag:j+lag]; be=bed[i:j]
    r=np.corrcoef(v,m)[0,1]; snr=db(v)-db(be); wps=len(txt.split())/(b-a); ok=r>.9 and snr>10 and db(m)>-32; bad+=not ok
    print("OK " if ok else "BAD",f"{a:6.2f} r={r:.3f} voice {db(v):6.1f}dB over bed {snr:5.1f}dB {wps:.1f}w/s {txt}")
print("failed:",bad)
