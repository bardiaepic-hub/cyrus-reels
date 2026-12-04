# Cyrus daily reel playbook

The daily scheduled task reads this file every morning. It makes one new reel for Instagram @cyrusdigital,
entirely in code, and posts it straight away through Make.com (see How to post) close to the posting time below (Europe/London).

Posting time: 09:00
(Kept at 09:00 in the 21 Nov, 25 Nov and 28 Nov reviews: 4 followers, so no online_followers data yet. The 18:01 and 09:14 posts did
equally well on 26 and 27 Nov, so time of day is not the lever right now. Revisit once online_followers is available.)

Rules changed by reviews are marked "(review 21 Nov)", "(review 25 Nov)" or "(review 28 Nov)". LEARNINGS.md explains why. Newest rule wins.

## REVIEW 4 DEC (from Mr. Abasi's grid screenshot, read with the template below)
- The template still works: Priya 1,429, Sam 1,423, Hassan 1,426 (all fully voiced). Kev 153 (no voice), Lucia 149
  (20s voice), Becky 201 (7s voice). The voice is not optional: a reel without a full voice stalls at about 150 views.
- Grace (30 Nov) got 171 with a full voice: the third "Google shows the wrong thing" premise in a row. NEW RULE: never use
  the same core problem (wrong hours, wrong pin, closed listing, no book button, missed calls, broken mobile site, few
  reviews, bad photos, no prices, PDF menu...) twice within 5 days. Check the last 5 posts.md lines before picking.
- Hassan (ends on the twist, no fix, family rival, NFC review cards) did as well as the full template: endings may skip
  the fix now and then.

## THE STORY TEMPLATE THAT WENT BIG (review 28 Nov, read this first)
26 Nov part 2 (Marcus books a haircut at his rival's) and 27 Nov (Danny's Google photos are of the rival garage, the rival
walks over to say thanks) got about 1,250 views each, about 9x every other reel, with the best skip rates so far (32 to 34%),
20 to 35 likes, the first comments (4) and the first save. Both follow the same shape, so about 70% of posts now use it:
1. The OWNER of a fictional small business discovers his or her own online problem (Google listing, photos, hours,
   no way to book). Clear in the first 3 seconds.
2. Customers, a regular or someone close (a regular, a family member) end up at the RIVAL instead.
3. The funny, slightly humiliating turn involves the rival (booking yourself at the rival, the rival saying thanks),
   right after a re-hook line ("And then it got worse." / "Then it gets awkward.") at about 15 to 21 seconds.
