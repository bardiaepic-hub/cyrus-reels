# Trims long pauses in the Chatterbox render, writes vo_tight.wav plus timings.json (reel seconds, 0.2s mix delay included) and puts the line times into reel.html.
import subprocess, numpy as np, json, wave, os, sys
SR=24000; D="src/2026-12-21/"; SP=1.06   # the whole read is 6% quicker, same pitch
rd=lambda f:np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-af",f"rubberband=tempo={SP}:pitchq=quality:formant=preserved","-f","f32le","-ac","1","-ar",str(SR),"-"],capture_output=True).stdout,np.float32)
F={"m":rd("tts/out/2026-12-21.wav")}
if os.path.exists("tts/out/2026-12-21-b.wav"): F["b"]=rd("tts/out/2026-12-21-b.wav")
rms=lambda x:np.sqrt(np.mean(x**2))
# text, source, start, end, gap after
P=[("This is Nell.","m",.403,1.153,.34),("She makes gingerbread houses.","m",1.455,2.924,.45),("It's four days to Christmas.","m",3.773,5.378,.3),("And not one order.","m",5.728,7.257,.45),
("Then she finds a folder on her phone.","m",8.145,9.817,.22),("Message requests.","m",10.006,10.949,.5),("She's never opened it.","m",11.669,12.796,.42),("And they're all in there.","m",13.111,14.041,.6),
("Forty customers, waiting for a reply.","m",14.978,17.230,.42),("This bloke's been here since Easter.","m",17.547,18.996,.6),("And then it got worse.","m",19.907,21.136,.55),
("Someone's serving them.","m",22.097,23.543,.32),("It's her rival, from Sugar Lane.","m",24.060,25.939,.5),("Lovely queue, Nell.","m",26.797,27.849,.32),("Mind if I take it?","m",28.080,28.954,.75),
("That night, she answers every single one.","m",30.253,32.500,.34),("Then she puts up a proper order page.","m",33.116,35.096,.55),("Next morning, the oven doesn't stop.","m",36.017,38.097,.48),
("Then one more request pops up.","m",38.985,40.526,.34),("It's Sugar Lane.","b",18.271,19.273,.48),("We've sold out.","m",42.634,43.368,.28),("Can you make me fifty?","m",43.644,44.605,.55),
("Of course she can.","b",.271,1.007,.35),("She'll get back to him.","m",46.38,47.304,.5),("After Easter.","m",47.565,48.501,.85),
("Sell on social media?","m",49.444,50.662,.32),("Check your message requests.","m",50.999,52.650,.45),("Follow Cyrus Digital.","m",53.673,54.846,0)]
exec(open(D+"fix.py").read()) if os.path.exists(D+"fix.py") else None
LINES=[2,2,2,2,2,1,2,2,2,1,2,2,3,2,1]; assert sum(LINES)==len(P)
CUT={}
pad=.05; f=int(.02*SR); buf=np.zeros(int(80*SR),np.float32); pos=.1; tim=[]; lev=np.median([rms(F[s][int(a/SP*SR):int(b/SP*SR)]) for _,s,a,b,_ in P if s in F])
for txt,s,a,b,g in P:
    pass
    cuts=[c for c in CUT.get(s,[]) if a<c[0] and c[1]<b]; a/=SP;b/=SP; seg=F[s][int(max(0,a-pad)*SR):int((b+pad)*SR)].copy(); r=rms(seg); seg*=np.clip(lev/r,.75,1.5)
    for c0,c1 in cuts:
        i0,i1=int((c0/SP-a+pad)*SR),int((c1/SP-a+pad)*SR); q=int(.01*SR); l,r2=seg[:i0].copy(),seg[i1:].copy(); l[-q:]*=np.linspace(1,0,q); r2[:q]*=np.linspace(0,1,q); seg=np.concatenate([l,r2]); b-=(c1-c0)/SP
    seg[:f]*=np.linspace(0,1,f); seg[-f:]*=np.linspace(1,0,f)
    i=int(round((pos-pad)*SR)); buf[i:i+len(seg)]+=seg; tim.append((txt,round(pos+.2,3),round(pos+(b-a)+.2,3))); pos+=b-a+g*.88
x=buf[:int((tim[-1][2]-.2+.08)*SR)]; x=x*min(1,.89/np.abs(x).max())
w=wave.open(D+"vo_tight.wav","wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x,-1,1)*32767).astype("<i2").tobytes()); w.close()
SS=[]; k=0
for c in LINES: SS.append([tim[j][1] for j in range(k,k+c)]); k+=c
json.dump({"SS":SS,"VEND":tim[-1][2],"phrases":tim},open(D+"timings.json","w"),indent=0)
h=D+"reel.html"; s=open(h).read(); a,b=s.index("/*SS*/"),s.index("/*SE*/")
s=s[:a]+f"/*SS*/let SS={json.dumps(SS)};\nlet VEND={tim[-1][2]};"+s[b:]
open(h,"w").write(s); print("raw clipped",int((np.abs(F['m'])>=.999).sum()),"len",len(x)/SR,SS,tim[-1])
