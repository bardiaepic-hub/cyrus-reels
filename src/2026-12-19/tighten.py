# Trims long pauses in the Chatterbox render, sets the rap on a 120 bpm beat, writes vo_tight.wav plus timings.json (reel seconds, 0.2s mix delay included) and puts the line times into reel.html.
import subprocess, numpy as np, json, wave
SR=24000; D="src/2026-12-19/"; BEAT=.5; SP=1.08   # the whole read is 8% quicker, same pitch
raw=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i","tts/out/2026-12-19.wav","-af",f"rubberband=tempo={SP}:pitchq=quality:formant=preserved","-f","f32le","-ac","1","-ar",str(SR),"-"],capture_output=True).stdout,np.float32)
rd=lambda f:np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-f","f32le","-ac","1","-ar",str(SR),"-"],capture_output=True).stdout,np.float32)
# phrases kept at their own speed because they read clearer that way: the mic line from the retake render, the spell check line from the main one. Level matched.
OV={"They hand her the mic.":(rd("tts/out/2026-12-19-b.wav"),13.153,14.126),"Spell check won't catch that one.":(rd("tts/out/2026-12-19.wav"),54.096,55.751)}
rms=lambda x:np.sqrt(np.mean(x**2))
# text, start, end, gap after (0 to 3)
P=[("This is Joy.",.256,1.256,0),("She wraps Christmas presents.",1.861,3.347,1),("Six days to go.",4.277,5.166,0),("And not one customer.",5.568,6.84,1),
("Then the phone rings.",7.621,8.412,0),("Are you free for our office party?",8.975,10.419,0),("Bring a microphone.",10.759,11.542,1),("A microphone?",12.424,13.118,0),("So she checks her own website.",13.534,14.97,1),
("The W's fallen off.",15.813,17.007,0),("Now she sells gift rapping.",17.414,19.108,1),("So everyone with presents goes to Ribbon and Co instead.",20.025,22.729,2),("And then it got worse.",63.383,64.887,2),
("She turns up to explain.",25.998,27.271,0),("They hand her the mic.",27.767,28.769,1),("And in the front row?",29.526,30.535,1),("The owner of Ribbon and Co.",31.002,32.232,0),("Filming.",32.495,32.921,2),
("So Joy raps.",33.744,34.6,0),("I fold it,",34.994,35.614,0),("I tape it,",35.981,36.608,0),("I finish with a bow.",36.887,37.95,0),("You need a present wrapping?",38.683,40.176,0),("Now you know where to go.",40.327,41.739,3),
("That night, the W goes back on.",42.675,45.134,0),("With a big book now button.",45.603,46.901,1),("Next morning, the queue's out the door.",47.766,49.653,1),("Ribbon and Co's in it too.",50.377,51.693,0),("She wants an autograph.",51.995,53.127,4),
("Spell check won't catch that one.",54.096,55.751,0),("Read your own website.",56.033,57.088,1),("Follow Cyrus Digital.",57.744,59.014,0)]
P=[(t,a/SP,b/SP,g) for t,a,b,g in P]
LINES=[2,2,3,2,2,1,1,2,3,4,2,2,1,2,2,1]; assert sum(LINES)==len(P)
# rap: beats after "So Joy raps" on which the stressed word lands, and where that word sits inside the phrase
RAP={"I fold it,":(3,.16),"I tape it,":(5,.16),"I finish with a bow.":(7,.14),"You need a present wrapping?":(10,.08),"Now you know where to go.":(14,.3)}
gap={0:.16,1:.25,2:.36,3:.42,4:.8}; pad=.05; f=int(.02*SR); buf=np.zeros(int(70*SR),np.float32); pos=.1; tim=[]; r0=0   # pos = where the next phrase starts (seconds in the stem)
for txt,a,b,g in P:
    seg=raw[int(max(0,a-pad)*SR):int((b+pad)*SR)].copy()
    if txt in OV: o,a,b=OV[txt]; q=o[int((a-pad)*SR):int((b+pad)*SR)].copy(); seg=q*rms(seg)/rms(q)
    seg[:f]*=np.linspace(0,1,f); seg[-f:]*=np.linspace(1,0,f)
    if txt=="So Joy raps.": r0=pos
    if txt in RAP: q=r0+RAP[txt][0]*BEAT-RAP[txt][1]; assert q>=tim[-1][2]-.2+.08,(txt,q,tim[-1]); pos=q
    i=int(round((pos)*SR)); buf[i-int(pad*SR) if i>pad*SR else 0:][:len(seg)]+=seg; tim.append((txt,round(pos+.2,3),round(pos+(b-a)+.2,3))); pos+=b-a+gap[g]
x=buf[:int((tim[-1][2]-.2+.08)*SR)]; x=x*min(1,.89/np.abs(x).max())
w=wave.open(D+"vo_tight.wav","wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x,-1,1)*32767).astype("<i2").tobytes()); w.close()
SS=[]; k=0
for c in LINES: SS.append([tim[j][1] for j in range(k,k+c)]); k+=c
json.dump({"SS":SS,"VEND":tim[-1][2],"phrases":tim},open(D+"timings.json","w"),indent=0)
h=D+"reel.html"; s=open(h).read(); a,b=s.index("/*SS*/"),s.index("/*SE*/")
s=s[:a]+f"/*SS*/let SS={json.dumps(SS)};\nlet VEND={tim[-1][2]};"+s[b:]
open(h,"w").write(s); print("raw clipped",int((np.abs(raw)>=.999).sum()),"len",len(x)/SR,SS,tim[-1])
