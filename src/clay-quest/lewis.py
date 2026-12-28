# Lewis (Chatterbox) take, tightened, for the quest reel (epic fantasy). Writes vo.wav and timing.json. Run from the repo root.
# RETAKE="i:a,b;j:a,b" replaces caption chunk i (0-based) with span a..b seconds of tts/out/clay-quest-b.wav
import json,sys,os; sys.path.insert(0,'tools'); import lay, numpy as np
N='clay-quest'
w=[list(x) for x in lay.words(N)]
# the word timer put 'To' and 'comment' at the start of the silence before them; the energy shows where they really start
for x in w:
    if x[0]=='To' and abs(x[1]-24.9)<.05: x[1]=25.72
    if x[0]=='comment' and abs(x[1]-52.6)<.05: x[1]=53.46
S=[("One man. One muddy dog.",5,.18),("The worst website in the land.",6,.5),("Gavin the Brave sought one thing.",6,.18),("A bath for his dog.",5,.45),("First, the pop-up dragon.",5,.18),("It wanted his email.",4,.42),
("He slew it. Three more appeared.",6,.5),("Then, the Maze of Menus.",5,.18),("About. About us. More about us.",6,.5),("At last, the gate. And a riddle.",7,.45),("To book, please call.",4,.18),("Tuesdays, ten till ten past.",5,.5),
("It was Wednesday.",3,.22),("The dog sat in a puddle.",6,.55),("Meanwhile, the groomer wondered why Saturday was empty.",8,.45),("So she got a new website.",6,.18),("One page. One big button.",5,.5),("The next quest took two seconds.",6,.4),
("Tap. Booked.",2,.2),("The bards were gutted.",4,.55),("Now even the dog books himself.",6,.55),("Is your website a quest?",5,.3),("Comment site,",2,.12),("and I'll DM you how to get started.",8,0)]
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
