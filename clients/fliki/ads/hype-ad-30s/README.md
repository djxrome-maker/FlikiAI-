# Fliki hype ad (vertical, 29.5s)

A high-energy 9:16 motion-graphics ad for Fliki (affiliate promo). Built frame by frame in HTML,
with an ElevenLabs AI voiceover, Magnific-generated music and sound effects, and word-synced kinetic text.

## Voiceover script (Liam, ElevenLabs, eleven_v4)

> Stop scrolling.
> What if making a whole video took one paragraph... and zero cameras?
> No filming. No editing. No showing your face.
> Just type your idea into Fliki.
> Pick a voice: thousands of AI voices, in over eighty languages.
> And boom. Visuals. Music. Captions. Done.
> Faceless channels. TikToks. Reels. Ads. In minutes, not days.
> Try Fliki free. Link in bio.

## Scene beats

| Time | Scene |
|---|---|
| 0.0–1.8 | A feed scrolls, then freezes. A glitch hits and "STOP SCROLLING." slams in |
| 1.8–6.5 | "What if a whole video took…" with tiles for **1 paragraph** and **0 cameras** |
| 6.5–10.0 | "No filming / No editing / No face" rows each slam in, then get struck through |
| 10.0–12.0 | An idea gets typed into an editor, then the "Generate video" button pulses |
| 12.0–15.9 | A voice picker spins and lands. The waveform comes alive, then the count runs up to 80+ with language greetings flying out |
| 15.9–20.0 | BOOM: a flash and shockwave, then the finished video rises up with Visuals ✓, Music ✓ and Captions ✓, then DONE |
| 20.0–24.9 | Phones fly in for faceless channels, TikToks, Reels and ads. "In minutes, not ~~days~~" |
| 24.9–29.5 | CTA: Try **Fliki**, FREE, LINK IN BIO, plus an affiliate disclosure |

## Posting caption

> One paragraph → a whole video 🤯 No camera. No editing. No face.
> Fliki does the voice, visuals, music and captions. Try it free, link in bio.
> *I earn a commission if you sign up, at no extra cost to you.*
> #facelesschannel #aitools #aivideo #contentcreator #fliki

YouTube description link: https://fliki.ai/?via=jeremiah-dyonashe

Note: this ad was made with ElevenLabs, Magnific and code, not inside Fliki, so don't caption it
"made with Fliki". Keep that hook for the Video 1 script, built in Fliki itself.

## Rebuild

```bash
node render.js video out/fliki-ad-visual-silent.mp4        # visuals (needs Playwright + ffmpeg)
node render.js stills /tmp/stills 1.2 6.3 16.9              # spot-check frames
python3 mix.py <audio_dir> out/fliki-ad-visual-silent.mp4 out/fliki-ad-final.mp4
```

`<audio_dir>` holds `vo.mp3 music.mp3 whoosh.mp3 impact.mp3 typing.mp3 chime.mp3 glitch.mp3 riser.mp3`.
The visual cue times in `ad.html` come from the ElevenLabs word timings for voiceover take A, offset by 0.35s.
