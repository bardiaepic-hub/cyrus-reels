# Builds the Higgsfield test reel: footage timeline + transparent overlay + sfx + voice.
# usage: python3 src/hf-sam/build.py   (run from the repo root, after tts/out/hf-sam.wav and src/hf-sam/clips/v1..v4.mp4 exist)
import json, re, subprocess, os
D = "src/hf-sam"
WAV = "tts/out/hf-sam.wav"
def sh(c): return subprocess.run(c, shell=True, check=True, capture_output=True, text=True)
def dur(f): return float(sh(f"ffprobe -v error -show_entries format=duration -of csv=p=0 {f}").stdout)

# 1. voice line timings from silences (16 lines)
vd = dur(WAV)
err = subprocess.run(f"ffmpeg -i {WAV} -af silencedetect=noise=-35dB:d=0.2 -f null -", shell=True, capture_output=True, text=True).stderr
ss = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", err)]
se = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", err)]
DELAY = 0.2  # voice is delayed 0.2s in the mix
starts = [0.0] + se; ends = ss + [vd]
segs = [(a, b) for a, b in zip(starts, ends) if b - a > 0.15]
# merge to 16 lines: keep the 15 longest gaps as boundaries
NL = 16
while len(segs) > NL:
    gaps = [segs[i + 1][0] - segs[i][1] for i in range(len(segs) - 1)]
    i = gaps.index(min(gaps)); segs[i] = (segs[i][0], segs[i + 1][1]); del segs[i + 1]
assert len(segs) == NL, f"got {len(segs)} voice segments"
# trim pauses longer than 0.55s down to 0.5s (playbook), mapping line times onto the trimmed audio
import numpy as np, wave
sil = list(zip(ss, se))
sh(f"ffmpeg -y -loglevel error -i {WAV} -c:a pcm_s16le /tmp/hfvo16.wav")
with wave.open("/tmp/hfvo16.wav") as w:
    sr, ch, sw = w.getframerate(), w.getnchannels(), w.getsampwidth()
    a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).reshape(-1, ch)
cuts = []  # (orig_time, removed_seconds) cumulative
keep = []; pos = 0; removed = 0.0
for s0, s1 in sil:
    if s1 - s0 > 0.55:
        c0, c1 = s0 + 0.25, s1 - 0.25
        keep.append(a[int(pos * sr):int(c0 * sr)]); pos = c1
        cuts.append((c0, c1 - c0))
keep.append(a[int(pos * sr):])
b = np.concatenate(keep)
WAV2 = "tts/out/hf-sam-trim.wav"
with wave.open(WAV2, "wb") as w:
    w.setnchannels(ch); w.setsampwidth(sw); w.setframerate(sr); w.writeframes(b.tobytes())
def mp(t): return t - sum(d for c, d in cuts if c < t)
segs = [(mp(x), mp(y)) for x, y in segs]
WAV = WAV2; vd = dur(WAV)
T = [[round(a + DELAY, 3), round(b + DELAY, 3)] for a, b in segs]
END = round(T[-1][1] + 0.5, 3)
TOTAL = round(END + 2.6, 3)
json.dump({"T": T, "END": END, "TOTAL": TOTAL}, open(f"{D}/timings.json", "w"), indent=1)
print("voice", vd, "END", END, "TOTAL", TOTAL)

# 2. footage timeline
L = lambda i: T[i][0]
plan = [("v1", 0, L(4), False), ("v2", L(4), L(6), False), ("v3", L(6), L(9), False),
        ("v2", L(9), L(12), True), ("v4", L(12), TOTAL, False)]
parts = []
for k, (clip, a, b, rev) in enumerate(plan):
    src = f"{D}/clips/{clip}.mp4"; d = dur(src); need = b - a
    f = "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30"
    if rev: f += ",reverse"
    if need > d:
        sl = min(need / d, 1.6); f += f",setpts={sl:.4f}*PTS"
        if d * sl < need: f += f",tpad=stop_mode=clone:stop_duration={need - d * sl + 0.1:.3f}"
    out = f"/tmp/hfseg{k}.mp4"
    sh(f'ffmpeg -y -loglevel error -i {src} -vf "{f}" -t {need:.3f} -an -c:v libx264 -preset veryfast -crf 16 -pix_fmt yuv420p {out}')
    parts.append(out)
open("/tmp/hfseg.txt", "w").write("".join(f"file '{p}'\n" for p in parts))
sh("ffmpeg -y -loglevel error -f concat -safe 0 -i /tmp/hfseg.txt -c copy /tmp/hf_foot.mp4")

# 3. overlay page with real timings
html = open(f"{D}/overlay.html").read().replace("__TIMES__", json.dumps(T)).replace("__END__", str(END))
open(f"{D}/overlay_built.html", "w").write(html)
print(sh(f"python3 tools/render_alpha.py {D}/overlay_built.html /tmp/hf_ov.mov {TOTAL}").stdout)
sh(f'ffmpeg -y -loglevel error -i /tmp/hf_foot.mp4 -i /tmp/hf_ov.mov -filter_complex "[0:v][1:v]overlay=0:0:format=auto,format=yuv420p" '
   f'-t {TOTAL} -c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p -r 30 -movflags +faststart {D}/video.mp4')

# 4. sfx + voice mix
ev = [{"t": 0.35, "k": "kick"}, {"t": L(4) + 1.0, "k": "pop"}, {"t": L(6), "k": "whoosh"}, {"t": L(6) + 0.1, "k": "kick"},
      {"t": L(9), "k": "whoosh"}, {"t": L(11), "k": "pop"}, {"t": L(11) + 0.6, "k": "click"}, {"t": L(12), "k": "chime"},
      {"t": L(14), "k": "pop"}, {"t": END, "k": "whoosh"}, {"t": END + 1.15, "k": "chime"}]
json.dump(ev, open(f"{D}/events.json", "w"))
sh(f"python3 tools/sfx.py {D}/sfx.wav {TOTAL} {D}/events.json")
os.makedirs("reels", exist_ok=True)
sh(f'ffmpeg -y -loglevel error -i {D}/video.mp4 -i {D}/sfx.wav -i {WAV} -filter_complex '
   f'"[1:a]volume=-16dB,apad[b];[2:a]adelay=200|200,loudnorm=I=-14:TP=-1.5,apad[vo];[b][vo]amix=inputs=2:normalize=0:duration=first[a]" '
   f'-map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart reels/hf-sam.mp4')
print(sh("ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate -show_entries format=duration,size -of compact reels/hf-sam.mp4").stdout)
