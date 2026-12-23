# Splits a Chatterbox take into caption chunks using the word timings from asr/out/<name>.json.
# split(name, [chunk texts in spoken order]) -> samples, [(text, start, end)]
import json,re,subprocess,numpy as np
SR=24000
def load(p):
    r=subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout; return np.frombuffer(r,np.float32)
def split(name,first,root='.'):
    """first: list of (chunk text, start time of its first word in the raw take, end time of its last word)"""
    x=load(f'{root}/tts/out/{name}.wav'); h=120; n=len(x)//h; e=np.sqrt((x[:n*h].reshape(n,h)**2).mean(1)); e=np.convolve(e,np.ones(3)/3,'same'); dt=h/SR; th=.010
    out=[[c,a,b] for c,a,b in first]
    for i in range(len(out)+1):
        lo=(out[i-1][2]-.18) if i else 0; hi=(out[i][1]+.22) if i<len(out) else len(x)/SR
        a=max(0,int(lo/dt)); b=min(n,int(hi/dt)); q=e[a:b]<th; ed=np.flatnonzero(np.diff(np.concatenate([[0],q.astype(np.int8),[0]]))); r=[(u+a,v+a) for u,v in zip(ed[::2],ed[1::2]) if v-u>=4]
        if r:
            # end of the previous chunk: first real gap. start of the next one: end of the last long gap
            g=max(r,key=lambda k:k[1]-k[0]); en,st=g[0]*dt+.03,g[1]*dt-.03
        else: k=a+int(np.argmin(e[a:b])); en=st=k*dt
        if i: out[i-1][2]=en
        if i<len(out): out[i][1]=max(0,st)
    return x,out
def words(name,root='.'): return json.load(open(f'{root}/asr/out/{name}.json'))
def build(x,placed,path,dur):
    """placed: (raw start, raw end, tempo, place at)"""
    f=[];src='/tmp/_raw.wav'; import wave
    w=wave.open(src,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes()); w.close()
    for i,(a,b,t,at) in enumerate(placed): f.append(f"[0]atrim={a:.4f}:{b:.4f},asetpts=N/SR/TB,atempo={t:.4f},afade=t=in:d=0.012,areverse,afade=t=in:d=0.025,areverse,adelay={int(at*1000)}:all=1[s{i}]")
    fc=";".join(f)+";"+"".join(f"[s{i}]" for i in range(len(placed)))+f"amix=inputs={len(placed)}:normalize=0:duration=longest,apad=whole_dur={dur},loudnorm=I=-15:TP=-1.5,aresample=44100[a]"
    subprocess.run(['ffmpeg','-y','-v','error','-i',src,'-filter_complex',fc,'-map','[a]','-ac','1','-t',str(dur),path],check=True)
