# Trims long pauses in the Chatterbox render, writes vo_tight.wav plus timings.json (reel seconds, 0.2s mix delay included) and puts the line times into reel.html.
import subprocess, numpy as np, json, wave, os
SR=24000; D="src/2026-12-23/"; SP=1.0   # read at its own speed (no tempo change today)
rd=lambda f:np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f]+(["-af",f"rubberband=tempo={SP}:pitchq=quality:formant=preserved"] if SP!=1 else [])+["-f","f32le","-ac","1","-ar",str(SR),"-"],capture_output=True).stdout,np.float32)
F={"m":rd("tts/out/2026-12-23.wav"),"b":rd("tts/out/2026-12-23-b.wav")}  # b: retake for two lines
rms=lambda x:np.sqrt(np.mean(x**2))
# text, source, start, end, gap after (raw seconds)
P=[("This is Hugh.","m",.206,.914,.3),("He sells cheese.","m",1.377,2.344,.45),("Two days to Christmas.","m",3.177,4.129,.3),("And not one order.","m",4.600,6.126,.5),
("His QR code's on everything.","b",3.666,5.137,.25),("The window,","m",8.893,9.376,.2),("the flyers,","m",9.623,10.270,.2),("even his apron.","m",10.437,11.199,.5),
("So he scans it himself.","m",12.025,13.240,.3),("Page not found.","m",13.485,14.500,.55),("He changed his website.","m",15.636,16.665,.3),("The code still points at the old one.","m",16.985,18.621,.5),
("So people scan,","m",19.413,20.276,.2),("get nothing,","m",20.543,21.069,.2),("and order from The Big Cheese instead.","m",21.326,23.080,.55),("And then it got worse.","m",24.140,25.314,.55),
("The Big Cheese owner pops over.","m",27.136,28.553,.3),("And sticks his own code on Hugh's window.","m",28.926,30.858,.45),("Just helping, mate.","m",31.811,32.727,.55),
("That night, Hugh sorts it.","b",17.047,18.714,.3),("New codes,","m",35.899,36.540,.2),("straight to a proper order page.","m",36.745,38.335,.5),("Next morning, the orders won't stop.","m",39.401,41.447,.5),
("So Hugh pops over the road.","m",42.544,43.899,.25),("With a sticker.","m",44.190,44.846,.25),("Just helping, mate.","m",45.101,45.913,.55),("Printed a QR code?","m",47.071,48.213,.3),("Scan it yourself.","m",72.236,73.046,.5),("Follow Cyrus Digital.","m",74.124,75.540,0)]
exec(open(D+"fix.py").read()) if os.path.exists(D+"fix.py") else None
GR=[[[0],[1]],[[2],[3]],[[4],[5],[6],[7]],[[8],[9]],[[10],[11]],[[12],[13],[14]],[[15]],[[16],[17]],[[18]],[[19],[20,21]],[[22]],[[23],[24],[25]],[[26],[27]],[[28]]]
assert sorted(i for l in GR for g in l for i in g)==list(range(len(P)))
CUT={}
pad=.05; f=int(.02*SR); buf=np.zeros(int(80*SR),np.float32); pos=.1; tim=[]; lev=np.median([rms(F[s][int(a/SP*SR):int(b/SP*SR)]) for _,s,a,b,_ in P if s in F])
for txt,s,a,b,g in P:
    cuts=[c for c in CUT.get(s,[]) if a<c[0] and c[1]<b]; a/=SP;b/=SP; seg=F[s][int(max(0,a-pad)*SR):int((b+pad)*SR)].copy(); r=rms(seg); seg*=np.clip(lev/r,.75,1.5)
    for c0,c1 in cuts:
        i0,i1=int((c0/SP-a+pad)*SR),int((c1/SP-a+pad)*SR); q=int(.01*SR); l,r2=seg[:i0].copy(),seg[i1:].copy(); l[-q:]*=np.linspace(1,0,q); r2[:q]*=np.linspace(0,1,q); seg=np.concatenate([l,r2]); b-=(c1-c0)/SP
    seg[:f]*=np.linspace(0,1,f); seg[-f:]*=np.linspace(1,0,f)
    i=int(round((pos-pad)*SR)); buf[i:i+len(seg)]+=seg; tim.append((txt,round(pos+.2,3),round(pos+(b-a)+.2,3))); pos+=b-a+g*.88
x=buf[:int((tim[-1][2]-.2+.08)*SR)]; x=x*min(1,.89/np.abs(x).max())
w=wave.open(D+"vo_tight.wav","wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x,-1,1)*32767).astype("<i2").tobytes()); w.close()
SS=[[tim[g[0]][1] for g in l] for l in GR]; PT=[[a,b] for _,a,b in tim]
json.dump({"SS":SS,"VEND":tim[-1][2],"PT":PT,"phrases":tim},open(D+"timings.json","w"),indent=0)
h=D+"reel.html"; s=open(h).read(); a,b=s.index("/*SS*/"),s.index("/*SE*/")
s=s[:a]+f"/*SS*/let SS={json.dumps(SS)};\nlet PT={json.dumps(PT)};\nlet VEND={tim[-1][2]};"+s[b:]
open(h,"w").write(s); print("raw clipped",int((np.abs(F['m'])>=.999).sum()),"len",len(x)/SR,SS,tim[-1])
