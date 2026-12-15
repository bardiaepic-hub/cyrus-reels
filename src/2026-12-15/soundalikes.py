# Targeted sound-alike test for the lines whose short words the recogniser swapped. usage: soundalikes.py audio delay_offset
import subprocess,json,sys
from pocketsphinx import Decoder
T={t:(a,b) for t,a,b in json.load(open("src/2026-12-15/timings.json"))["phrases"]}; off=float(sys.argv[2])
pcm=subprocess.run(["ffmpeg","-v","error","-i",sys.argv[1],"-f","s16le","-ac","1","-ar","16000","-"],capture_output=True).stdout
d=Decoder(lm=None,loglevel="FATAL")
for w,ph in (("chatbot","CH AE T B AA T"),("owner(2)","OW N AH"),("answers(2)","AA N S AH Z"),("work(2)","W AH K"),("worse(2)","W AH S")): d.lookup_word(w) or d.add_word(w,ph,True)
Q=[("And then it got worse.","%s then it got worse","and an end but so oh then"),("And then it got worse.","and then it got %s","worse worth west was wars works words"),
("The Big Top owner pops in.","the big top owner pops %s","in on an up out end it"),("With a certificate.","with %s certificate","a the her no his"),
("I work for Stan.","%s work for stan","i he we they you and oh"),("I work for Stan.","i %s for stan","work walk worked woke talk were wait"),
("Got a chatbot?","%s chatbot","[got a] [get a] [good] [got the] [not a] [what a] [got no]"),("Employee of the month.","employee of the %s","month moth mutt mud mum book won't"),
("Now it answers at midnight.","now it %s at midnight","answers else's asks ends told helps"),("Follow Cyrus Digital.","follow %s digital","cyrus serious sirens virus cypress iris")]
for i,(t,pat,c) in enumerate(Q):
    c=[x.strip("[] ") for x in c.split("]")if x.strip("[] ")] if "[" in c else c.split(); c=[x for x in c if all(d.lookup_word(y) for y in x.split())]
    d.add_jsgf_string(f"q{i}","#JSGF V1.0; grammar g; public <s> = "+pat%("( "+" | ".join(c)+" )")+";"); d.activate_search(f"q{i}"); a,b=T[t]; r=[]
    for p in (.05,.09,.13):
        s=pcm[int(max(0,a-off-p)*16000)*2:int((b-off+p)*16000)*2]; d.start_utt(); d.process_raw(s,full_utt=True); d.end_utt(); r.append(d.hyp().hypstr if d.hyp() else None)
    print(t,c[0],"=>",r)
