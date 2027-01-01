# Clay reels: how the daily reel is made (from 24 Dec 2026)

This replaces the old animated HTML style. Where PLAYBOOK.md or LEARNINGS.md disagree with this file about style, voice, timing or posting, this file wins. The brand and writing rules in PLAYBOOK.md still apply.

Mr. Abasi's yes (24 Dec 2026): one new clay reel posts by itself every day around 6pm. He gets it on his phone that morning and can stop it. A reel that fails a check is never posted.

## The bar
Watch the two approved reels first (pull stills): reels/clay-hassan.mp4 and reels/clay-billboard.mp4. Match them.
- 40 to 50 seconds, 12 to 15 shots, every shot 1.5 to 4.5 seconds, on proper sets with foreground, middle and background.
- One clear idea, a hook in the first line that sounds like gossip, a rival or a problem (or the format's own hook), a turn in the middle, a payoff that is funny because of something set up early. The product is the twist, not the pitch. See Variety below.
- New characters and a new place every time. Change hair, skin, clothes, build, props and colours. Don't reuse Hassan, Karim, Barry or Tina unless it's a deliberate sequel.
- Mix: mostly Google Ads (comment ADS) and websites (comment SITE), about one in five review cards (comment CARD). Never the same product more than twice running.
- Ending: a short question, then "Comment WORD, and I'll DM you how to get started." End card shows the logo, services line and @cyrusdigital.
- Never: em dashes, a location, real people, brands or logos (no Google logo, invent a plain search screen), invented Cyrus clients, results or statistics presented as real. Characters are fiction. Never promise results.

## Variety (Mr. Abasi, 27 Dec 2026: "more entertaining, it's the same shit over and over")
- The old shape (owner finds an online problem, a rival steals the customers, a fix that night, the rival gets payback) is retired as the default. Use it at most 1 post in 5, and never two days running.
- Every reel picks a FORMAT first, then a story inside it. Never the same format twice within 5 posts. Formats: nature documentary, epic fantasy quest, horror movie trailer, heist movie, sports commentary, cooking show gone wrong, courtroom drama, true crime, music video, game show, spy thriller, romcom, space mission, fly on the wall, the product's own point of view (the phone, the website, the review card talking).
- The voice plays the format: a hushed wildlife narrator, a trailer voice, a match commentator. Tone and pacing follow it (exaggeration and pauses per line).
- Stock lines are banned for now: "This is X. He's a Y.", "And then it got worse.", "That night, X sorts it.", "Next morning...". Find the format's own way to turn.
- Still true: a hook in the first line, a big visual gag every few seconds, the product as the twist, a payoff that calls back to something early, the question plus "Comment WORD" ending and the end card.

## Story bank (cross off when used)
- [x] Hassan and Karim (CARD)  - [x] The billboard (ADS)  - [x] The wedding (SITE)  - [x] The name thief (ADS)  - [x] The critic (SITE, made 27 Dec, held, replaced)
- [x] The wild baker (ADS), nature documentary: a baker's mating-dance displays for customers, the herd grazes on its phones, his daughter puts an ad where they're looking, the herd turns as one, the pigeon can't get in.
- [x] The quest (SITE), epic fantasy (made 28 Dec as a dog groomer, Gavin and his muddy dog): a customer's quest to book a haircut through a terrible website: a pop-up dragon, a maze of menus, a riddle at the booking gate, a closed door. A one-tap site ends the next quest in two seconds.
- [x] The haunted website (SITE), horror trailer (made 29 Dec as a chip shop, Maureen, and a family lost inside her 2009 site): "In a world..." a family is lost inside a 2009 website, Comic Sans ghosts, a visitor counter that never stops, a PDF menu that never loads. The new site is the escape.
- [x] The heist (SITE), heist movie (made 1 Jan as Rosa's trattoria, bookings by phone only during service: Frankie the brains, Shaz the gadgets, Big Tony on a mobility scooter and Kevin, a pigeon in a robber mask; three phones ring at once, Tony is caught by Rosa's mum with a wooden spoon, Rosa bins the phone and gets a book button, one tap, they walk in through the front door): a crew of pigeons plans an elaborate heist for a table at a fully booked restaurant, blueprints, gadgets, a getaway scooter, then finds the restaurant now books online and walks in.
- [x] Match of the day (CARD), sports commentary (made 30 Dec as Bev's cafe: Gary checks the football, Sandra's battery dies, Dev will do it at home; the card goes on as the new signing and every tap is a goal, replayed from the teapot in slow motion): two commentators call a cafe's day like a cup final. The review card tap is the winning goal, replayed from three angles.
- [x] The 3am call (ADS), true crime (made 31 Dec as Clive the locksmith and Derek in his dressing gown: Derek's locked out at three in the morning, Clive's number is on his fridge, inside; the top result is forty minutes away, Clive is asleep round the corner; an evidence board flips to THE AD; Clive gets his own, four minutes, case closed): a hushed true crime voice investigates "the disappearance" of a locksmith's late night customers. The suspect is a search ad from miles away. The twist: he runs his own.
- [ ] Order in court (CARD), courtroom drama: a bakery is on trial for being "too good to have only four reviews". The witnesses are her regulars, none of whom ever left one. The verdict: a tap card on the counter.
- [ ] The dating show (SITE), game show: a hungry customer picks a dinner date from three restaurant websites behind a screen. Number one plays music and hides the menu, number two is a PDF that never opens, number three shows the menu and a book button. A host, a buzzer, a big reveal.
- [ ] Agent breakfast (ADS), spy thriller: a secret agent's mission is a decent breakfast near the station. His gadgets lead him to a closed cafe, a vending machine and a pigeon. A little cafe's ad pops up on his watch, top of the screen. Mission complete, with beans.
- [ ] Love at first tap (CARD), romcom: a customer falls for a tiny barbershop and wants to tell the world, but every grand gesture (a boombox, a banner, a rain-soaked speech) goes wrong. A review card by the mirror: one tap, and the whole street finally knows.
Add three new ideas, each in a format not used in the last 5, whenever fewer than three are left.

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
