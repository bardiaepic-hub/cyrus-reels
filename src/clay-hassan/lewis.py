# Lewis (Chatterbox) take fitted to the finished picture. Writes vo.wav and timing.json. Run from the repo root.
import json,sys; sys.path.insert(0,'tools'); import lay
old=json.load(open('src/clay-hassan/timing_picture.json'))['lines']; w=[x for x in lay.words('clay-hassan-a') if x[0] not in('Ha!','it.')]
cnt=[3,3,2,3,5,3,6,6,4,2,1,2,4,2,1,5,5,1,3,4,6,5,4,3,2,3,3,3,4,5,7,3,5,5,2,8]; f=[];i=0
for o,n in zip(old,cnt): q=w[i:i+n]; f.append((o[0],q[0][1],q[-1][2])); i+=n
f[19]=('But at the till,',29.45,f[19][2])
x,ch=lay.split('clay-hassan-a',f); ch[-1][2]=min(ch[-1][2],57.98)
LIP={"Food's average, Dad.","Leave us a review,","takes five seconds.","And asks him...","where he got that card."}
CONT={1,4,5,8,20,23,25,27,29,32,35}; pl=[];out=[];pe=0
for j,((c,a,b),o) in enumerate(zip(ch,old)):
    nx=old[j+1][1] if j+1<len(old) else 47.6; at=o[1]; d=b-a
    if j in CONT and c not in LIP: at=min(o[1]+.12,max(o[1]-.32,pe+min(.22,max(.06,a-ch[j-1][2]))))
    at=max(at,pe+.05); t=min(1.25,max(1.0,d/min(1.12*(o[2]-o[1]),nx+(.0 if c in LIP else .08)-at-.05))); pl.append((a,b,t,at)); pe=at+d/t; out.append([c,round(at,3),round(pe,3)]); print(f"{c:38s} {at:6.2f}-{pe:6.2f} x{t:.2f} shift {at-o[1]:+.2f}")
lay.build(x,pl,'src/clay-hassan/vo.wav',47.9); json.dump({"lines":out,"end":round(pe,2)},open('src/clay-hassan/timing.json','w'),indent=0)
