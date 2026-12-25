# Lewis (Chatterbox) take, tightened, for the wedding reel. Writes vo.wav and timing.json. Run from the repo root.
import json,sys; sys.path.insert(0,'tools'); import lay
w=[list(x) for x in lay.words('clay-wedding')]
for x in w:
    if x[0].lower().startswith('comment'): x[1]=50.45   # the recogniser folds the pause before "comment" into the word
    if x[0]=='So,' and x[1]<24: x[1]=23.98
S=[("Her own sister's getting married.",5,.12),("With a different florist.",4,.4),("This is Mel.",3,.16),("She does wedding flowers.",4,.36),("She's growing peonies for the wedding.",6,.14),("In secret.",2,.4),
("Then the invite arrives.",4,.16),("Flowers by Bloom and Co.",5,.42),("And then it got worse.",5,.4),("She rings her sister.",4,.16),("Why didn't you ask me?",5,.34),("I looked you up.",4,.12),("I thought you'd closed down.",5,.5),
("So she checks her website.",5,.16),("Closed for Christmas.",3,.12),("Back soon.",2,.36),("That was six Christmases ago.",5,.5),("That night, she fixes it.",5,.16),("Fresh photos.",2,.14),("Open today.",2,.42),
("Then, on the big day,",5,.08),("Bloom and Co panics.",4,.32),("The bride wants peonies.",4,.14),("They've got none.",3,.4),("So the owner walks over.",5,.12),("Into the shop that closed down.",6,.36),("And buys every last one.",5,1.0),
("Does your website look closed?",5,.26),("Comment site,",2,.12),("and I'll DM you how to get started.",8,0)]
assert sum(s[1] for s in S)==len(w),(sum(s[1] for s in S),len(w)); f=[];i=0
for c,n,g in S: f.append((c,w[i][1],w[i+n-1][2])); i+=n
x,ch=lay.split('clay-wedding',f); T=1.06; t=.12; pl=[];out=[]
for (c,a,b),(_,_,g) in zip(ch,S): pl.append((a,b,T,t)); e=t+(b-a)/T; out.append([c,round(t,3),round(e,3)]); print(f"{c:42s} raw {a:.2f}-{b:.2f} -> {t:.2f}-{e:.2f}"); t=e+g
import os,numpy as np
if os.environ.get('RETAKE'):   # one line from tts/out/clay-wedding-b.wav (RETAKE="start,end" in that file), same start, so the picture stays in sync
    LINE="Into the shop that closed down."; ra,rb=[float(v) for v in os.environ['RETAKE'].split(',')]; xb=lay.load('tts/out/clay-wedding-b.wav')
    off=len(x)/lay.SR+1.0; x=np.concatenate([x,np.zeros(lay.SR),xb*1.35])
    j=[c for c,_,_ in ch].index(LINE); a0,b0,T0,at=pl[j]; T2=min(1.1,max(.97,(rb-ra)/((b0-a0)/T0))); print(f'retake {ra:.2f}-{rb:.2f} tempo {T2:.3f}, ends {at+(rb-ra)/T2:.2f} (was {at+(b0-a0)/T0:.2f})')
    pl[j]=(ra+off,rb+off,T2,at)
D=round(out[-1][2]+1.0+.2,2); lay.build(x,pl,'src/clay-wedding/vo.wav',D); json.dump({"lines":out,"end":out[-1][2]},open('src/clay-wedding/timing.json','w'),indent=0); print(D)
