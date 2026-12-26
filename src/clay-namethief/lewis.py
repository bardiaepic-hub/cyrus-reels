# Lewis (Chatterbox) take, tightened, for the name thief reel. Writes vo.wav and timing.json. Run from the repo root.
# RETAKE="a1,b1,a2,b2;c1,d1,c2,d2" swaps the hook (two chunks) and the "Lovely new shop" line (two chunks) for spans of tts/out/clay-namethief-b.wav
import json,sys,os; sys.path.insert(0,'tools'); import lay, numpy as np
w=[list(x) for x in lay.words('clay-namethief')]
w=[x for x in w if not (x[0]=='How' and x[3]<.6)]          # a stray breath read as "How" before "Lovely"
for x in w:
    if x[0].lower().startswith('comment') and x[2]-x[1]>.7: x[1]=x[2]-.55
S=[("His own mum got a haircut.",6,.12),("At his rival's.",3,.4),("This is Leon.",3,.16),("He's a barber.",3,.36),("His mum fancies a trim.",5,.14),("So she googles Leon's Barbers.",5,.36),
("Top result?",2,.12),("An ad for Ray's, across the road.",7,.36),("Mum taps the first thing she sees.",7,.45),("And then it got worse.",5,.4),("Leon gets a selfie.",4,.14),("Mum, in Ray's chair.",4,.36),
("Lovely new shop, son.",4,.12),("Where are you?",3,.5),("Ray pays to pop up",5,.06),("whenever anyone searches for Leon.",5,.45),("That night, Leon sorts it.",5,.14),("His own ad, on his own name.",7,.45),
("Next morning, Mum searches again.",5,.14),("There's Leon, right at the top.",6,.4),("She's straight in.",3,.14),("Can you fix what Ray did?",6,.4),("And this time,",3,.08),("the selfie goes to Ray.",5,1.0),
("Searched your own name lately?",5,.26),("Comment ads,",2,.12),("and I'll DM you how to get started.",8,0)]
assert sum(s[1] for s in S)==len(w),(sum(s[1] for s in S),len(w)); f=[];i=0
for c,n,g in S: f.append((c,w[i][1],w[i+n-1][2])); i+=n
x,ch=lay.split('clay-namethief',f); T=float(os.environ.get('TEMPO','1.07')); pl=[[a,b,T] for c,a,b in ch]
if os.environ.get('RETAKE'):
    xb=lay.load('tts/out/clay-namethief-b.wav').copy(); xb[int(11.5*lay.SR):int(15*lay.SR)]*=float(os.environ.get('LGAIN','1.0')); off=len(x)/lay.SR+1.0; x=np.concatenate([x,np.zeros(lay.SR),xb*float(os.environ.get('RGAIN','1.0'))])
    for j0,spec in zip((0,12),os.environ['RETAKE'].split(';')):
        if not spec: continue
        a1,b1,a2,b2=[float(v) for v in spec.split(',')]; pl[j0]=[a1+off,b1+off,T]; pl[j0+1]=[a2+off,b2+off,T]; print('retake chunks',S[j0][0],S[j0+1][0])
t=.12; P=[];out=[]
for (c,_,_),(a,b,tp),(_,_,g) in zip(ch,pl,S): P.append((a,b,tp,t)); e=t+(b-a)/tp; out.append([c,round(t,3),round(e,3)]); print(f"{c:42s} raw {a:.2f}-{b:.2f} -> {t:.2f}-{e:.2f}"); t=e+g
D=round(out[-1][2]+1.0+.2,2); lay.build(x,P,'src/clay-namethief/vo.wav',D); json.dump({"lines":out,"end":out[-1][2]},open('src/clay-namethief/timing.json','w'),indent=0); print(D)
