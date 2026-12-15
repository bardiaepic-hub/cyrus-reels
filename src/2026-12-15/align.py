# Word check: pocketsphinx must choose between the scripted phrase, every one-word-missing version, one-word-swapped versions
# (other script words) and all other script lines. usage: align.py audio delay_offset
import sys,json,subprocess,re,random
from pocketsphinx import Decoder
random.seed(4)
T=json.load(open("src/2026-12-15/timings.json"))["phrases"]; off=float(sys.argv[2])
pcm=subprocess.run(["ffmpeg","-v","error","-i",sys.argv[1],"-f","s16le","-ac","1","-ar","16000","-"],capture_output=True).stdout
d=Decoder(lm=None,loglevel="FATAL")
for w,ph in (("chatbot","CH AE T B AA T"),("top's","T AA P S")): d.lookup_word(w) or d.add_word(w,ph,True)
# British (non rhotic, long a) variants for the US model
for w,ph in (("owner","OW N AH"),("answers","AA N S AH Z"),("order","AO D AH"),("orders","AO D AH Z"),("customer","K AH S T AH M AH"),("worse","W AH S"),("work","W AH K"),("month","M AH N TH"),("month","M AH N F"),("certificate","S AH T IH F IH K AH T"),("got","G AO T"),("a","AH"),("got","G AA")):
    n=2
    while d.lookup_word(f"{w}({n})"): n+=1
    d.add_word(f"{w}({n})",ph,True)
cl=lambda s:re.sub(r"[^a-z' ]","",s.lower()); V=sorted({w for t,_,_ in T for w in cl(t).split()})
res=[]
for k,(t,a,b) in enumerate(T):
    me=cl(t); w=me.split(); alts={cl(u) for u,_,_ in T}
    for i in range(len(w)):
        if len(w)>1: alts.add(" ".join(w[:i]+w[i+1:]))
        for v in random.sample(V,12): alts.add(" ".join(w[:i]+[v]+w[i+1:]))
    d.add_jsgf_string(f"g{k}","#JSGF V1.0; grammar g; public <s> = "+" | ".join(sorted(alts))+";"); d.activate_search(f"g{k}")
    seg=pcm[int((a-.12-off)*16000)*2:int((b+.14-off)*16000)*2]
    d.start_utt(); d.process_raw(seg,full_utt=True); d.end_utt(); h=re.sub(r"\(\d\)","",d.hyp().hypstr) if d.hyp() else ""
    res.append(h==me); print("OK " if h==me else "DIFF",t,"|",h,f"({len(alts)} choices)")
print("exact:",sum(res),"of",len(res))
