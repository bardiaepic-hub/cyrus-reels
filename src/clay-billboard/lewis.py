# Lewis (Chatterbox) take, tightened, for the billboard reel. Writes vo.wav and timing.json. Run from the repo root.
import json,sys; sys.path.insert(0,'tools'); import lay
w=[x for x in lay.words('clay-billboard')]; w=[x for i,x in enumerate(w) if not(x[0]=='up.' and x[3]<.3)]
S=[("Barry just spent his entire budget",6,.10),("on a giant picture of his own face.",8,.36),("This is Big Barry.",4,.2),("He's a plumber.",3,.2),("And that's his billboard.",4,.2),("Biggest one in town.",4,.34),
("He even sold his van",5,.05),("to pay for it.",4,.36),("This is Tina.",3,.2),("Also a plumber.",3,.18),("No billboard.",2,.22),("Just a little Google ad.",5,.36),("Barry thinks that's hilarious.",4,.5),
("Then, right under Barry's massive face,",6,.16),("a pipe bursts.",3,.5),("The whole street's getting soaked.",5,.24),("And nobody looks up.",4,.28),("They all get their phones out.",6,.28),("Emergency plumber, near me.",4,.3),("And up pops Tina.",4,.42),
("She turns up.",3,.16),("She fixes it.",3,.2),("And her phone does not stop ringing.",7,.42),("Barry's phone?",2,.3),("Not one call.",3,.55),("Then Barry gets home.",4,.24),("And his own kitchen's underwater.",6,.42),
("No van. No tools.",4,.24),("So he gets his phone out.",6,.42),("And guess who turns up.",5,1.05),("Want to be the one they find?",7,.26),("Comment ads,",2,.14),("and I'll DM you how to get started.",8,0)]
assert sum(s[1] for s in S)==len(w),(sum(s[1] for s in S),len(w)); f=[];i=0
for c,n,g in S: f.append((c,w[i][1],w[i+n-1][2])); i+=n
x,ch=lay.split('clay-billboard',f); T=1.1; t=.12; pl=[];out=[]
for (c,a,b),(_,_,g) in zip(ch,S): pl.append((a,b,T,t)); e=t+(b-a)/T; out.append([c,round(t,3),round(e,3)]); print(f"{c:42s} raw {a:.2f}-{b:.2f} -> {t:.2f}-{e:.2f}"); t=e+g
D=round(out[-1][2]+1.0+.2,2); lay.build(x,pl,'src/clay-billboard/vo.wav',D); json.dump({"lines":out,"end":out[-1][2]},open('src/clay-billboard/timing.json','w'),indent=0); print(D)
