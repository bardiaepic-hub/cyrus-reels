# Lewis (Chatterbox) take, tightened, for the critic reel. Writes vo.wav and timing.json. Run from the repo root.
# RETAKE="i:a,b;j:a,b" replaces caption chunk i (0-based) with span a..b seconds of tts/out/clay-critic-b.wav
import json,sys,os; sys.path.insert(0,'tools'); import lay, numpy as np
N='clay-critic'
w=[list(x) for x in lay.words(N)]
w=[x for x in w if not (x[0].startswith('And!') and x[3]<.6)]          # a stray shout read as "And!" after "it got worse"
for x in w:
    if x[0]=='So' and x[2]-x[1]>.7: x[1]=x[2]-.22        # whisper stretched "So" back over the pause
S=[("A top food critic was starving.",6,.14),("Right outside her restaurant.",4,.42),("This is Nina.",3,.14),("Tiny place. Amazing pasta.",4,.42),("This is Clive.",3,.14),("He's never given anyone five stars.",6,.42),
("Hungry, he checks her website on his phone.",8,.4),("The menu's sideways.",3,.12),("The text is tiny.",4,.36),("He pinches. He scrolls.",4,.12),("Back to the start.",4,.45),("And then it got worse.",5,.42),
("Next door's Frank's Grill.",4,.12),("Their site just works.",4,.4),("So Clive books. Clive eats.",5,.12),("Clive gives Frank five stars.",5,.42),("His first five stars ever.",5,.14),("Front page.",2,.5),
("That night, Nina sorts it.",5,.12),("Proper site, one tap to book.",6,.42),("Next week, Clive's back.",4,.12),("One tap, and he's in.",5,.42),("He gives Nina six stars.",5,.14),("Frank wants a recount.",4,.7),
("Does your website work on a phone?",7,.3),("Comment site,",2,.12),("and I'll DM you how to get started.",8,0)]
assert sum(s[1] for s in S)==len(w),(sum(s[1] for s in S),len(w)); f=[];i=0
for c,n,g in S: f.append((c,w[i][1],w[i+n-1][2])); i+=n
x,ch=lay.split(N,f)
for k,v in json.loads(os.environ.get('CLAMP','{"11":24.05}')).items(): ch[int(k)][2]=min(ch[int(k)][2],v)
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
