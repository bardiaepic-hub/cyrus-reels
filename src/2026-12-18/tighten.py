# Trims long pauses in the Chatterbox render, writes vo_tight.wav plus timings.json (reel seconds, 0.2s mix delay included) and puts the line times into reel.html.
import subprocess, numpy as np, json, wave, os
SR=24000; D="src/2026-12-18/"
rd=lambda f:np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-f","f32le","-ac","1","-ar",str(SR),"-"],capture_output=True).stdout,np.float32)
raw=rd("tts/out/2026-12-18.wav"); raw2=rd("tts/out/2026-12-18-b.wav") if os.path.exists("tts/out/2026-12-18-b.wav") else None
# Cleaner takes from the retake render (tts/out/2026-12-18-b.wav), level matched to the phrase they replace.
RE={"This is Pam.":(.222,1.22),"Then the app turns up.":(7.775,8.94)}
rms=lambda x:np.sqrt(np.mean(x**2))
P=[("This is Pam.",.251,1.176,0),("Her pies fly out the door.",1.797,3.175,1),("But every order comes through a delivery app.",4.164,6.181,1),("And the app wants a slice.",6.653,8.084,1),
("Then a slice of the next one.",8.872,10.607,2),("So she sells out every night.",11.417,12.856,1),("And she's still skint.",13.209,14.296,2),("And then it got worse.",15.136,16.286,2),
("The app messages Keith, her best customer.",59.051,61.297,1),("Bored of Pam's?",61.865,62.727,0),("Try Crust and Co.",63.035,64.166,2),("Next day, he's right outside her shop.",23.052,25.066,0),("Eating their pie.",25.437,26.33,2),
("It was half price, Pam.",27.42,29.197,3),("That night, Pam sorts it.",30.316,31.716,0),("Her own website.",32.071,32.986,0),("People order straight from her.",33.32,34.606,1),
("Now she keeps the whole pie.",35.462,36.981,1),("And Keith's first in the queue.",37.424,39.226,2),("Then the app turns up.",40.187,41.301,0),("Can I have a slice?",41.635,42.52,3),
("Course you can, love.",67.673,68.492,0),("That's four pounds fifty.",68.811,69.914,3),("Selling through an app?",46.81,47.707,0),("Check what it takes.",48.078,49.027,1),("Follow Cyrus Digital.",49.93,51.248,0)]
LINES=[2,2,1,2,1,3,2,1,3,2,2,2,2,1]; assert sum(LINES)==len(P)
gap={0:.26,1:.36,2:.48,3:.66}; pad=.06; f=int(.02*SR)
out=[np.zeros(int(.1*SR),np.float32)]; n=len(out[0]); tim=[]
for i,(txt,a,b,g) in enumerate(P):
    seg=raw[int(max(0,a-pad)*SR):int((b+pad)*SR)].copy()
    if txt in RE: c,d=RE[txt]; q=raw2[int((c-pad)*SR):int((d+pad)*SR)].copy(); seg=q*rms(seg)/rms(q)
    seg[:f]*=np.linspace(0,1,f); seg[-f:]*=np.linspace(1,0,f)
    tim.append((txt,round(n/SR+pad+.2,3),round((n+len(seg))/SR-pad+.2,3))); out.append(seg); n+=len(seg)
    z=np.zeros(int(max(0,gap[g]-2*pad)*SR),np.float32); out.append(z); n+=len(z)
x=np.concatenate(out); x=x*min(1,.89/np.abs(x).max())
w=wave.open(D+"vo_tight.wav","wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x,-1,1)*32767).astype("<i2").tobytes()); w.close()
SS=[]; k=0
for c in LINES: SS.append([tim[j][1] for j in range(k,k+c)]); k+=c
json.dump({"SS":SS,"VEND":tim[-1][2],"phrases":tim},open(D+"timings.json","w"),indent=0)
h=D+"reel.html"; s=open(h).read(); a,b=s.index("/*SS*/"),s.index("/*SE*/")
s=s[:a]+f"/*SS*/let SS={json.dumps(SS)};\nlet VEND={tim[-1][2]};"+s[b:]
open(h,"w").write(s); print("raw peak",np.abs(raw).max(),"clipped",int((np.abs(raw)>=.999).sum()),"len",len(x)/SR,SS,tim[-1])
