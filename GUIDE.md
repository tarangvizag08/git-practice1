# Oops Invented: how to make one video

Theme: true accidental inventions told as cartoons. English, vertical 1080x1920, 40-55 seconds.

## Setup
    pip install --break-system-packages kokoro-onnx soundfile cairocffi numpy pillow
    mkdir -p models && cd models
    B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
    curl -sSLO $B/kokoro-v1.0.onnx -O $B/voices-v1.0.bin

## Make
- make.py is the first video. Keep its helpers, voice (am_michael), caption style and timing.
- Write new LINES and new scenes in draw() for the new story. Change the output file name.
- Check every fact with a web search before writing the script. Skip anything you cannot confirm.
- No medical advice, politics, religion, brand logos, copyrighted characters or music.
- `python3 make.py stills`, look at sheet.jpg, fix layout problems, then `python3 make.py render`.
- Never commit models/.

## Topics, in order (skip any already in posted.txt)
Post-it notes, penicillin, X-rays, popsicle, Velcro, safety glass, saccharin, matches,
vulcanised rubber, Teflon, Super Glue, Slinky

## Publish
- Commit the MP4 to the shorts-media branch and push. Video link:
  https://raw.githubusercontent.com/tarangvizag08/git-practice1/shorts-media/FILE.mp4
- After both uploads, add the topic, date and links to posted.txt and push.

## Before each video: review the numbers
- YouTube (Zapier "Make API GET Request"): https://youtubeanalytics.googleapis.com/v2/reports
  ids=channel==MINE, dimensions=video, sort=-views, maxResults=25, startDate=2026-12-22, endDate=today,
  metrics=views,averageViewDuration,averageViewPercentage,subscribersGained,likes,shares
- Instagram: https://graph.facebook.com/{media-id}/insights?metric=views,reach,likes,comments,shares,saved,ig_reels_avg_watch_time
- Add a dated line to analytics.md: numbers per video, one thing to keep, one thing to change.
- Data lags 1-3 days, and a few views prove nothing. Change one thing at a time.

## Making it more watchable (overrides the 40-55 second length above)
- Aim for 25-35 seconds. Compare lengths once there is data.
- First 2 seconds: the most surprising true image or line, already moving. No greeting or date first.
- Write 3 opening lines, pick the strongest, and keep it honest: no claim the video does not prove.
- Change something on screen at least every 2 seconds. End on a line that loops back to the opening.
- Choose the next topic by strongest everyday surprise, not list order. Cut a weak script before rendering.

## Daily posting (from 2026-12-22)
- Posting is daily. Review analytics ONLY on Sundays, with as few Zapier calls as possible (the free plan has a monthly limit).
  On other days skip the review step and follow the latest notes in analytics.md.
- Do not make extra Zapier lookup calls. Check recent media only if an upload reports a problem.
- When the topic list runs out, choose new true accidental inventions not in posted.txt and verify them.

## Two videos a day (replaces the one-a-day limit above)
- Through 2027-01-05 (Asia/Kolkata date): at most 2 posts per date. From 2027-01-06: at most 1 per date.
- Count today's entries in posted.txt before making anything; stop if the limit is reached. Never repeat a topic.
- Analytics review stays Sundays only, once that day.
- Instagram often answers "still processing" on the first publish: wait 3 minutes, check recent media, then retry once if it is not there.

## Hook rules (from 2026-12-23)
- Length 20-30 seconds.
- Frame 1 already shows movement and a large on-screen hook of 3-5 words; do not rely on the small captions.
- First spoken line is 6 words or fewer and states the surprise. No date or name before second 3.
- Prefer subjects everyone owns or eats over lab or industry subjects.

## Wider content mix (from 2026-12-23, owner's request)
- Besides true inventions: original funny stories and absurd "brainrot" style skits, 45-65 seconds (this overrides the 20-30 s rule for stories).
- Of each day's two videos, one is a story or skit and one is a short invention fact, so they can be compared.
- Characters must be our own (e.g. Volt the battery, make_volt.py). No film, game or meme characters, no real people, no copied stories, no gore or adult content.
- Each story needs a new problem and new jokes; do not reskin an earlier script. Give it a twist ending that loops to the opening.
- queue.txt, when present, holds a finished video to post next instead of making a new one; delete it after posting.

## Language and look (owner's choice, 2026-12-23)
- English only. No Hinglish (make_bijli.py is an unused test).
- Story videos use 3D-shaded characters on 2D backgrounds: make_powercut.py with char3d.c. Build first: gcc -O3 -march=native -ffast-math -fopenmp char3d.c -o char3d -lm

## Teaching and trending videos (from 2026-12-24, replaces the content mix above)
Owner's direction: no more small object skits (sharpener, pencil and the like). Make videos that teach something (history, geography, science, politics) or ride a current trend or upcoming date, 35-60 s, English.
- Politics is now allowed (this replaces the earlier ban): explain how things work or what happened. Neutral and factual only, no opinions, no taking sides, no predictions, nothing inflammatory or about religion, no invented quotes, no cartoon caricatures of real people.
- Before making any video, web search and confirm every fact; for history or politics use at least two reliable sources. If unsure, pick another topic.
- Start with a question or surprising claim in large text on frame 1.
- Maps: draw them in code. make_newyear.py has a spinning globe (land shapes from Natural Earth ne_50m_land.geojson on raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/, saved as ne_land.geojson). Do not draw disputed borders.

## Trending and big news first (from 2026-12-26, owner's request; decides the topic)
Owner's direction: always make videos on trending topics, including big news, to give each one the best chance of a very large audience.
- Before choosing, web search the latest news and trends (last 48 hours, plus big dates in the next few days). Pick the story with the widest interest that can be explained honestly and visually. Evergreen topics only if nothing suitable can be confirmed.
- Confirm every fact with at least two reliable sources and check their dates. Skip rumours, unconfirmed or fast-changing details (early casualty counts, unfinished election results). Say "as of <date>" when something may change.
- Explain what happened and why. Neutral: no opinions, predictions, blame or clickbait claims the video does not prove.
- Skip stories built on graphic violence, death or personal tragedy, private individuals, or religious conflict. No copied footage, photos, logos or music, no invented quotes, no caricatures of real people.
- The earlier rules on length, hooks, language and fact checks still apply.

## Retention test (from 2026-12-27; overrides earlier length and hook rules for the next 5 videos)
- Length 20-30 seconds. One idea only; cut every line that does not serve it.
- Frame 1: the most surprising picture, large and already moving, with 3-5 words on screen. No slow build.
- First spoken line under 1.5 seconds and about the viewer ("you", "your phone", "tonight").
- Answer comes late: promise it in line 1, pay it off in the last third, loop back to the first frame.
- A new picture or motion at least every 1.5 seconds.
- After 5 videos, compare engaged views / views and average % viewed with analytics.md, then keep or drop this.
