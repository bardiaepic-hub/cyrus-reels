# Splits a Chatterbox take back into its caption chunks. chunks(wav, request.json, [[chunk,...] per line]) -> [(text, start, end, line)]
import json,wave,subprocess,numpy as np
SR=24000
def load(p):
    r=subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout; return np.frombuffer(r,np.float32)
def lines(x,n):
    z=np.abs(x)<1e-7; e=np.flatnonzero(np.diff(np.concatenate([[0],z.astype(np.int8),[0]]))); runs=[(a,b) for a,b in zip(e[::2],e[1::2]) if b-a>.12*SR]; runs=sorted(sorted(runs,key=lambda q:q[0]-q[1])[:n]); out=[];p=0
    for a,b in runs: out.append((p,a)); p=b
    return [q for q in out if q[1]-q[0]>.2*SR]
def env(x,h=240):
    n=len(x)//h; return np.sqrt((x[:n*h].reshape(n,h)**2).mean(1)),h/SR
def chunks(p,req,groups):
    x=load(p); L=lines(x,len(groups)); assert len(L)==len(groups),(len(L),len(groups)); out=[]
    for i,((a,b),g) in enumerate(zip(L,groups)):
        e,h=env(x[a:b]); th=max(.012,e.max()*.05); on=np.flatnonzero(e>th); s0,s1=on[0],on[-1]+1
        q=e<th; ed=np.flatnonzero(np.diff(np.concatenate([[0],q[s0:s1].astype(np.int8),[0]]))); gaps=[(u+s0,v+s0) for u,v in zip(ed[::2],ed[1::2]) if v-u>=5]
        tot=sum(len(c) for c in g); cut=[]; acc=0; lo=s0
        for c in g[:-1]:
            acc+=len(c); w=s0+(s1-s0)*acc/tot; cand=[k for k in gaps if k[0]>lo]
            k=max(cand,key=lambda k:(k[1]-k[0])*h*1.0-abs((k[0]+k[1])/2-w)*h*.45) if cand else None
            if k is None or abs((k[0]+k[1])/2-w)*h>.8: k=(int(w),int(w))
            cut.append(k); lo=k[1]
        st=[s0]+[k[1] for k in cut]; en=[k[0] for k in cut]+[s1]
        for c,u,v in zip(g,st,en): out.append((c,a/SR+max(0,u*h-.03),a/SR+min((b-a)/SR,v*h+.05),i))
    return x,out
