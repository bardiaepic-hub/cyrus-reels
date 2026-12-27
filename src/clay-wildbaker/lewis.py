# Lewis (Chatterbox) take, tightened, for the wild baker reel (nature documentary). Writes vo.wav and timing.json. Run from the repo root.
# RETAKE="i:a,b;j:a,b" replaces caption chunk i (0-based) with span a..b seconds of tts/out/clay-critic-b.wav
import json,sys,os; sys.path.insert(0,'tools'); import lay, numpy as np
N='clay-wildbaker'
w=[list(x) for x in lay.words(N)]
S=[("The wild baker. Up since four.",6,.16),("And still, not one customer.",5,.5),("To attract a customer, he performs his display.",8,.45),("First, the flour cloud.",4,.2),("Then, the bun toss.",4,.5),("But the customer does not look up.",7,.18),("It only looks down.",4,.5),
("Heads lowered, the herd grazes on its phones.",8,.5),("Now, a desperate move.",4,.18),("The giant croissant costume.",4,.5),("His only regular? A pigeon.",5,.2),("And it doesn't pay.",4,.55),("Then his daughter steps in.",5,.42),("A small ad.",3,.16),("Right where the herd is looking.",6,.45),
("The herd searches.",3,.2),("Fresh bread near me.",4,.45),("And the herd turns. As one.",6,.5),("Nature has never seen a queue like it.",8,.45),("And the pigeon? It can't get in.",7,.6),("Are your customers looking down too?",6,.3),("Comment ads,",2,.12),("and I'll DM you how to get started.",8,0)]
assert sum(s[1] for s in S)==len(w),(sum(s[1] for s in S),len(w)); f=[];i=0
for c,n,g in S: f.append((c,w[i][1],w[i+n-1][2])); i+=n
x,ch=lay.split(N,f)
for k,v in json.loads(os.environ.get('CLAMP','{}')).items(): ch[int(k)][2]=min(ch[int(k)][2],v)
T=float(os.environ.get('TEMPO','1.05')); pl=[[a,b,T] for c,a,b in ch]
if os.environ.get('RETAKE'):
    xb=lay.load(f'tts/out/{N}-b.wav').copy(); off=len(x)/lay.SR+1.0; x=np.concatenate([x,np.zeros(lay.SR),xb*float(os.environ.get('RGAIN','1.0'))])
    for spec in os.environ['RETAKE'].split(';'):
        j,ab=spec.split(':'); a,b=[float(v) for v in ab.split(',')]; pl[int(j)]=[a+off,b+off,T]; print('retake chunk',S[int(j)][0])
for k,v in json.loads(os.environ.get('TEMPOS','{}')).items(): pl[int(k)][2]=v
GP=json.loads(os.environ.get('GAPS','{}')); S=[(c,n,GP.get(str(j),g)) for j,(c,n,g) in enumerate(S)]
t=.12; P=[];out=[]
for (c,_,_),(a,b,tp),(_,_,g) in zip(ch,pl,S): P.append((a,b,tp,t)); e=t+(b-a)/tp; out.append([c,round(t,3),round(e,3)]); print(f"{c:42s} raw {a:.2f}-{b:.2f} -> {t:.2f}-{e:.2f}"); t=e+g
D=round(out[-1][2]+1.0+.2,2); lay.build(x,P,f'src/{N}/vo.wav',D); json.dump({"lines":out,"end":out[-1][2]},open(f'src/{N}/timing.json','w'),indent=0); print(D)
