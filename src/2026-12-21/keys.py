# Key frames as one contact sheet for checking. usage: keys.py out.jpg t1,t2,...
import sys,subprocess,glob,os
o=sys.argv[1]; ts=sys.argv[2]; d="/tmp/claude-0/-home-claude-cyrus-reels/cd7ea9b4-efa6-54f6-aa2c-69b673824bfb/scratchpad/keys21"; os.makedirs(d,exist_ok=True)
for f in glob.glob(d+"/*.jpg"): os.remove(f)
print(subprocess.run(["python3","tools/render.py","src/2026-12-21/reel.html",d+"/k",  "60","--frames",ts],capture_output=True,text=True).stdout)
fs=sorted(glob.glob(d+"/k_*.jpg")); n=len(fs); c=min(6,n); r=-(-n//c)
open(d+"/l.txt","w").write("".join(f"file '{f}'\n" for f in fs))
subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",d+"/l.txt","-vf",f"scale=360:-1,tile={c}x{r}","-frames:v","1",o])
