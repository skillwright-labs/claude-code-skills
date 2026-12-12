---
name: podcast-production
description: Plan, record, edit and publish a podcast, covering show concept and format, episode outlines and interview questions, recording setup on a budget, remote recording, editing and audio cleanup (noise, levels, loudness targets), show notes, chapters and transcripts, hosting and RSS distribution, artwork specs, and growing an audience. Use when someone is starting or improving a podcast, preparing an episode or interview, or fixing audio quality.
---

# Podcast Production

## 1. Concept

Target listener (specific), the promise (what they get each episode), format (solo, co-host, interview, narrative), length and cadence the creator can sustain, and a name that's searchable and says what the show is. Plan 3–5 episodes before launch.

## 2. Episode prep

- **Outline**: hook (first 30–60 seconds: why listen to this episode), 3–5 segments, takeaways, call to action.
- **Interviews**: research the guest, 8–12 open questions ("How did you…", "What changed when…"), a few follow-up prompts, and the one story you want them to tell. Send the guest the topic and logistics (date, link, mic/headphones advice), not the full script.
- Get recording consent from guests, and understand local laws if recording calls.

## 3. Recording on a budget

- Room matters more than mic: small, soft-furnished room; avoid hard empty spaces. Close-mic (~5–15 cm), consistent distance, pop filter.
- A dynamic USB/XLR mic rejects room noise better than most condenser mics in untreated rooms.
- Record at 48 kHz, 24-bit; peaks around −12 to −6 dBFS, never clipping.
- Remote: separate local tracks per person (double-ender) via tools like Riverside, Zencastr, Descript or each person recording locally; always wear headphones to prevent echo; record a backup.

## 4. Editing and audio cleanup

Tools: Audacity (free), Reaper (inexpensive), Descript (text-based), Adobe Audition, GarageBand/Logic.
Typical chain: noise reduction (light) → EQ (high-pass ~70–100 Hz, reduce muddiness) → compression (even levels) → de-ess if needed → loudness normalization. Edit out false starts, long pauses and tangents, but keep natural rhythm.
**Loudness target**: about −16 LUFS integrated for stereo (−19 for mono; −14 to −16 common for spoken word on major apps), true peak ≤ −1 dBTP. Free option: `ffmpeg -i in.wav -af loudnorm=I=-16:TP=-1.5:LRA=11 -ar 44100 -b:a 128k out.mp3`, or Audacity → Effect → Loudness Normalization. Export MP3 (64–96 kbps mono / 128 kbps stereo, 44.1 kHz) or as the host recommends.

## 5. Publishing

- **Host** with an RSS feed (e.g. Spotify for Creators, Buzzsprout, Transistor, Captivate, RSS.com; check free-tier limits and who owns the feed). Submit the RSS feed to Apple Podcasts, Spotify, YouTube and others.
- **Artwork**: square, 3000×3000 px recommended (Apple requires 1400–3000 px), JPEG or PNG, RGB; readable at thumbnail size.
- Episode title (clear, searchable, not "Episode 12"), description/show notes (summary, key points, links, guest info, timestamps), chapters if the host supports them, and a transcript for accessibility and SEO.
- Use only music you're licensed to use (royalty-free with a licence that covers podcasts).

## 6. Growth

Consistency, strong episode titles and first minutes, short clips for video/social platforms, guest cross-promotion, appearing on other shows, a newsletter or community, and asking listeners for one specific action. Track downloads per episode after 7/30 days and listener drop-off where available.

## Output

Show concept, episode outline or interview question list, a recording checklist, an editing chain with settings, and publish-ready show notes and title options.
