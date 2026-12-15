# Trims long pauses in the Chatterbox render and writes vo_tight.wav plus timings.json (reel seconds, 0.2s mix delay included).
import subprocess, numpy as np, json, wave
SR=24000
rd=lambda f:np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-f","f32le","-ac","1","-ar",str(SR),"-"],capture_output=True).stdout,np.float32)
raw,raw2=rd("tts/out/2026-12-15.wav"),rd("tts/out/2026-12-15-b.wav")
# Retakes (tts/out/2026-12-15-b.wav): the first render swallowed the end of "month" and blurred "answers".
RE={"Employee of the month.":(6.491,7.79),"Now it answers at midnight.":(18.131,19.418),"And it takes the order.":(19.737,20.954)}
rms=lambda x:np.sqrt(np.mean(x**2))
P=[("This is Stan.",.2635,.961,0),("He runs a toy shop.",1.3216,2.285,1),("Ten days to Christmas.",2.991,4.275,0),("And not one customer.",4.652,6.103,1),
("So he tries the chatbot on his own website.",7.052,9.307,1),("Got any train sets?",10.321,11.40,0),("Try Big Top Toys, it says.",11.735,13.418,1),
("His own chatbot.",14.51,15.574,0),("Nobody ever told it what he sells.",16.04,17.707,1),("So it sends every customer to his rival.",18.40,20.356,2),
("And then it got worse.",21.411,22.355,2),("The Big Top owner pops in.",23.247,24.86,0),("With a certificate.",25.208,26.083,1),("Employee of the month.",26.84,27.92,0),
("For the chatbot.",28.31,29.25,2),("That night, Stan sorts it.",30.176,31.77,0),("He teaches it his toys.",32.132,33.502,0),("And his prices.",34.0125,35.1145,1),
("Now it answers at midnight.",36.276,37.636,0),("And it takes the order.",38.033,38.953,1),("Next morning, the orders won't stop.",39.70,41.657,1),
("Then Big Top's owner messages it.",42.465,44.192,0),("Send me one more customer?",44.7275,46.0,1),("Sorry.",46.856,47.189,0),("I work for Stan.",47.491,48.421,2),
("Got a chatbot?",49.455,50.18,0),("Ask it what you sell.",50.559,51.625,1),("Follow Cyrus Digital.",52.402,53.509,0)]
LINES=[2,2,1,2,2,1,1,2,2,3,2,1,2,2,2,1]
gap={0:.24,1:.33,2:.45}; pad=.06; f=int(.02*SR)
out=[np.zeros(int(.12*SR),np.float32)]; n=len(out[0]); tim=[]
for i,(txt,a,b,g) in enumerate(P):
    seg=raw[int((a-pad)*SR):int((b+pad)*SR)].copy()
    if txt in RE: c,e=RE[txt]; r=raw2[int((c-pad)*SR):int((e+pad)*SR)].copy(); seg=r*min(rms(seg)/rms(r),.95/np.abs(r).max())
    seg[:f]*=np.linspace(0,1,f); seg[-f:]*=np.linspace(1,0,f)
    tim.append((txt,round(n/SR+pad+.2,3),round((n+len(seg))/SR-pad+.2,3))); out.append(seg); n+=len(seg)
    nxt=P[i+1][1]-b if i+1<len(P) else .5
    z=np.zeros(int(max(0,min(gap[g],nxt)-2*pad)*SR),np.float32); out.append(z); n+=len(z)
x=np.concatenate(out)*10**(-1/20)
w=wave.open("src/2026-12-15/vo_tight.wav","wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x,-1,1)*32767).astype("<i2").tobytes()); w.close()
SS=[]; k=0
for c in LINES: SS.append([tim[j][1] for j in range(k,k+c)]); k+=c
json.dump({"SS":SS,"VEND":tim[-1][2],"phrases":tim},open("src/2026-12-15/timings.json","w"),indent=0)
h="src/2026-12-15/reel.html"; s=open(h).read(); a,b=s.index("/*SS*/"),s.index("/*SE*/")
s=s[:a]+f"/*SS*/let SS={json.dumps(SS)};\nlet VEND={tim[-1][2]};"+s[b:]; open(h,"w").write(s)
print(len(x)/SR, SS, tim[-1])
