# Trims long pauses in the Chatterbox render, writes vo_tight.wav plus timings.json (reel seconds, 0.2s mix delay included) and puts the line times into reel.html.
import subprocess, numpy as np, json, wave, os
SR=24000; D="src/2026-12-22/"; SP=1.05   # the whole read is 5% quicker, same pitch
rd=lambda f:np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-af",f"rubberband=tempo={SP}:pitchq=quality:formant=preserved","-f","f32le","-ac","1","-ar",str(SR),"-"],capture_output=True).stdout,np.float32)
F={"m":rd("tts/out/2026-12-22.wav")}
if os.path.exists("tts/out/2026-12-22-b.wav"): F["b"]=rd("tts/out/2026-12-22-b.wav")
rms=lambda x:np.sqrt(np.mean(x**2))
# text, source, start, end, gap after (raw seconds)
P=[("This is Vic.","m",.262,.981,.3),("He fits burglar alarms.","b",6.680,8.000,.45),("Three days to Christmas,","m",3.406,4.513,.2),("and the phone's dead quiet.","m",4.887,6.237,.45),
("So he checks his own website.","m",7.105,8.638,.3),("Not secure.","m",8.914,9.995,.6),("People see that,","m",10.961,11.717,.2),("think it's a scam,","m",12.020,12.94,.2),("and ring Iron Gate Alarms instead.","m",13.04,15.069,.55),
("And then it got worse.","m",15.992,17.431,.55),("His own mum gets the warning.","m",19.572,20.883,.3),("She thinks someone's pretending to be him.","m",20.966,23.017,.45),
("So she books Iron Gate.","b",9.116,10.317,.3),("They're fitting her alarm right now.","m",25.667,27.569,.5),("Morning, Vic.","m",28.294,28.838,.3),("Your mum's very safe now.","m",29.093,30.402,.55),
("That night, he sorts it.","m",31.317,32.480,.32),("Padlock on,","m",32.895,33.521,.22),("warning gone,","m",33.779,34.421,.22),("and a big book now button.","m",34.706,36.005,.5),
("Next morning, the bookings start rolling in.","m",37.174,39.301,.45),("Then at three in the morning,","m",40.231,41.724,.2),("his mum's new alarm goes off.","m",41.887,43.480,.3),("And won't stop.","m",43.732,44.543,.55),
("Guess who she rings.","m",45.487,46.615,.32),("Not Iron Gate.","m",46.848,47.928,.6),("Does your website say not secure?","m",48.951,50.903,.3),("Go and check.","m",51.376,52.194,.5),("Follow Cyrus Digital.","m",53.061,54.398,0)]
exec(open(D+"fix.py").read()) if os.path.exists(D+"fix.py") else None
GR=[[[0],[1]],[[2,3]],[[4],[5]],[[6,7,8]],[[9]],[[10],[11]],[[12],[13]],[[14],[15]],[[16],[17,18,19]],[[20]],[[21,22],[23]],[[24],[25]],[[26],[27]],[[28]]]
assert sorted(i for l in GR for g in l for i in g)==list(range(len(P)))
CUT={"m":[(40.50,40.70)]}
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
