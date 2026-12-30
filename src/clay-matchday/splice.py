# Builds tts/out/clay-matchday-c.wav and asr/out/clay-matchday-c.json: the main take with three lines swapped for the clearer retake
# (clay-matchday-b): "Sandra's through on goal. And her battery dies!" (main heard "one goal"), the review card line and "Gary taps. Five stars."
import json,sys,wave,numpy as np; sys.path.insert(0,'tools'); import lay
SR=lay.SR; A=lay.load('tts/out/clay-matchday.wav'); B=lay.load('tts/out/clay-matchday-b.wav')
wa=lay.words('clay-matchday'); wb=lay.words('clay-matchday-b')
G=[('a',0,25),('b',26,33),('a',34,56),('b',8,17),('b',34,41),('a',75,129)]
def piece(x,w,i,j):
    lo=max(0,w[i][1]-.25) if i==0 else max(w[i][1]-.25,(w[i-1][2]+w[i][1])/2); hi=w[j][2]+.3 if j==len(w)-1 else min(w[j][2]+.3,(w[j][2]+w[j+1][1])/2)
    return x[int(lo*SR):int(hi*SR)],lo
out=[];W=[];t=0
for s,i,j in G:
    x,w=(A,wa) if s=='a' else (B,wb); p,lo=piece(x,w,i,j)
    for k in range(i,j+1): W.append([w[k][0],round(w[k][1]-lo+t,3),round(w[k][2]-lo+t,3),w[k][3]])
    out.append(p); out.append(np.zeros(int(.4*SR),np.float32)); t+=len(p)/SR+.4
y=np.concatenate(out); f=wave.open('tts/out/clay-matchday-c.wav','wb'); f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes()); f.close()
json.dump(W,open('asr/out/clay-matchday-c.json','w')); print(len(W),' '.join(x[0] for x in W))
