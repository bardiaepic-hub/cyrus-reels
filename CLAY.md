# Clay reels: how the daily reel is made (from 24 Dec 2026)

This replaces the old animated HTML style. Where PLAYBOOK.md or LEARNINGS.md disagree with this file about style, voice, timing or posting, this file wins. The brand and writing rules in PLAYBOOK.md still apply.

Mr. Abasi's yes (24 Dec 2026): one new clay reel posts by itself every day around 6pm. He gets it on his phone that morning and can stop it. A reel that fails a check is never posted.

## The bar
Watch the two approved reels first (pull stills): reels/clay-hassan.mp4 and reels/clay-billboard.mp4. Match them.
- 40 to 50 seconds, 12 to 15 shots, every shot 1.5 to 4.5 seconds, on proper sets with foreground, middle and background.
- One clear idea, a hook in the first line that sounds like gossip, a rival or a problem, a turn in the middle, a payoff that is funny because of something set up early. The product is the twist, not the pitch.
- New characters and a new place every time. Change hair, skin, clothes, build, props and colours. Don't reuse Hassan, Karim, Barry or Tina unless it's a deliberate sequel.
- Mix: mostly Google Ads (comment ADS) and websites (comment SITE), about one in five review cards (comment CARD). Never the same product more than twice running.
- Ending: a short question, then "Comment WORD, and I'll DM you how to get started." End card shows the logo, services line and @cyrusdigital.
- Never: em dashes, a location, real people, brands or logos (no Google logo, invent a plain search screen), invented Cyrus clients, results or statistics presented as real. Characters are fiction. Never promise results.

## Story bank (cross off when used)
- [x] Hassan and Karim (CARD)  - [x] The billboard (ADS)
- [x] The wedding (SITE): a florist finds her own sister booked someone else. "I looked you up. I thought you'd closed down."
- [x] The name thief (ADS): a barber's mum googles his shop, the top result is his rival paying to show for his name. She sends her son a selfie from the rival's chair. Suits a moody night look.
- [ ] The critic (SITE): a food critic is starving outside a tiny restaurant. Its site is broken on his phone. He walks next door and gives them five stars.
- [ ] The 2am customer (SITE): two dog groomers, one takes bookings at night, the other says call 9 to 5.
- [ ] The 3am lockout (ADS): a locksmith's own neighbour gets locked out at night, googles a locksmith and a van from miles away turns up while he sleeps next door. Payoff: once he runs his own ad, the first late call is the rival, locked out of his own van.
- [ ] The cake nobody reviewed (CARD): a baker's regulars love her but she has four reviews, the shiny place opposite hands every customer a little tap card. Payoff: her own nan taps her new card and leaves her first review in a year.
- [ ] The ghost dish (SITE): a cafe's old website still lists a dish they stopped making years ago, and a food blogger with a huge following turns up just for it. Payoff: they make it one last time, he loves it, and it goes back on a site that's finally up to date.
Add three new ideas whenever fewer than three are left.

## Steps (NAME = clay-<short-name>, folder src/NAME)
1. **Script**: 14 to 18 lines of 1 to 3 short sentences, about 110 to 125 words, natural spoken British English. Save vo.txt. Write tts/requests/NAME.json like tts/requests/clay-billboard.json (lewis, cfg 0.4 or 0.35, exaggeration .60 to .82 per line, pause per line). Push only that. The "Voiceover (Chatterbox)" action takes 10 to 40 minutes and writes tts/out/NAME.wav.
2. **Scenes** while the voice records: copy src/clay-billboard/film.py as the pattern. It imports people, props, sets, lights and helpers from src/clay-hassan/film.py and claylib.py (read both). One function per shot returning a pose function p(t). Shot starts come from timing.json lines, so everything follows the voice. Use an estimated timing.json until the voice is in. Install: pip install --break-system-packages bpy numpy scipy pillow playwright.
3. **Test stills**: `python3 film.py stills 360 8 /tmp/s <t1,t2,...>`, two per shot, tile them and LOOK. Fix: props hidden or facing away, faces or hands cropped, signs covered, things floating, muddy screens (use emit() for phone screens and text). Keep heads below the caption area (captions sit about 12% to 26% down the frame). Then repeat for what you changed.
4. **Words and timing**: push asr/NAME.json = {"files":["tts/out/NAME.wav"]}, read asr/out/NAME.json (every word with timings). Wrong or missing words: re-record once (add "try": 2). Copy src/clay-billboard/lewis.py, set the caption chunks with their word counts, run from the repo root. It writes vo.wav and the real timing.json.
5. **Check stills again** at the real timing, first and last moments of each shot included, then commit and push render/NAME.json = {"dir":"src/NAME","width":1080,"spp":28}. The "Render clay reel" action runs 20 machines for about 95 minutes and commits src/NAME/clay.mp4. If a job fails, read its log, fix, push again once.
6. **Sound and captions** while it renders: copy sound.py, mix.sh and finish.py from src/clay-billboard. Write a NEW tune in a mood that fits the story (it is synthesised, so change tempo, chords, melody and instruments), and effects for each action. Voice leads, about -14 LUFS, peak under -1 dB. Update the caption lines, end card question and WORD, DUR, and the CUT list (shot starts).
7. **Export**: python3 finish.py out.mp4, then two-pass to reels/NAME.mp4 at about 2200k video, 160k audio, +faststart. Must be h264 1080x1920 with aac, UNDER 15 MB (jsdelivr refuses over 20 MB).
8. **Checks on the exported file** (all must pass): stills at every caption and both sides of every cut, looked at properly; captions match the voice, nothing hangs into the next scene; the final audio run through asr/ has every line in order including the comment word; length, size and codecs right; no rule in "The bar" broken.
9. **Hand over**: write ready/<date>.json {"video","caption","instagram":true,"tiktok":false,"log":"- <date> | clay stop motion ... | hook | voiceover ... | caption first line | product | length | CTA word | experiment"} where <date> is the day it posts. Commit with reels/NAME.mp4 and src/NAME, tick the story bank, push. If any check fails, do NOT write the ready file.

Large working files (music.wav, fx.wav, mix.wav, end*.png) are git-ignored. Always git pull --rebase before pushing.

## Posting and stopping
- The 6pm task runs `bash tools/post_ready.sh <date>`. It posts once only.
- To stop one: git mv ready/<date>.json held/<date>.json, commit, push. A held reel only goes out if Mr. Abasi says so.
- Nothing ready means nothing posts. Never post an old-style reel or an unchecked one to fill the gap.
