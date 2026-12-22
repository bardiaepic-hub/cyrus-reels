# builds vo.wav (tightened, 1.08x) and timing.json from the raw take
import json,subprocess,sys
S=[("His own nephew",0,1.26,.13),("stole every customer.",1.40,2.31,.24),("Completely legal.",2.66,3.68,.34),
("This is Hassan.",4.17,5.24,.26),("Best kebabs on the street,",5.65,6.91,.14),("twelve years running.",7.09,8.15,.32),
("His nephew Karim worked for him.",8.62,10.29,.24),("Then he opened his own place.",10.64,12.14,.20),("Right across the road.",12.39,13.34,.36),
("Week one?",13.82,14.32,.28),("Dead.",14.82,15.14,.34),("Week three?",15.6,16.17,.24),("Queue out the door.",16.53,17.48,.34),
("And Hassan's?",17.84,18.59,.30),("Empty.",19.01,19.48,.50),("And then it got worse.",20.05,21.49,.42),
("He sends his son over.",21.94,23.0,.20),("Undercover.",23.26,23.94,.46),("Food's average, Dad.",24.48,25.63,.36),
("But at the till,",26.04,26.74,.14),("Karim gets out this little card.",26.95,28.6,.28),("Taps it on every phone.",28.94,30.39,.34),
("Leave us a review,",30.79,31.6,.14),("takes five seconds.",31.75,32.97,.28),("Four hundred reviews.",33.26,34.92,.22),("In a month.",35.18,35.93,.34),
("Hassan's got thirty one.",36.34,37.88,.22),("In twelve years.",38.13,39.37,.42),("So the next morning,",39.82,40.71,.16),("Hassan walks across the road.",40.91,42.37,.28),
("Looks his nephew dead in the eye.",42.71,44.37,.34),("And asks him...",44.69,45.4,.34),("where he got that card.",45.67,47.05,.55),
("Want one for your place?",2.82,3.86,.24,1),("Comment card,",4.14,5.12,.10,1),("and I'll DM you how to get started.",5.20,7.0,0,1)]
TE=1.08; t=.12; out=[]; f=[]
for i,(x,a,b,g,*q) in enumerate(S):
    d=(b-a)/TE; out.append([x,round(t,3),round(t+d,3)]); f.append(f"[{1 if q else 0}]atrim={a}:{b},asetpts=N/SR/TB,atempo={TE},afade=t=in:d=0.012,areverse,afade=t=in:d=0.02,areverse,adelay={int(t*1000)}:all=1[s{i}]"); t+=d+g
json.dump({"lines":out,"end":round(t,2)},open('timing.json','w'),indent=0)
fc=";".join(f)+";"+"".join(f"[s{i}]" for i in range(len(S)))+f"amix=inputs={len(S)}:normalize=0:duration=longest,loudnorm=I=-15:TP=-1.5,aresample=44100[a]"
subprocess.run(["ffmpeg","-y","-v","error","-i",sys.argv[1],"-i",sys.argv[2],"-filter_complex",fc,"-map","[a]","-ac","1","vo.wav"],check=True)
for o in out: print(o)