4. A quick fix that night (real photos, right hours, a book button).
5. A payoff with a callback to the turn (the regular comes back, the queue moves to his yard), then a one-line nudge.
- Length 38 to 46 seconds (both big reels were 41.5 and 46.5s; the 36s complete story on 25 Nov held only 12s).
- Hooks: 2 to 3 short beats that name the problem, no setup ("Wrong photos. Wrong garage.", "He googled his own
  barbershop. 7th."). Max 7 words, 130px+, visible at t=0.
- Caption: name + problem in one sentence, then "So..." the consequence; then "Know a <trade>? Send them this."; then tags.
- End card: "Know a <trade>?" / "Send them this." / the main character / logo / "Follow for more stories" / @cyrusdigital.
- Two-part series are retired: part 1 (26 Nov) got 171 views and part 2 did the work on its own. One complete story per reel.

## THE WINNING FORMAT (review 25 Nov, still true, refined by the template above)
The two animated character stories with a voiceover (23 and 24 Nov) beat every short text reel by a mile:
about 140 views each vs 9 to 19, skip rate about 42% vs 57 to 100%, average watch 17 to 18s vs 2 to 5s.
So the default reel is now an ANIMATED CHARACTER STORY (style 18) with a full voiceover and subtitles.
- About 70% of posts: style 18 character story, 38 to 46 seconds (review 28 Nov), people with faces and reactions, warm scenes,
  a fictional small business, subtitles in dark pills at the top, logo only on the end card.
- Viewers drop off around 17 to 18 seconds on both the 48s and the 70s reel. So: the problem must be clear in the
  first 3 seconds, there must be a funny turn or "oh no" moment by about 12 to 15 seconds, and a re-hook line around
  15s ("And it gets worse." / "Then it got weird.") to carry people into the second half.
- Each story uses a NEW business type and a new character (bakery is done: try a plumber, barber, salon, cafe, dentist,
  florist, mechanic, gym). Swap day and night palettes. Reuse person() from src/2026-11-24/reel.html and add new
  hair styles, clothes and props rather than redrawing from scratch.
- The short 7 to 10 second text-only reels are retired as the default. They may come back only as a labelled experiment.
- About 30% experiments, one thing at a time, inside the character format (see Content mix).

## The business
- Cyrus Digital (full trading name Cyrus Digital Solutions), run by Bardia Abasi.
- Sells: websites, apps, Google Ads management, AI receptionists and chatbots, online ordering and booking,
  Google Business Profile setup, and Google review NFC cards (from £15, a side offer, never the main sell).
- Customers: independent businesses. Restaurants, cafes, salons, barbers, shops, clinics, trades.
- NOT tied to a location. Never mention London, North London, Southgate or any area in videos, captions or hashtags.
- Main offer and call to action: a free Google check / free website check. "DM CHECK".
  (review 21 Nov) Only used on SALES posts, at most 1 post in 4. Check posts.md: if any of the last 3 posts had
  the sales CTA, today is not a sales post.
- Never invent clients, testimonials, results, prices (other than cards from £15) or statistics. Example businesses
  in videos are clearly fictional (e.g. "Olive & Ember"). If a number isn't common knowledge, don't use it.

## Brand
- Colours: ink #0B0D0E / #07090A, white, turquoise #1AA6A0, bright turquoise #45D9D1, deep turquoise #0C7773.
  Other accent colours are fine inside mock-ups of client sites, but Cyrus itself is black, white and turquoise.
- Type: "Inter Display" / "Inter" (installed locally, use them; don't rely on Google Fonts loading). Heavy weights (800),
  tight letter-spacing (-0.05em) for headlines. Georgia is fine for mock restaurant sites.
- Logo: brand/icon.svg (turquoise crowned C) and brand/logo-light.svg (icon + "CYRUS DIGITAL", for dark backgrounds).
- Handle on the end card: @cyrusdigital.

## Writing rules (on-screen text and captions)
- Plain everyday words. Short. Sounds like a person, not an ad agency. No "unlock", "elevate", "game-changer", "level up".
- Never use em dashes. Use full stops, commas or brackets.
- Don't repeat the same sentence template from one day to the next.
- Captions (review 21 Nov): 1 to 3 short lines that read like a person posting, not an ad. Vary the shape every day
  (a one-liner, a question, a tiny story, a "tag someone who..."). Non-sales posts have NO "DM CHECK" and no service
  pitch in the caption: end with a share or comment prompt instead ("send this to the owner who needs it",
  "tag your mate who says everything looks great"). Sales posts may end with the DM CHECK line.
- Hashtags (review 21 Nov): 3 to 5, and never the same set as either of the last 2 posts (check posts.md /
  src/*/caption.txt). Mix one broad tag with niche ones. No location hashtags.
  Pool: #smallbusiness #webdesign #websitedesign #googleads #localbusiness #ukbusiness #restaurantmarketing
  #salonowner #smallbusinessowner #googlereviews #digitalmarketing #businesstips #entrepreneur #smallbizlife
  #businessowner #webdesignhumor #cafeowner #barbershop #startuplife #relatable #websitetips
  #storytime #bakery #tradesman #plumber #hairsalon #animation
  (review 25 Nov) Both winners used #storytime plus one niche tag for the story's business. Keep #storytime on
  character stories for now (allowed to repeat), and vary the rest so the full set never matches the last 2 posts.
- Captions (review 25 Nov): open with the character's name and the problem in one line (both winners did this),
  then one short line, then hashtags.

## What makes these go viral
- The FIRST FRAME must already show the hook in big text (it is the cover and the scroll-stopper). No fade-in from black.
  (review 21 Nov) Skip rate was 83 to 100% on every reel, so frame 0 must ALSO have motion already under way
  (something moving, swiping or scaling from t=0, not starting at 0.5s), and the hook is max 7 words, 130px+ type.
  The first change on screen happens by 0.8s.
- (review 28 Nov) Length 38 to 46 seconds for character stories (was 35 to 60). (review 25 Nov) Length 35 to 60 seconds for character stories (the 21 Nov 7 to 10 second rule is retired; short
  reels held 2 to 5s, the long stories held 17 to 18s). Something changes on screen at least every 1 to 1.5 seconds.
- (review 25 Nov) First frame: the character's face mid-problem (already moving at t=0) plus the hook in big text,
  max 7 words, 130px+. Both winners opened like this.
- A payoff or twist in the middle (before vs after, a reveal, a number ticking, a "now watch this").
- Loopable ending where possible. End card for the last 2 to 2.5 seconds: logo, one line, CTA pill, @cyrusdigital.
- Content the viewer can react to: "which would you click?", "rate it out of 10", "comment your business name".
- (review 21 Nov) At most 1 in 4 posts is a sales post. The rest are content people want to share.
- End card on NON-sales posts: logo, one line, a soft CTA pill ("Follow for more", "Send this to a business owner")
  and @cyrusdigital. Sales posts use the DM "CHECK" pill.

## Content mix (review 21 Nov, updated review 25 Nov)
Format (what the reel IS) is chosen separately from visual style (how it LOOKS).
- ~70% WINNING FORMAT (review 25 Nov): animated character story with a voiceover (see "THE WINNING FORMAT" above).
  A customer or owner hits a very recognisable problem, it gets worse, a funny turn, the fix, a punchline.
  Funny, recognisable, not advice. (Before 25 Nov this slot was the short twist reel; the 16 Nov chat skit with 79 views
  was the best of those, and the character stories beat it by about 2x on views and 8x on watch time.)
- ~30% EXPERIMENTS, one new thing at a time, all inside the 28 Nov story template (see LEARNINGS.md "Next experiments"):
  E3 (next) Comment-bait ending: last voice line and end card ask "Comment your trade and I'll tell you the one thing
     to check." Tests whether a direct ask turns the new reach into comments.
  E7 Sales post inside the template: DM CHECK end card and caption on a rival-twist story. Tests whether the sales CTA
     costs reach now that reels reach 1,000+ (24 Nov carried it at 136 views without a drop).
  E8 Female owner as the main character (all three big reels starred men). Tests whether the template holds with a
     different lead. (28 Nov reel is the first one, counted as part of the 70%, not as an experiment.)
  E1 "Rate this website" through a character. Tests comments.
  Results so far: E4 long story (won, now the default). E5 36s complete story (12s watch, retired). E6 same-day
  two-parter (part 1 171 views, part 2 1,259: retired, part 2's story shape was the win, not the cliffhanger).
  Each experiment post says in posts.md "experiment: E<n> <what it tests>".
- Sales post (DM CHECK) at most 1 in 4, and it can still use the winning format.
- (23 Nov, Mr. Abasi) He wants reels to show PEOPLE (animated characters with faces and reactions) and NOT feel like ads:
  story first, subtitles of what the voice says, warm scene colours, logo only on the end card. Use the person() character
  code in src/2026-11-23/reel.html as a base (Jay, his mum, the baker; expressions, arm poses, props).
  E4 (23 Nov): long character story, 70s, part 1 of 2 ("The customer who almost paid"). Compare with the short reels at the next review.
  Part 2 posted 24 Nov ("She tried to buy her own cake", 48s, Rose the baker, sales CTA). Judge parts 1 and 2 together
  against the short reels at the next review (4 posts after the 21 Nov review = 21, 22, 23, 24 Nov, so the next run reviews).
- Safe zones on a 1080x1920 frame: keep text out of the top 200px, the bottom 380px and the right 140px.

## Style rotation
(review 25 Nov) Style 18 (animated character story) is the winning style and may be used EVERY day. Variety now comes
from the business, the characters, the setting and the palette (day vs night, warm vs cool), not from switching style.
Styles 1 to 16 below are best used as SCREENS INSIDE the story (the phone shows a search, a chat, a bad website, a
before/after) rather than as whole reels. A non-18 style is only used as a labelled experiment.
(review 21 Nov) Old rule, now only for experiments: pick a style not used in the last 5 posts.
1. Dark kinetic type + phone mock-up (used 15 Nov)
2. Bright white editorial: huge black type, turquoise underline swipes, lots of space
3. Fake iMessage / WhatsApp chat between a business owner and a customer
4. Google search simulation: typing a query, results dropping in, the business climbing to the top
5. Split screen before vs after website, with a wipe
6. Terminal / code typing aesthetic that "builds" a website live
7. Big colour-block list ("3 signs your website is costing you customers"), one block per beat
8. Money counter: a number ticking up showing what missed customers cost per year (simple arithmetic, labelled as an example)
9. Lock-screen notification storm (new booking, new 5 star review, new order) after "fixing" a Google listing
10. Retro web parody: "your website in 2009" (Comic Sans, hit counter) vs 2026
11. A vs B poll: two designs, "which would you click?", then the reveal
12. Map zoom with pins, one pin lighting up and getting all the taps
13. 3D review card flip and tap, phone opens a review page, stars fill
14. Big typographic quote / hot take on a black or turquoise background with one bold reveal
15. Browser-tab drama: a fictional site in a browser window, a cursor, tabs opening and closing (light)
16. Sticky-note / receipt-paper story: each beat printed on a receipt that feeds up the screen
17. (unused number)
18. Animated character story (review 25 Nov: the winner). SVG people from person() in src/2026-11-24/reel.html,
    warm scenes, a phone that slides in for screens, subtitles in dark pills, voiceover, logo only on the end card.
Mix it up further with colour (light days and dark days), pace, and layout. Invent new styles when the list feels stale.

## Hook bank (pick one not used yet, or write a fresh one in the same spirit)
(review 21 Nov) Retired (used and flopped, advice-style): "Your website has 3 seconds.", "4.9 stars and nobody can
find you.", "Missed calls are missed customers.", "Your menu is a PDF. We need to talk.",
"Things customers won't tell you about your website.", "Your website called. It wants 2009 back."
(review 25 Nov) Winners: "He had his card out." and "She tried to buy her own cake." Both name a person and a problem
in a few words. Write new hooks in that shape: a character + a situation that is about to go wrong. Retired (short text
reels that flopped): "Everyone says your website is great.", "POV: booking you at 11pm."
(review 28 Nov) Winners: "He googled his own barbershop. 7th." and "Wrong photos. Wrong garage." Short beats that name the
owner's problem. Use these first:
- She's open. Google says CLOSED. (used 28 Nov)
- Open at 7. Google says 11am. (used 29 Nov)
- Google sends her customers NEXT DOOR. (used 30 Nov)
- Wrong hours. Wrong day. Wrong shop.
- She booked a table. At her rival's.
- Five stars. Zero bookings.
- His van's on Google. Someone else's number.
- The menu online is from 2019.
- Her regulars think she's moved.
Older character-story hooks:
- Her kitchen's flooding. Where's his number?
- He walked in for a haircut. Walked out.
- She just wanted to book a table.
- He drove past your shop for 3 years.
- His van was full. His phone wasn't ringing.
- She left a 5 star review. Nobody saw it.
Older twist / relatable hooks:
- Plot twist: the website was the problem.
- Everyone says your website is great.
- POV: a customer tries to book you at 11pm.
- You vs your customer looking for your phone number.
- Your cousin built your website. It shows.
- The customer was ready to pay. Then this happened.
- Nobody tells you this when you open a shop.
- She drove past your shop for 3 years.
- Rate this website out of 10. Be honest. (E1)
Older bank:
- Which one would you click?
- 4.9 stars and nobody can find you.
- This is why your competitor is always busy.
- Missed calls are missed customers.
- Rate this website out of 10.
- POV: you finally sorted your Google listing.
- Getting reviews shouldn't be this awkward.
- Nobody reads your website. They scan it.
- Delivery apps take a cut of every order. Here's the fix.
- Your Google listing is your new shop window.
- Things customers won't tell you about your website.
- Your menu is a PDF. We need to talk.
- If your website looks like this, it's costing you.
- Comment your business name and I'll show you your new website.

## Voiceovers (EVERY reel, rule set by Mr. Abasi on 23 Nov 2026)
- Every reel gets a full voiceover. A review may tune script style, pacing and voice levels, but may not turn
  voiceovers off. The voice is the single biggest driver of reach (see LEARNINGS.md, 4 Dec): reels without a full
  voice stalled at about 150 to 200 views, fully voiced ones reached 1,400+.
- ENGINE (changed by Mr. Abasi on 4 Dec 2026): Chatterbox, free, run by the "Voiceover (Chatterbox)" GitHub Action
  (.github/workflows/voice.yml + publisher/voice.py). ElevenLabs is out of credits until 16 Dec; don't use it unless
  Mr. Abasi says so. Experiment E9: does the Chatterbox voice get back to the 1,400-view level? Judge it at the next review.
- Voice: tts/voices/lewis.wav (male), cfg 0.35. Mr. Abasi can switch to tts/voices/emma.wav (female).
- Script: natural spoken British English, short sentences, like talking to a mate, no em dashes, no AI-sounding phrases.
  About 2.3 words per second of reel. Tell the story in its own words, don't read the on-screen text out.
  Re-hook line around 15s. Save it as src/DATE/vo.txt.
- Steps:
  1. Split the script into lines of 1 to 3 short sentences (don't make one-word lines, Chatterbox garbles them; join
     "Missed." onto its neighbour). Per line: exaggeration 0.55 to 0.65 for setup, 0.75 to 0.85 for punch lines and the
     re-hook; pause 0.25 to 0.5s (longer after a twist).
  2. Write tts/requests/DATE.json: {"voice": "tts/voices/lewis.wav", "cfg": 0.35, "lines": [{"text": ..., "exaggeration": ..., "pause": ...}]}
     Commit ONLY that file and push to main straight away, before building the reel. The push starts the action, which
     commits tts/out/DATE.wav back to main (about 8 to 15 minutes for a 40s script on its CPU runner).
  3. Build the reel while it runs. Then `git pull --rebase` every 60s until tts/out/DATE.wav exists (up to 25 minutes).
     If the action failed (gh run list -R bardiaepic-hub/cyrus-reels -w voice.yml -L 1), re-run it once by adding
     "try": 2 to tts/requests/DATE.json and pushing again (gh workflow run and the dispatch API are blocked here).
  4. ffprobe the wav for its length; ffmpeg silencedetect (noise=-35dB:d=0.2) gives the line timings for subtitles
     and beats. Re-time the reel so it is at least voice length + 0.8s.
  5. Mix here (the wav is in the repo, nothing is blocked):
     ffmpeg -i src/DATE/video.mp4 -i src/DATE/sfx.wav -i tts/out/DATE.wav -filter_complex
     "[1:a]volume=-16dB,apad[b];[2:a]adelay=200|200,loudnorm=I=-14:TP=-1.5,apad[vo];[b][vo]amix=inputs=2:normalize=0:duration=first[a]"
     -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart reels/DATE.mp4
     Listen-check by ffprobe: aac stream present, duration matches the video.
  6. Post reels/DATE.mp4 through Make with NO video_url (the workflow sends the jsdelivr link of the repo file).
- Fallback: if no wav after 25 minutes and one re-run, post the sfx-only reel and log "VO failed: <reason>".
  Never skip the day's post because of the voiceover.

## How to build (tools/)
- Write src/<YYYY-MM-DD>/reel.html: a 1080x1920 page with a global `render(t)` function that draws the frame at time t
  (seconds) deterministically. No CSS animations or timers; everything is driven by render(t). Images: ../../brand/...
- Draw key frames first and LOOK at them (at least the first frame, the busiest frame and the end card):
  `python3 tools/render.py src/DATE/reel.html /tmp/k.mp4 DURATION --frames 0,3.5,8,13`  (writes /tmp/k.mp4_<t>.jpg)
  Fix overlaps, text overflow and anything in the unsafe zones, then render once:
  `python3 tools/render.py src/DATE/reel.html src/DATE/video.mp4 DURATION`
- Sound: write src/DATE/events.json and run `python3 tools/sfx.py src/DATE/sfx.wav DURATION src/DATE/events.json`
  (kinds: kick, tick, whoosh, chime, click, pop). Then mux:
  `ffmpeg -i video.mp4 -i sfx.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart reels/DATE.mp4`
- Check: ffprobe shows h264 1080x1920 30fps with an aac track. Keep it under 15 MB.

## How to post (Make.com, set by Mr. Abasi on 29 Nov 2026; Supermetrics is gone, its trial ended)
Do NOT use any Supermetrics tool to post or to check what is scheduled. Instagram posting goes through Make.com:
a job file in queue/ is picked up by the "Publish reels" GitHub Action (.github/workflows/publish.yml), which sends it
to the Make webhook (repo secret MAKE_IG_WEBHOOK). The Make scenario "Cyrus reel post (Instagram)" posts it as a reel on
@cyrusdigital straight away (no scheduling; the daily task runs at 08:31 so the reel lands close to 09:00).
1. Commit src/DATE/ and reels/DATE.mp4 (already mixed with the Chatterbox voice), pull --rebase, push to main.
2. Before posting, check posts.md, queue/ and queue/done/ so there is no reel line or job for today already.
3. Write queue/DATE.json (valid JSON):
   {"video": "reels/DATE.mp4", "caption": "<caption>", "instagram": true, "tiktok": false}
   No "video_url": the workflow sends the jsdelivr link of the repo file at that commit.
4. Append the posts.md line (date | style | hook | voiceover | caption first line | format | length | sales CTA | experiment |
   "posted via Make"), commit queue/DATE.json and posts.md together, push to main. That push starts the action.
5. After about 90 seconds, git pull and read results/DATE.json. "instagram": {"http": 200, "reply": "Accepted"} means Make got it
   and is posting. Not there yet: wait 60s and pull again, up to 4 times. Any other http code, or no "instagram" entry, is a
   failure: tell Mr. Abasi, with the jsdelivr link of reels/DATE.mp4 and the caption so he can post it by hand in Business Suite.
6. Stats for reviews: no automatic stats source (Supermetrics ended 28 Nov). Mr. Abasi can send a screenshot of the
   profile grid with view counts; a review was done that way on 4 Dec. If no numbers are available, skip the review.
