# Lewis (Chatterbox) take, tightened, for the 3am call reel (true crime). Writes vo.wav and timing.json. Run from the repo root.
import json,sys,os; sys.path.insert(0,'tools'); sys.path.insert(0,'src/clay-3amcall'); import lay, numpy as np
from chunks import S,keys
N=os.environ.get('TAKE','clay-3amcall'); O='src/clay-3amcall'
w=[list(x) for x in lay.words(N)]
assert sum(s[1] for s in S)==len(w),(sum(s[1] for s in S),len(w)); f=[];i=0
for c,n,g in S: f.append((c,w[i][1],w[i+n-1][2])); i+=n
x,ch=lay.split(N,f)
for k,v in json.loads(os.environ.get('CLAMP','{}')).items(): ch[int(k)][2]=min(ch[int(k)][2],v)
for k,v in json.loads(os.environ.get('STARTS','{}')).items(): ch[int(k)][1]=v
T=float(os.environ.get('TEMPO','1.0')); pl=[[a,b,T] for c,a,b in ch]
for k,v in json.loads(os.environ.get('TEMPOS','{}')).items(): pl[int(k)][2]=v
GP=json.loads(os.environ.get('GAPS','{}')); GS=float(os.environ.get('GS','1')); S=[(c,n,GP.get(str(j),g*GS)) for j,(c,n,g) in enumerate(S)]
t=.12; P=[];out=[]
for k_,(c,_,_),(a,b,tp),(_,_,g) in zip(keys(),ch,pl,S): P.append((a,b,tp,t)); e=t+(b-a)/tp; out.append([k_,round(t,3),round(e,3)]); print(f"{k_:42s} raw {a:.2f}-{b:.2f} -> {t:.2f}-{e:.2f}"); t=e+g
D=round(out[-1][2]+1.0+.2,2); lay.build(x,P,f'{O}/vo.wav',D); json.dump({"lines":out,"end":out[-1][2]},open(f'{O}/timing.json','w'),indent=0); print(D)
