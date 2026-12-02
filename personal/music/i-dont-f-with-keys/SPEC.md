# SPEC: "I Don't F With Keys" (25 s vertical hook preview, pass 1)

```text
GOAL:    the viewer feels the hook land: the artist owns every world he is in, presses a
         button instead of turning a key, and the edit snaps to the beat. Stop the scroll,
         replay it.
OUTPUT:  HyperFrames, 1080 x 1920, 30 fps, MP4 (H.264 + AAC), text-free, no lip-sync
TIME:    25.000 s x 30 = 750 frames. Track tempo 149.6 BPM (HyperFrames beats; librosa 152).
         Beat = 0.4022 s = 12.07 frames. Bar = 4 beats = 1.609 s. Lyric line = 8 beats = 3.218 s.
AUDIO:   assets/audio/I_Dont_F_With_Keys.wav, song time 78.032 -> 103.032 s
         (data-media-start 78.032). Hook = 78.065 -> 103.80 s (8 lines). The same 8 lines
         repeat at 183.60 s (vocal-only similarity 0.57, 2x any other repeat in the song).
         0.4 s fade-out at the end; no fade-in (the cut lands in the pre-hook drop-out).
LOOK:    the stills exactly as delivered: no grade, no LUT, no grain, no vignette, no glow,
         no blur on faces. Colour and wardrobe untouched. Black (#000) only where a frame
         edge could show. No type, no logo, no lower thirds.
OBJECTS: the artist (dreads, black shirt + pearls / black strapped wasteland set / tan suede
         jacket), the black armoured truck (hero stage), the glowing push-button, the silver
         open-frame car, three electric boards. Every one comes from the stills as-is.
MOTION:  camera moves ease both ways: power2.inOut / sine.inOut. Drift 0-40 px, scale
         +3-6% over a shot. Punch-ins are 0 ms tl.set on an accent (+8-12%), then dead still.
         Whip = one strip, one power3.inOut tween, 0.55 s (16.5 frames), directional blur
         peaking at 16 px mid-whip, peak velocity on the beat.
         Max total upscale on any face: 1.148 (fit) x 1.16 = 1.33.
```

## Lyric cues: proposed, needs review

No speech model could be loaded in this environment (no network route to model hosts), so the
words are **not verified**. Cues come from the vocal stem (REPET-SIM separation), syllable onsets
and the strongest mix accents.

| Cue | Song time | Preview time | Evidence | Status |
|---|---|---|---|---|
| Hook / title line "I don't f with keys" | 78.065 | 0.03 | beat + vocal return together after the drop-out (76.5-78.0) | PROPOSED: review |
| "I only use buttons" | 79.630 | 1.60 | 2nd half of line 1 (each line carries ~10 syllables, so line 1 holds the couplet); strongest onset in line 1 (0.80) | PROPOSED: review |
| Kickflip bar | 81.240 | 3.21 | assumed to be the next line (line 2); the edit order in the brief | PROPOSED: review |

If either lyric sits one line later (81.24 / 84.50), move the scene hosts in the HyperFrames
desktop app or ask for a re-cut: the camera moves travel with their scenes.

## SHOTS

Times are preview seconds. Frames in brackets. b# = beat number from the hook downbeat.

| # | Scene id | Source file | In | Out | Hero move | Hand-off |
|---|---|---|---|---|---|---|
| 1 | s01-hero-a | IMG_4213.png | 0.000 [0] | 1.600 [48] | push 1.00 -> 1.04 toward him on the roof | hard cut on b4 accent |
| 2 | s02-buttons | 52BEF101-F5D7-4D79-ACE3-27B488EF8DD4.png | 1.600 [48] | 3.200 [96] | creep 1.02 -> 1.04, punch +10% on the b6 press accent (2.433) | hard cut on b8 |
| 3 | s03-skate | IMG_4210.png | 3.200 [96] | 6.200 [186] | low track: x +24 -> -24 px, scale 1.03 -> 1.07 | whip begins |
| 4 | w1-whip-in | IMG_4210.png -> IMG_4214.png | 6.200 [186] | 6.750 [202.5] | whip left, peak velocity 6.475 (b16 accent 6.463) | car lands |
| 5 | s04-car | IMG_4214.png | 6.750 | 7.800 [234] | track alongside: x 0 -> -36 px + 1.5 px road shake | whip begins |
| 6 | w2-whip-out | IMG_4214.png -> IMG_4209.png | 7.800 [234] | 8.350 | whip left, peak velocity 8.075 (b20) | lean-in lands |
| 7 | s05-lean-in | IMG_4209.png | 8.350 | 9.667 [290] | **hold**, dead still | hard cut on b24 |
| 8 | s06-hero-b | IMG_4213.png | 9.667 [290] | 12.900 [387] | 1.04 -> 1.06, punch to 1.16 on b28 (11.333): hand down on the beat | hard cut on b32 |
| 9 | s07-actresses | 73DBD861-D301-4F7B-A4CC-35930B11C67B.png | 12.900 [387] | 16.133 [484] | **hold**, dead still (the breath) | hard cut on b40 |
| 10 | s08-closeup | IMG_4215.png | 16.133 [484] | 17.733 [532] | push 1.00 -> 1.05 on his face | hard cut on b44, the hardest hit (0.88) |
| 11 | s09-shore | 7848BF0A-558A-41FA-8D58-12E69D35B043.png | 17.733 [532] | 19.300 [579] | drift x -20 -> +20, 1.02 -> 1.05 | hard cut on b48 |
| 12 | s10-dance | 3C2607DE-F600-43A5-A008-34DEF6A56BF6.png | 19.300 [579] | 20.933 [628] | lateral track x +30 -> -30 | hard cut on b52 |
| 13 | s11-saltflat | 78FD6665-6CDD-42B2-B54C-EE27A2F43148.png | 20.933 [628] | 22.567 [677] | push 1.00 -> 1.05 as they walk in | hard cut on b56 |
| 14 | s12-hero-c | IMG_4213.png | 22.567 [677] | 25.000 [750] | push 1.00 -> 1.06 into b58 (23.367), set 1.14 on the hit, **hold** to the end | end |

The hero stage (IMG_4213) opens, returns at the start of the hook's second half and closes:
the ending rhymes with the opening, and each return hits harder (1.04 push -> 1.16 punch -> 1.14 slam held).
Hero pushes anchor at 16-18% from the top so his head stays below the 168 px platform bar.

## BANNED

Defaults from `spec.md`, plus for this film: any colour grade or LUT; grain; vignette; light
leaks; glow; text, captions or logos; crossfades between worlds; Ken Burns on every shot at the
same speed; slow creeping scale late in a shot; punch-ins beyond +12%; zooming any face past
1.33 x of source; lip-sync; generated or invented imagery.

## QA

- t=0.00 frame 0: hero roof shot, not black (thumbnail).
- t=1.60 / 3.20: cuts on b4 / b8 land on the accent frame.
- t=6.475 and 8.075: whip at peak smear; t=6.75 and 8.35: car and lean-in fully sharp.
- t=11.333: punch on the hand-down beat.
- t=12.9-16.1: actresses hold with no drift.
- t=23.367: final punch; t=24.9: last frame sharp, audio fading.
- Every face sharp in a 100% crop at its tightest scale.
