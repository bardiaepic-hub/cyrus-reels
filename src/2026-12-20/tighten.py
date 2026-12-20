# Trims long pauses in the Chatterbox render, writes vo_tight.wav plus timings.json (reel seconds, 0.2s mix delay included) and puts the line times into reel.html.
import subprocess, numpy as np, json, wave, os, sys
SR=24000; D="src/2026-12-20/"; SP=1.07   # the whole read is 7% quicker, same pitch
rd=lambda f:np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-af",f"rubberband=tempo={SP}:pitchq=quality:formant=preserved","-f","f32le","-ac","1","-ar",str(SR),"-"],capture_output=True).stdout,np.float32)
F={"m":rd("tts/out/2026-12-20.wav")}
if os.path.exists("tts/out/2026-12-20-b.wav"): F["b"]=rd("tts/out/2026-12-20-b.wav")
rms=lambda x:np.sqrt(np.mean(x**2))
# five lines come from the spare takes at the end of the same render because they read clearer
# text, source, start, end, gap after
P=[("This is Barney.","m",.256,1.227,.34),("He sweeps chimneys.","m",60.407,61.438,.42),("It's December, his busiest month.","m",3.637,5.467,.2),("And nobody's booked.","m",5.916,6.927,.42),
("So he sends himself an email, to test it.","m",7.766,10.385,.24),("And he gets a reply.","m",10.903,12.183,.4),("I'm on holiday!","m",13.039,13.829,.26),("Back in June.","m",63.577,64.279,.42),
("He came home in June.","m",15.629,16.728,.26),("His email never did.","m",17.096,18.638,.55),("So every customer gets told he's at the beach.","m",20.342-.672,22.424,.4),
("And they all book Top Hat Sweeps instead.","m",23.188,25.609,.45),("And then it got worse.","m",26.358,27.909,.5),("A postcard turns up.","m",28.689,29.764,.3),("It's from Top Hat.","m",30.181,31.071,.5),
("Lovely here, Barney.","m",31.955,33.026,.22),("Your customers paid for it.","m",33.261,34.468,.6),("That night, he switches it off.","m",35.389,37.023,.26),("And he puts up a proper booking page.","m",37.366,39.159,.48),
("Next morning, the phone won't stop.","m",40.047,42.078,.42),("And guess whose customers they are?","m",42.888,44.606,.28),("Top Hat's.","m",73.071,73.682,.3),("He's still on the beach.","m",45.721,46.77,.5),
("So Barney sends a postcard back.","m",47.727,49.484,.34),("Freezing here.","m",78.1,78.929,.3),("Fully booked.","m",79.146,79.767,.6),
("Have you been on holiday this year?","b",.223,1.73,.3),("Check your auto reply.","m",54.151,55.447,.36),("Follow Cyrus Digital.","m",56.263,57.698,0)]
exec(open(D+"fix.py").read()) if os.path.exists(D+"fix.py") else None
LINES=[2,2,2,2,2,1,1,1,2,2,2,1,3,3,2,1]; assert sum(LINES)==len(P)
CUT={'m':[(20.02,20.29),(9.52,9.70),(35.92,36.06)]}   # long breaths inside a phrase, taken out (seconds in the raw render)
pad=.05; f=int(.02*SR); buf=np.zeros(int(80*SR),np.float32); pos=.1; tim=[]; lev=np.median([rms(F[s][int(a/SP*SR):int(b/SP*SR)]) for _,s,a,b,_ in P if s in F])
for txt,s,a,b,g in P:
    if s not in F: s,a,b="m",52.661,53.788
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
