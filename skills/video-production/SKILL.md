---
name: video-production
description: Plan and produce videos for YouTube, short-form (Shorts, Reels, TikTok), courses or marketing, covering ideas and titles, hooks, scripts, shot lists and B-roll, recording setup, editing structure, captions, thumbnails, descriptions and chapters, and FFmpeg commands for trimming, compressing, subtitles and formats. Use when someone is making a video, writing a script, editing footage, or needs help with YouTube titles, thumbnails or FFmpeg.
---

# Video Production

## 1. Idea and packaging first

- Who is it for, and what will they get (learn, feel, decide)? One clear promise per video.
- Write the **title and thumbnail concept before the script**: if the packaging isn't compelling, change the idea.
- Titles: specific and curiosity-driven without being misleading ("I tried X for 30 days" only if true). Keep the key words early; aim for under ~60 characters so it isn't truncated.
- Thumbnails: one subject, a strong face/emotion or clear object, ≤ 3–4 words of large text, high contrast, readable at phone size. 1280×720 for YouTube.

## 2. Script

- **Hook (first 5–15 s; 1–2 s for short-form)**: show the payoff or the problem immediately; no long intros or "before we start, subscribe".
- Body: a clear sequence (steps, story beats, or problem → attempts → solution), each segment with a reason to keep watching (open loops, re-hooks every 30–60 s in long videos).
- Payoff and a single call to action.
- Write for speaking: short sentences, contractions, read it aloud. Mark B-roll/visual cues in brackets: `[B-ROLL: close-up of the error message]`.
- Short-form: 15–60 s usually performs best (YouTube Shorts can run up to 3 minutes), one idea, captions on screen, loop the ending into the beginning when it fits.

## 3. Shoot

Audio quality matters more than video quality: a lavalier or dynamic mic close to the mouth, quiet soft-furnished room. Light the face with a large soft source at ~45°. Shoot at the platform's frame rate (24/30 fps typical), horizontal 16:9 for YouTube, vertical 9:16 for Shorts/Reels/TikTok. Produce a shot list from the script.

## 4. Edit

- Cut dead air and filler; tighten the first 30 seconds hardest.
- Pattern interrupts: B-roll, zooms, graphics, angle changes, but only when they serve clarity.
- Burned-in captions for short-form; upload an SRT for YouTube (accessibility and search).
- Loudness: aim around −14 LUFS integrated for YouTube/streaming; keep dialogue clear over music.
- Music and footage: only licensed or royalty-free sources (YouTube Audio Library, properly licensed stock). Never use copyrighted music without a license.

## 5. FFmpeg recipes

```bash
ffmpeg -ss 00:01:05 -to 00:02:30 -i in.mp4 -c copy clip.mp4                 # fast trim (cuts on keyframes)
ffmpeg -i in.mp4 -c:v libx264 -crf 23 -preset medium -c:a aac -b:a 160k out.mp4   # compress / re-encode
ffmpeg -i in.mp4 -vf "crop=trunc(ih*9/16/2)*2:ih,scale=1080:1920,setsar=1" -c:a copy vertical.mp4  # 16:9 → 9:16 center crop
ffmpeg -i in.mp4 -vf subtitles=subs.srt -c:a copy captioned.mp4              # burn in subtitles
ffmpeg -i in.mp4 -vn -c:a libmp3lame -q:a 2 audio.mp3                        # extract audio
ffmpeg -i in.mp4 -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:v copy normalized.mp4  # loudness normalize (single pass)
```
For frame-accurate trims, re-encode instead of `-c copy`. For precise loudness, run loudnorm twice (first pass with `print_format=json`, then feed the measured values). On Windows, absolute paths in the subtitles filter need the colon escaped: `subtitles='C\:/path/subs.srt'` (or run from the file's folder).

## 6. Publish

Description: first two lines restate the promise with keywords; then links, chapters (`00:00 Intro` format, first at 00:00, at least three chapters of 10 s+), and disclosures (sponsorships, affiliate links, and the platform's altered/synthetic-content label when realistic AI-generated media is used).

## Output

Deliver the title options, thumbnail concept, full script with B-roll cues, shot list, and publish copy. For editing help, give exact steps in the user's editor (Premiere, DaVinci Resolve, CapCut, Final Cut) or FFmpeg commands.
