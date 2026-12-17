# Trims long pauses in the Chatterbox render, writes vo_tight.wav plus timings.json (reel seconds, 0.2s mix delay included) and puts the line times into reel.html.
import subprocess, numpy as np, json, wave
SR=24000; D="src/2026-12-17/"
rd=lambda f:np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-f","f32le","-ac","1","-ar",str(SR),"-"],capture_output=True).stdout,np.float32)
raw,raw2=rd("tts/out/2026-12-17.wav"),rd("tts/out/2026-12-17-b.wav")
# Cleaner takes from the retake render (tts/out/2026-12-17-b.wav), level matched to the phrase they replace.
RE={"That night, Ted sorts the ad.":(.37,2.12),"Garden moles only.":(2.54,3.86),"And a page full of lawns.":(4.33,5.71),"Paying for Google ads?":(19.85,21.23),"Look at what people are typing.":(21.65,22.92)}
rms=lambda x:np.sqrt(np.mean(x**2))
P=[("This is Ted.",.256,1.17,0),("He gets moles out of lawns.",1.631,3.12,1),("So he pays for a Google ad.",3.886,5.338,0),("Mole removal, it says.",5.87,7.444,1),
("And his phone goes mad.",8.43,9.71,0),("First one's a photo.",10.054,10.928,0),("Of a shoulder.",11.21,11.86,1),("Then a chin.",12.78,13.33,0),("Then somebody's big toe.",13.767,15.15,1),
("Wrong moles.",16.13,16.94,0),("And he pays for every click.",17.293,18.773,2),("And then it got weird.",19.63,20.71,2),("The skin clinic rings him.",21.778,23.22,1),
("We've got your customers here, mate.",24.25,25.82,0),("One's brought his lawn.",26.16,27.27,3),("That night, Ted sorts the ad.",28.165,29.99,0),("Garden moles only.",30.32,31.54,0),("And a page full of lawns.",31.905,33.16,1),
("Next morning, it's the right moles.",34.085,35.9,0),("Job after job.",36.11,37.09,1),("Then the doctor from the clinic turns up.",38.0,39.765,0),("Her garden's wrecked.",40.065,41.165,3),("Paying for Google ads?",42.24,43.41,0),("Look at what people are typing.",43.85,45.17,1),("Follow Cyrus Digital.",46.03,47.42,0)]
LINES=[2,2,3,2,2,1,1,2,3,2,2,2,1]; assert sum(LINES)==len(P)
gap={0:.26,1:.4,2:.5,3:.7}; pad=.06; f=int(.02*SR)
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
