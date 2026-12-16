# Trims long pauses in the Chatterbox render, writes vo_tight.wav plus timings.json (reel seconds, 0.2s mix delay included) and puts the line times into reel.html.
import subprocess, numpy as np, json, wave
SR=24000; D="src/2026-12-16/"
rd=lambda f:np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-f","f32le","-ac","1","-ar",str(SR),"-"],capture_output=True).stdout,np.float32)
raw,raw2=rd("tts/out/2026-12-16.wav"),rd("tts/out/2026-12-16-b.wav")
rms=lambda x:np.sqrt(np.mean(x**2))
# Retakes (tts/out/2026-12-16-b.wav) for two lines the first render blurred. "Dave pats his knee" keeps the first "Dave" and takes
# "pats his knee" from the retake, joined in the silent gap before the p.
RE={"And then it got worse.":(4.205,5.375),"Nick pats his knee.":(8.159,9.174)}
P=[("This is Nick.",.172,1.022,0),("Every December, he's Santa.",1.36,2.879,1),("Office parties.",3.519,4.31,0),("School fairs.",4.622,5.325,0),("All booked in one little notebook.",5.688,7.29,1),
("And he leaves it in his pocket.",8.343,9.603,0),("On wash day.",9.77,10.42,1),("Forty minutes later?",11.492,12.451,0),("Pink mush.",12.851,13.512,0),("Every name and every date, gone.",13.871,16.093,1),
("So he misses a party.",17.143,18.404,0),("And they ring Santa Dave instead.",18.684,20.541,2),("And then it got worse.",21.404,22.625,2),("Nick finds the next party.",23.604,25.377,0),("But there's already a Santa.",25.91,27.225,0),("It's Dave.",27.571,28.207,1),
("Dave pats his knee.",29.155,30.09,0),("So, what would you like for Christmas?",30.431,32.168,3),("That night, Nick sorts it.",33.145,35.091,0),("A proper booking page.",35.395,36.868,0),("And every job's on his phone.",37.146,38.795,1),
("By the weekend, he's fully booked.",39.648,41.503,1),("Then Dave turns up.",42.259,43.242,0),("His notebook went in the wash too.",43.524,45.067,1),("Nick pats his knee.",45.982,46.873,0),("What would you like for Christmas, Dave?",47.283,49.045,2),
("A booking page, please.",49.844,50.894,2),("Bookings in a notebook?",51.843,52.991,0),("Check your pockets.",53.392,54.242,1),("Follow Cyrus Digital.",55.013,56.587,0)]
LINES=[2,3,2,3,2,1,3,2,3,1,2,2,1,2,1]; assert sum(LINES)==len(P)
gap={0:.2,1:.28,2:.38,3:.52}; pad=.06; f=int(.02*SR)
out=[np.zeros(int(.1*SR),np.float32)]; n=len(out[0]); tim=[]
for i,(txt,a,b,g) in enumerate(P):
    seg=raw[int(max(0,a-pad)*SR):int((b+pad)*SR)].copy()
    if txt in RE: c,d=RE[txt]; r=raw2[int((c-pad)*SR):int((d+pad)*SR)].copy(); seg=r*rms(seg)/rms(r)
    if txt=="Dave pats his knee.": r=raw2[int(6.625*SR):int((7.36+pad)*SR)]*10**(3/20); seg=np.concatenate([raw[int((a-pad)*SR):int(29.44*SR)],r])
    seg[:f]*=np.linspace(0,1,f); seg[-f:]*=np.linspace(1,0,f)
    tim.append((txt,round(n/SR+pad+.2,3),round((n+len(seg))/SR-pad+.2,3))); out.append(seg); n+=len(seg)
    nxt=P[i+1][1]-b if i+1<len(P) else .5
    g=gap[g] if txt!="And he leaves it in his pocket." else .24
    z=np.zeros(int(max(0,g-2*pad)*SR),np.float32); out.append(z); n+=len(z)
x=np.concatenate(out); x=x*min(1,.89/np.abs(x).max())
w=wave.open(D+"vo_tight.wav","wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x,-1,1)*32767).astype("<i2").tobytes()); w.close()
SS=[]; k=0
for c in LINES: SS.append([tim[j][1] for j in range(k,k+c)]); k+=c
json.dump({"SS":SS,"VEND":tim[-1][2],"phrases":tim},open(D+"timings.json","w"),indent=0)
h=D+"reel.html"; s=open(h).read(); a,b=s.index("/*SS*/"),s.index("/*SE*/")
s=s[:a]+f"/*SS*/let SS={json.dumps(SS)};\nlet VEND={tim[-1][2]};"+s[b:]; s=s.replace("line-height:1.06;letter-spacing:-.035em;color:#fff;z-index:20}","line-height:1.06;letter-spacing:-.035em;color:#fff;z-index:20;text-wrap:balance}")
open(h,"w").write(s); print("raw peak",np.abs(raw).max(),"len",len(x)/SR,SS,tim[-1])
