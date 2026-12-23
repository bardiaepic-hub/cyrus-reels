# Forced choice word check with pocketsphinx (US model): for a stretch of audio, which of the given phrasings fits best.
# usage: choose.py wav start end "option one|option two|..."
import sys,subprocess,numpy as np
from pocketsphinx import Decoder
f,a,b,opts=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),sys.argv[4].split("|")
x=subprocess.run(["ffmpeg","-v","error","-i",f,"-ss",str(max(0,a-.1)),"-to",str(b+.1),"-f","s16le","-ac","1","-ar","16000","-"],capture_output=True).stdout
g="#JSGF V1.0;\ngrammar c;\npublic <s> = "+" | ".join("( "+o.lower()+" )" for o in opts)+" ;\n"
open("/tmp/claude-0/c.gram","w").write(g)
d=Decoder(jsgf="/tmp/claude-0/c.gram",loglevel="FATAL"); d.start_utt(); d.process_raw(x,full_utt=True); d.end_utt()
print(f"{a:.2f}", (d.hyp().hypstr if d.hyp() else None), "| options:", opts)
