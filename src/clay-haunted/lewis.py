# Lewis (Chatterbox) take, tightened, for the haunted website reel (horror trailer). Writes vo.wav and timing.json. Run from the repo root.
# CLAMP={"23":49.3} cuts a stray sound the take added after "still playing" (raw seconds)
import json,sys,os; sys.path.insert(0,'tools'); sys.path.insert(0,'src/clay-haunted'); import lay, numpy as np
from chunks import S
N='clay-haunted'
w=[list(x) for x in lay.words(N)]
assert sum(s[1] for s in S)==len(w),(sum(s[1] for s in S),len(w)); f=[];i=0
for c,n,g in S: f.append((c,w[i][1],w[i+n-1][2])); i+=n
x,ch=lay.split(N,f)
for k,v in json.loads(os.environ.get('CLAMP','{}')).items(): ch[int(k)][2]=min(ch[int(k)][2],v)
T=float(os.environ.get('TEMPO','1.05')); pl=[[a,b,T] for c,a,b in ch]
for k,v in json.loads(os.environ.get('TEMPOS','{}')).items(): pl[int(k)][2]=v
GP=json.loads(os.environ.get('GAPS','{}')); S=[(c,n,GP.get(str(j),g)) for j,(c,n,g) in enumerate(S)]
t=.12; P=[];out=[]
for (c,_,_),(a,b,tp),(_,_,g) in zip(ch,pl,S): P.append((a,b,tp,t)); e=t+(b-a)/tp; out.append([c,round(t,3),round(e,3)]); print(f"{c:42s} raw {a:.2f}-{b:.2f} -> {t:.2f}-{e:.2f}"); t=e+g
D=round(out[-1][2]+1.0+.2,2); lay.build(x,P,f'src/{N}/vo.wav',D); json.dump({"lines":out,"end":out[-1][2]},open(f'src/{N}/timing.json','w'),indent=0); print(D)
