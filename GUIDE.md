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
